"""Notion integration: create and update design decision entries."""

from notion_client import Client
from notion_client.errors import APIResponseError


class NotionHandler:
    def __init__(self, token: str, database_id: str):
        self.client = Client(auth=token)
        self.database_id = database_id

    def ensure_database_schema(self) -> None:
        """
        Verify the database has the required properties.
        Prints a warning for any that are missing — we don't auto-create
        them because the schema type (select options, etc.) requires user input.
        """
        required = {
            "Decision Name",
            "Request",
            "Timeline",
            "Status",
            "Assigned To",
            "File / Version",
            "Project",
            "Slack Thread",
        }
        try:
            db = self.client.databases.retrieve(self.database_id)
            existing = set(db["properties"].keys())
            missing = required - existing
            if missing:
                print(
                    f"[warn] Notion database is missing these properties: {missing}\n"
                    "       Add them manually — see setup instructions."
                )
        except APIResponseError as e:
            raise RuntimeError(f"Cannot access Notion database: {e}") from e

    def entry_exists(self, slack_ts: str, channel: str) -> bool:
        """Check if we already logged this Slack message."""
        unique_key = f"{channel}:{slack_ts}"
        try:
            results = self.client.databases.query(
                database_id=self.database_id,
                filter={
                    "property": "Slack Thread",
                    "url": {"contains": slack_ts},
                },
            )
            return len(results.get("results", [])) > 0
        except APIResponseError:
            return False

    def create_entry(self, decision: dict) -> str:
        """
        Create a new Notion page for a design decision.

        Expected keys in `decision`:
          decision_name, request, timeline (ISO date str or None),
          status, assigned_to, file_version, project, slack_url
        """
        properties: dict = {
            "Decision Name": {
                "title": [{"text": {"content": decision.get("decision_name", "Untitled")}}]
            },
            "Request": {
                "rich_text": [{"text": {"content": decision.get("request", "")[:2000]}}]
            },
            "Status": {
                "select": {"name": decision.get("status", "In Progress")}
            },
            "Assigned To": {
                "rich_text": [{"text": {"content": decision.get("assigned_to", "")}}]
            },
            "Project": {
                "select": {"name": decision.get("project", "MSQ")}
            },
            "Slack Thread": {
                "url": decision.get("slack_url") or None
            },
        }

        if decision.get("timeline"):
            properties["Timeline"] = {"date": {"start": decision["timeline"]}}

        if decision.get("file_version"):
            properties["File / Version"] = {
                "rich_text": [{"text": {"content": decision["file_version"][:2000]}}]
            }

        try:
            page = self.client.pages.create(
                parent={"database_id": self.database_id},
                properties=properties,
            )
            return page["url"]
        except APIResponseError as e:
            raise RuntimeError(f"Failed to create Notion entry: {e}") from e
