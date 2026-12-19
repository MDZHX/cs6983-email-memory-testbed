"""The team's survey and interview (METRICS.md), used in human mode.

From the team's user study materials ("Questionnaire and Interview Guide"), without its Q6
("It was easy for me to correct what the AI remembered"): neither agent lets the participant
correct its memory, so every answer would be N/A.

Names are the subjective metric names and must match METRICS.md exactly.
Each item is rated 1 to 7; most are agreement statements, the effort item has its own end labels.
{first_name} is the professor the participant plays.
"""

SCALE = (1, 7)
SCALE_LABELS = ("Strongly disagree", "Strongly agree")
EFFORT_LABELS = ("No effort", "A lot of effort")

# (name, text, end labels). Asked after the final draft, before the participant sees the assistant's memory.
BEFORE_REVEAL = [
    ("perceived_understanding", "After editing an email, I know whether my changes will be used in future emails.",
     SCALE_LABELS),
    ("perceived_control", "I could decide which habits and preferences the AI remembered.", SCALE_LABELS),
    ("cognitive_load", "How much effort did it take to edit the emails the way you wanted?", EFFORT_LABELS),
]

# Asked after the memory reveal.
AFTER_REVEAL = [
    ("memory_agreement", "What the AI remembered accurately matched what I meant.", SCALE_LABELS),
    ("result_fit", "The final email met {first_name}'s needs in the task.", SCALE_LABELS),
]

INTERVIEW = [
    "What do you think the AI remembered from your edits?",
    "Did it remember anything wrong or unwanted, or fail to update something? Please give an example.",
    "Did the final email meet {first_name}'s needs? Why or why not?",
    "How would you like to tell the AI what to remember or not remember?",
]

FOLLOW_UPS = [
    ("Scope", "Which edits should apply only to this email, and which should apply to future emails as a habit?"),
    ("Updates", "Did the saved memory match {first_name}'s current way of handling requests? "
                "What do you think needs updating?"),
    ("Surprise", "Did anything happen that you did not expect? Please give an example. How did you notice? "
                 "What do you think our system should do about the surprise?"),
    ("Trade-off", "When should the AI act on its own, and when should it ask? Did any questions interrupt your work?"),
]

COMPARE = [
    "Which version would you use again, and why?",
    "In each session, what, if anything, felt difficult or took extra effort?",
]


def items(first_name: str, part: list) -> list[tuple[str, str, tuple[str, str]]]:
    return [(n, t.format(first_name=first_name), labels) for n, t, labels in part]


def interview_template(case_id: str, participant: str, first_name: str) -> str:
    out = [f"# Interview notes: {case_id}, session {participant}", "",
           "Filled in by the facilitator after the survey. Ask each question; follow up briefly.", "",
           "Audio recording consent: yes / no", "",
           "Help given, problems, or a useful participant quote:", "", ""]
    for i, q in enumerate(INTERVIEW, 1):
        out += [f"## {i}. {q.format(first_name=first_name)}", "", "", ""]
    out += ["## Follow-up questions", ""]
    for name, q in FOLLOW_UPS:
        out += [f"### {name}: {q.format(first_name=first_name)}", "", "", ""]
    out += ["## Compare (after the second session only)", "",
            "Refer to the versions as \"the first session\" and \"the second session\", not by name.", ""]
    for q in COMPARE:
        out += [f"### {q}", "", "", ""]
    return "\n".join(out)
