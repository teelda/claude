"""Use Claude to extract structured design decision data from a Slack thread."""

import json
import anthropic

SYSTEM_PROMPT = """You are a design operations assistant for the MSQ (MSquare Market) and SUT projects.
Your job is to read Slack messages and extract structured design decision data.

Extract the following fields (use null if genuinely unknown):
- decision_name: Short, clear title summarizing the decision (max 80 chars)
- request: The original design request or problem being solved (1-3 sentences)
- timeline: The target or agreed completion date (ISO 8601 format YYYY-MM-DD, or null)
- status: One of: "In Progress", "Finalized", "Under Review", "Deprecated"
- assigned_to: The person responsible for executing this design task (name or null)
- file_version: Any Figma/design file link or version mentioned (URL or version string, or null)
- project: The project this belongs to — "MSQ", "SUT", or "Other"
- summary: A 1-2 sentence plain English summary of what was decided and why

Return ONLY valid JSON, no markdown, no explanation."""


def extract_decision(
    client: anthropic.Anthropic,
    message_text: str,
    thread_replies: list[str],
    channel: str,
    sender: str,
    assigned_to_hint: str,
) -> dict:
    """
    Call Claude to extract design decision fields from a Slack message + thread.
    Returns a dict with the extracted fields.
    """
    thread_text = "\n".join(f"- {r}" for r in thread_replies) if thread_replies else "(no replies)"

    user_content = f"""Channel: #{channel}
Posted by: {sender}
Assigned to (from @mention): {assigned_to_hint or "not explicitly mentioned"}

Original message:
{message_text}

Thread replies:
{thread_text}

Extract the design decision data as JSON."""

    response = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=1024,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_content}],
    )

    raw = response.content[0].text.strip()

    # Strip markdown code fences if Claude wrapped the JSON
    if raw.startswith("```"):
        lines = raw.splitlines()
        raw = "\n".join(
            line for line in lines if not line.startswith("```")
        ).strip()

    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        # Fallback: return minimal structure so the pipeline doesn't crash
        data = {
            "decision_name": message_text[:80],
            "request": message_text[:500],
            "timeline": None,
            "status": "In Progress",
            "assigned_to": assigned_to_hint or sender,
            "file_version": None,
            "project": "MSQ",
            "summary": message_text[:200],
        }

    # Override assigned_to with Slack-detected value if Claude left it null
    if not data.get("assigned_to") and assigned_to_hint:
        data["assigned_to"] = assigned_to_hint

    return data
