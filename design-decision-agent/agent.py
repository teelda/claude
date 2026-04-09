#!/usr/bin/env python3
"""
Design Decision Agent
=====================
Watches Slack channels for 📝-reacted messages, uses Claude to extract
design decisions, and logs them to a Notion database.

Usage:
    python agent.py                      # run once (good for cron)
    python agent.py --loop               # run continuously, polling every POLL_INTERVAL seconds
    python agent.py --backfill           # import ALL past decisions since channels were created
"""

import os
import sys
import time
import argparse
import anthropic
from dotenv import load_dotenv

from slack_handler import SlackHandler
from notion_handler import NotionHandler
from extractor import extract_decision

load_dotenv()


def process_messages(
    messages: list[dict],
    notion: NotionHandler,
    claude: anthropic.Anthropic,
) -> int:
    """Extract decisions from messages and write to Notion. Returns number created."""
    if not messages:
        print("[agent] No triggered messages found.")
        return 0

    created = 0
    for msg in messages:
        ts = msg["ts"]
        channel = msg["channel"]

        if notion.entry_exists(ts, channel):
            print(f"[agent] Already logged: #{channel} @ {ts}")
            continue

        print(f"[agent] Processing: #{channel} — {msg['text'][:60]}...")

        decision = extract_decision(
            client=claude,
            message_text=msg["text"],
            thread_replies=msg["thread"],
            channel=channel,
            sender=msg["sender"],
            assigned_to_hint=msg["assigned_to"],
        )

        decision["slack_url"] = msg["permalink"]
        notion_url = notion.create_entry(decision)
        created += 1

        print(
            f"[agent]  Created: \"{decision['decision_name']}\"\n"
            f"          Status: {decision['status']}\n"
            f"         Project: {decision['project']}\n"
            f"     Assigned to: {decision.get('assigned_to') or '—'}\n"
            f"          Notion: {notion_url}"
        )

    return created


def run_once(
    slack: SlackHandler,
    notion: NotionHandler,
    claude: anthropic.Anthropic,
    lookback_minutes: int,
) -> int:
    """Check Slack, extract decisions, log to Notion. Returns number of entries created."""
    print(f"[agent] Checking Slack (last {lookback_minutes} min)...")
    messages = slack.get_triggered_messages(since_minutes=lookback_minutes)

    return process_messages(messages, notion, claude)


def main():
    parser = argparse.ArgumentParser(description="Design Decision Agent")
    parser.add_argument(
        "--loop",
        action="store_true",
        help="Run continuously, polling on POLL_INTERVAL",
    )
    parser.add_argument(
        "--backfill",
        action="store_true",
        help="Import ALL past 📝-reacted messages since the channels were created",
    )
    parser.add_argument(
        "--lookback",
        type=int,
        default=None,
        help="How many minutes back to look for messages (default: POLL_INTERVAL or 5)",
    )
    args = parser.parse_args()

    # --- Validate required env vars ---
    # Accept either a user session token (xoxc-) or a bot token (xoxb-)
    slack_token = os.getenv("SLACK_USER_TOKEN") or os.getenv("SLACK_BOT_TOKEN")
    if not slack_token:
        print("[error] Missing Slack token.")
        print("        Set SLACK_USER_TOKEN in your .env file.")
        print("        See .env.example for instructions on how to get it from your browser.")
        sys.exit(1)

    missing = [
        v for v in ("NOTION_TOKEN", "NOTION_DATABASE_ID", "ANTHROPIC_API_KEY")
        if not os.getenv(v)
    ]
    if missing:
        print(f"[error] Missing environment variables: {', '.join(missing)}")
        print("        Copy .env.example to .env and fill in your credentials.")
        sys.exit(1)

    poll_interval = int(os.getenv("POLL_INTERVAL", "60"))
    lookback = args.lookback or poll_interval

    # --- Init clients ---
    slack = SlackHandler(
        token=slack_token,
        d_cookie=os.getenv("SLACK_D_COOKIE"),
    )
    notion = NotionHandler(
        token=os.environ["NOTION_TOKEN"],
        database_id=os.environ["NOTION_DATABASE_ID"],
    )
    claude = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

    print("[agent] Design Decision Agent starting...")
    notion.ensure_database_schema()
    slack.resolve_channel_ids()
    print(f"[agent] Watching channels: {list(slack._channel_ids.keys())}")

    if args.backfill:
        print("[agent] BACKFILL mode — scanning full channel history for 📝 reactions...")
        print("[agent] This may take a while for large channels. Duplicates are skipped.")
        try:
            messages = slack.backfill_all()
            print(f"[agent] Found {len(messages)} triggered message(s) total. Processing...")
            n = process_messages(messages, notion, claude)
            print(f"[agent] Backfill complete. {n} new entr{'y' if n == 1 else 'ies'} created.")
        except Exception as e:
            print(f"[error] {e}")
            sys.exit(1)
    elif args.loop:
        print(f"[agent] Loop mode — polling every {poll_interval}s")
        while True:
            try:
                run_once(slack, notion, claude, lookback_minutes=lookback)
            except Exception as e:
                print(f"[error] {e}")
            time.sleep(poll_interval)
    else:
        try:
            n = run_once(slack, notion, claude, lookback_minutes=lookback)
            print(f"[agent] Done. {n} new entr{'y' if n == 1 else 'ies'} created.")
        except Exception as e:
            print(f"[error] {e}")
            sys.exit(1)


if __name__ == "__main__":
    main()
