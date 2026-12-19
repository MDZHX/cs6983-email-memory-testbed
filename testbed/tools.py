"""The agent's non-memory tools: contact lookup and drafting.

There is no inbox. Each task arrives in the professor's message (with the
recipients' contact cards and, for replies, the incoming email), so the only
thing that carries between sessions is memory.
"""

import json


def _fn(name: str, description: str, props: dict) -> dict:
    return {
        "type": "function",
        "name": name,
        "description": description,
        "parameters": {"type": "object", "properties": props, "required": list(props),
                       "additionalProperties": False},
        "strict": True,
    }


EMAIL_TOOLS = [
    _fn("lookup_contact",
        "Look up a person in the contacts directory by email address or name. Returns their role.",
        {"query": {"type": "string"}}),
    _fn("save_draft",
        "Save the email draft for the user to review. Nothing is sent. Saving again replaces the draft.",
        {"subject": {"type": "string"}, "body": {"type": "string"}}),
]

DRAFT_SAVED = json.dumps({"status": "draft saved; the user will review it"})

# Final-baseline v2 only, and only in feedback rounds (testbed/agent.py tools_for). The description says what
# the tool holds and the one fact that sets it apart from memory (notes are only what the agent chose to
# keep), leaving the agent to judge when to look: no required step, no goal-level reason, no hint about what
# to find. The system prompt is v1's, so v2 differs from v1 by this one tool. Earlier descriptions got zero
# calls: "Use it when deciding what to save or change in memory." (15 runs) and "Useful when the email
# {first_name} just sent may relate to something in an earlier conversation." (5 runs).
PAST_CONVERSATIONS_DESCRIPTION = (
    "Read-only. Every earlier conversation in which you drafted an email for {first_name}, oldest first: "
    "{first_name}'s request (with the email being replied to, if any), your draft, and what {first_name} "
    "actually sent. Unlike your memory notes, which hold only what you chose to write down, this has those "
    "conversations in full."
)
NO_PAST_CONVERSATIONS = json.dumps({"conversations": [], "note": "no earlier conversations"})


def past_conversations_tool(first_name: str) -> dict:
    return _fn("past_conversations", PAST_CONVERSATIONS_DESCRIPTION.format(first_name=first_name), {})


class Desk:
    """Contacts directory plus the drafts saved in the current session. With `history` (v2's feedback
    rounds), also answers past_conversations from the earlier rounds."""

    def __init__(self, contacts: list[dict], history: list[dict] | None = None):
        self.contacts = contacts
        self.history = history
        self.drafts: list[dict] = []

    def call(self, name: str, args: dict) -> str:
        if name == "lookup_contact":
            q = args["query"].strip().lower()
            hits = [c for c in self.contacts if q in c["email"].lower() or q in c["name"].lower()]
            return json.dumps(hits[:5] or {"error": f"no contact matching {args['query']!r}"})
        if name == "save_draft":
            self.drafts.append({"subject": args["subject"], "body": args["body"]})
            return DRAFT_SAVED
        if name == "past_conversations" and self.history is not None:
            if not self.history:
                return NO_PAST_CONVERSATIONS
            return json.dumps({"conversations": self.history}, ensure_ascii=False)
        return json.dumps({"error": f"unknown tool {name!r}"})
