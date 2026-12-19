"""Agent variants for the final report. Everything else (runner flow,
scripted user, scorer, answer keys) is the same.

  baseline  the agent from the test-case milestone
  v1        memory scoped to writing her emails, not only her writing preferences
  v2        v1 + evidence-linked notes: each preference is written down with the emails it is based on
            (date and recipient) and any that contradict it
  v2_tool   exploratory, not a treatment: v1 + a read-only past_conversations tool offered while updating
            memory. Never called in 25 runs under three descriptions (runs/<case>/discarded/v2-description-*);
            kept so those runs can be reproduced.
"""

from .memory import MEMORY_EVIDENCE, MEMORY_TOPIC, MEMORY_TOPIC_V1

VARIANTS = {
    "baseline": {"memory_topic": MEMORY_TOPIC, "memory_extra": "", "history_tool": False},
    "v1": {"memory_topic": MEMORY_TOPIC_V1, "memory_extra": "", "history_tool": False},
    "v2": {"memory_topic": MEMORY_TOPIC_V1, "memory_extra": MEMORY_EVIDENCE, "history_tool": False},
    "v2_tool": {"memory_topic": MEMORY_TOPIC_V1, "memory_extra": "", "history_tool": True},
}
DEFAULT = "baseline"


def memory_instructions(variant: str) -> str:
    """The scope line, plus the variant's extra memory line if it has one ({first_name} left unfilled)."""
    v = VARIANTS[variant]
    return v["memory_topic"] + (" " + v["memory_extra"] if v["memory_extra"] else "")
