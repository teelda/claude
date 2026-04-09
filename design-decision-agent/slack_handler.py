"""Slack integration: fetch messages and threads from watched channels."""

import os
from datetime import datetime, timedelta, timezone
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError


WATCHED_CHANNELS = [
    "prj-msquaremarket-ux-request",
    "prj-msquaremarket-request-core",
    "design-request",
]

TRIGGER_EMOJI = os.getenv("TRIGGER_EMOJI", "memo")


class SlackHandler:
    def __init__(self, token: str, d_cookie: str | None = None):
        """
        token     — xoxc- user session token (from browser DevTools, no admin needed)
                    OR xoxb- bot token if you have one
        d_cookie  — the 'd' cookie from Slack web session (required when token is xoxc-)
        """
        headers = {}
        if d_cookie:
            headers["Cookie"] = f"d={d_cookie}"
        self.client = WebClient(token=token, headers=headers)
        self._channel_ids: dict[str, str] = {}

    def resolve_channel_ids(self) -> None:
        """Resolve channel names to IDs (handles public + private channels)."""
        try:
            for response in self.client.conversations_list(
                types="public_channel,private_channel", limit=200
            ):
                for ch in response["channels"]:
                    name = ch["name"]
                    if name in WATCHED_CHANNELS:
                        self._channel_ids[name] = ch["id"]
                if not response["response_metadata"].get("next_cursor"):
                    break
        except SlackApiError as e:
            raise RuntimeError(f"Failed to list channels: {e.response['error']}") from e

        missing = [c for c in WATCHED_CHANNELS if c not in self._channel_ids]
        if missing:
            print(f"[warn] Channels not found (bot may not be a member): {missing}")

    def get_triggered_messages(self, since_minutes: int = 5) -> list[dict]:
        """
        Return messages across watched channels that have the trigger emoji reaction
        and were posted within the last `since_minutes` minutes.
        """
        if not self._channel_ids:
            self.resolve_channel_ids()

        cutoff = datetime.now(timezone.utc) - timedelta(minutes=since_minutes)
        return self._fetch_triggered(oldest_ts=str(cutoff.timestamp()))

    def backfill_all(self) -> list[dict]:
        """
        Fetch ALL messages ever posted in the watched channels that have the
        trigger emoji reaction. Paginates through complete channel history.
        Use once to import past decisions.
        """
        if not self._channel_ids:
            self.resolve_channel_ids()

        return self._fetch_triggered(oldest_ts=None)

    def _fetch_triggered(self, oldest_ts: str | None) -> list[dict]:
        """
        Core fetch loop. oldest_ts=None means fetch from the beginning of time.
        Handles Slack cursor-based pagination automatically.
        """
        triggered = []

        for channel_name, channel_id in self._channel_ids.items():
            cursor = None
            page = 0

            while True:
                try:
                    kwargs: dict = {"channel": channel_id, "limit": 200}
                    if oldest_ts:
                        kwargs["oldest"] = oldest_ts
                    if cursor:
                        kwargs["cursor"] = cursor

                    result = self.client.conversations_history(**kwargs)
                except SlackApiError as e:
                    print(f"[warn] Could not read {channel_name}: {e.response['error']}")
                    break

                messages = result.get("messages", [])
                page += 1

                for msg in messages:
                    if not self._has_trigger_reaction(msg):
                        continue

                    thread = self._fetch_thread(channel_id, msg.get("ts", ""))
                    sender = self._resolve_user(msg.get("user", ""))
                    assigned_to = self._extract_assigned_user(msg, thread)

                    triggered.append(
                        {
                            "channel": channel_name,
                            "channel_id": channel_id,
                            "ts": msg.get("ts"),
                            "text": msg.get("text", ""),
                            "sender": sender,
                            "assigned_to": assigned_to,
                            "thread": [m.get("text", "") for m in thread],
                            "permalink": self._get_permalink(channel_id, msg.get("ts", "")),
                        }
                    )

                # Follow pagination cursor
                next_cursor = result.get("response_metadata", {}).get("next_cursor")
                if not next_cursor:
                    if oldest_ts is None:
                        print(f"[slack] #{channel_name}: scanned {page} page(s), "
                              f"found {sum(1 for t in triggered if t['channel'] == channel_name)} triggered")
                    break
                cursor = next_cursor

        return triggered

    def _has_trigger_reaction(self, msg: dict) -> bool:
        reactions = msg.get("reactions", [])
        return any(r["name"] == TRIGGER_EMOJI for r in reactions)

    def _fetch_thread(self, channel_id: str, ts: str) -> list[dict]:
        try:
            result = self.client.conversations_replies(channel=channel_id, ts=ts)
            return result.get("messages", [])[1:]  # skip parent message
        except SlackApiError:
            return []

    def _resolve_user(self, user_id: str) -> str:
        if not user_id:
            return "Unknown"
        try:
            info = self.client.users_info(user=user_id)
            profile = info["user"].get("profile", {})
            return profile.get("real_name") or profile.get("display_name") or user_id
        except SlackApiError:
            return user_id

    def _extract_assigned_user(self, msg: dict, thread: list[dict]) -> str:
        """
        Heuristic: look for @mentions tagged as 'assigned' in the message or thread.
        Falls back to empty string if nothing found.
        """
        import re

        all_text = msg.get("text", "") + " ".join(m.get("text", "") for m in thread)
        assign_pattern = re.compile(
            r"(?:assign(?:ed)?(?:\s+to)?|owner|responsible)\s*:?\s*<@([A-Z0-9]+)>",
            re.IGNORECASE,
        )
        match = assign_pattern.search(all_text)
        if match:
            return self._resolve_user(match.group(1))

        # Fall back: first @mention in thread replies
        mention_pattern = re.compile(r"<@([A-Z0-9]+)>")
        for reply in thread:
            m = mention_pattern.search(reply.get("text", ""))
            if m:
                return self._resolve_user(m.group(1))

        return ""

    def _get_permalink(self, channel_id: str, ts: str) -> str:
        try:
            result = self.client.chat_getPermalink(channel=channel_id, message_ts=ts)
            return result.get("permalink", "")
        except SlackApiError:
            return ""
