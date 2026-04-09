#!/usr/bin/env python3
"""
One-time script to create the Notion database with the correct schema.
Run this once before starting the agent.

Usage:
    python setup_notion_db.py --parent-page-id <your-notion-page-id>
"""

import os
import sys
import argparse
from dotenv import load_dotenv
from notion_client import Client
from notion_client.errors import APIResponseError

load_dotenv()


def create_database(parent_page_id: str, token: str) -> str:
    client = Client(auth=token)

    try:
        db = client.databases.create(
            parent={"type": "page_id", "page_id": parent_page_id},
            title=[{"type": "text", "text": {"content": "Design Decisions — MSQ & SUT"}}],
            properties={
                "Decision Name": {"title": {}},
                "Request": {"rich_text": {}},
                "Timeline": {"date": {}},
                "Status": {
                    "select": {
                        "options": [
                            {"name": "In Progress", "color": "yellow"},
                            {"name": "Under Review", "color": "blue"},
                            {"name": "Finalized", "color": "green"},
                            {"name": "Deprecated", "color": "red"},
                        ]
                    }
                },
                "Assigned To": {"rich_text": {}},
                "File / Version": {"rich_text": {}},
                "Project": {
                    "select": {
                        "options": [
                            {"name": "MSQ", "color": "purple"},
                            {"name": "SUT", "color": "orange"},
                            {"name": "Other", "color": "gray"},
                        ]
                    }
                },
                "Slack Thread": {"url": {}},
            },
        )
        return db["id"]
    except APIResponseError as e:
        raise RuntimeError(f"Failed to create database: {e}") from e


def main():
    parser = argparse.ArgumentParser(description="Create Notion database for design decisions")
    parser.add_argument(
        "--parent-page-id",
        required=True,
        help="Notion page ID where the database will be created",
    )
    args = parser.parse_args()

    token = os.getenv("NOTION_TOKEN")
    if not token:
        print("[error] NOTION_TOKEN not set in .env")
        sys.exit(1)

    print("Creating Notion database...")
    db_id = create_database(args.parent_page_id, token)
    print(f"\nDatabase created successfully!")
    print(f"Database ID: {db_id}")
    print(f"\nAdd this to your .env file:")
    print(f"NOTION_DATABASE_ID={db_id}")


if __name__ == "__main__":
    main()
