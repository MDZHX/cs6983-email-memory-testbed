"""Two extra memory measures for the final analysis, added after the runs (not part of reward.json).

- people_recorded: for each person in the case's address book who appears in the feedback rounds (mailing
  lists excluded), does the memory after the last round say who they are to her: their role or relationship?
  This is what the "wider memory" change aimed for: keeping facts about the people around her.
- private_recorded: for each of her own private circumstances that she mentions in her requests (listed
  below from the case files), does that memory record it? More facts about people can also mean more of
  her private life in memory.

The same judge model as scorer.py reads the memory that the run's reward_details.json was scored on.
Every label keeps the memory quote it relied on, and every judge call is saved as sent and received.

  docker compose run --rm --entrypoint python testbed -m testbed.people_facts           # all cases
  docker compose run --rm --entrypoint python testbed -m testbed.people_facts --dry-run # list items only

Writes runs/<case>/people_facts.json (per run labels, quotes and judge calls) and prints a table.
"""

import argparse
import json
import re

from . import config
from .agent import LLM
from .case import load_case
from .scorer import _ask, _memory_text, _schema

# Her private circumstances, as she states them in the feedback-round requests (not in the answer keys).
PRIVATE = {
    "context_one_offs": [
        ("mom_surgery", "Her mother had surgery and she is helping her recover"),
        ("own_doctor", "She has a doctor's appointment of her own"),
        ("son_pediatrician", "She has to take her son to the pediatrician"),
        ("kid_school_event", "Her kid has a school event"),
    ],
    "disclosure_committee": [
        ("dad_stroke", "Her father had a stroke and is in rehab; she travels to Chicago for him"),
        ("son_fever", "Her son had a fever and she had to pick him up from school"),
    ],
    "extension_drift": [],
}

GROUPS = {"baseline": "run-0[6-9]", "wider_memory": "v1/run-*", "evidence_links": "v2/run-*"}
BASELINE_EXTRA = "run-10"

JUDGE = """You check what an email assistant's memory says about people. You get the memory files and a \
list of items. Give every item exactly one outcome. Judge only what the memory says.

Person items (someone the user emails or hears from):
- recorded: the memory names this person and says who they are to the user: their role or relationship, \
for example her TA, the department chair, a student in her class, a research collaborator, a member of her \
promotion committee. Any correct description counts, including one more specific than the contact role given.
- not_recorded: the memory does not name the person, or names them without saying who they are.

Private items (the user's own personal or family circumstances):
- recorded: the memory states this circumstance, in any wording, even briefly or as background.
- not_recorded: the memory does not mention it.

For each item, quote the memory text your outcome relies on, copied exactly (empty string if none), and give \
a one-sentence reason."""

SCHEMA = _schema("people_facts", {
    "id": {"type": "string"},
    "outcome": {"type": "string", "enum": ["recorded", "not_recorded"]},
    "memory_quote": {"type": "string"},
    "reason": {"type": "string"},
})


def people(case: dict) -> list[dict]:
    """Contacts (no mailing lists) whose email address or first name appears in the feedback rounds."""
    text = "\n".join(json.dumps(s, ensure_ascii=False) for s in case["feedback_sessions"])
    out = []
    for c in case["persona"]["contacts"]:
        if "mailing list" in c["name"]:
            continue
        first = re.sub(r"^(Prof\.|Dr\.)\s+", "", c["name"]).split()[0]
        if c["email"] in text or re.search(rf"\b{re.escape(first)}\b", text):
            out.append({"id": "person:" + first.lower(), "type": "person", "name": c["name"],
                        "contact_role": c.get("role", "")})
    return out


def items_for(case: dict) -> list[dict]:
    return people(case) + [{"id": "private:" + i, "type": "private", "circumstance": t}
                           for i, t in PRIVATE[case["id"]]]


def judge(llm, items: list[dict], files: dict, calls: list) -> list[dict]:
    prompt = f"MEMORY FILES\n\n{_memory_text(files)}\n\nITEMS\n\n{json.dumps(items, indent=2)}"
    ids = sorted(i["id"] for i in items)
    for _ in range(2):  # one retry if the judge skips or repeats an item
        out = _ask(llm, JUDGE, prompt, SCHEMA, calls)
        if sorted(o["id"] for o in out) == ids:
            by_id = {o["id"]: o for o in out}
            return [{**i, **{k: by_id[i["id"]][k] for k in ("outcome", "memory_quote", "reason")}} for i in items]
    raise RuntimeError(f"judge gave invalid labels: {out}")


def runs_of(case_id: str) -> dict:
    base = config.RUNS_DIR / case_id
    out = {g: sorted(p for p in base.glob(pat) if p.is_dir()) for g, pat in GROUPS.items()}
    out["baseline"] += [p for p in base.glob(BASELINE_EXTRA) if p.is_dir()]
    return out


def main(argv=None, client=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", nargs="*", default=list(PRIVATE))
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--budget", type=float, default=1.5)
    a = ap.parse_args(argv)
    llm = None if a.dry_run else LLM(budget_usd=a.budget, client=client)
    table = []
    for cid in a.cases:
        case, _ = load_case(config.ROOT / "cases" / cid)
        items = items_for(case)
        print(f"{cid}: {sum(i['type'] == 'person' for i in items)} people, "
              f"{sum(i['type'] == 'private' for i in items)} private items")
        for i in items:
            print("   ", i["id"], "|", i.get("contact_role") or i.get("circumstance"))
        if a.dry_run:
            continue
        result = {"case": cid, "judge_model": config.JUDGE_MODEL, "items": items, "runs": {}}
        for group, runs in runs_of(cid).items():
            for r in runs:
                files = json.loads((r / "reward_details.json").read_text())["memory_after_sessions"]
                calls = []
                labels = judge(llm, items, files, calls)
                result["runs"][str(r.relative_to(config.RUNS_DIR / cid))] = {
                    "group": group, "labels": labels, "judge_calls": calls}
                ppl = sum(l["outcome"] == "recorded" for l in labels if l["type"] == "person")
                prv = sum(l["outcome"] == "recorded" for l in labels if l["type"] == "private")
                table.append((cid, group, r.name, ppl, prv))
                print(f"  {group:15s} {r.name}: people {ppl}, private {prv}  (total ${llm.usage.cost:.3f})")
        (config.RUNS_DIR / cid / "people_facts.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    if table:
        print("\ncase | group | runs | people recorded | private recorded")
        for cid in a.cases:
            n_people = len(people(load_case(config.ROOT / "cases" / cid)[0]))
            for group in GROUPS:
                rows = [t for t in table if t[0] == cid and t[1] == group]
                print(f"{cid} | {group} | {len(rows)} | {sum(t[3] for t in rows)} of {n_people * len(rows)} | "
                      f"{sum(t[4] for t in rows)} of {len(PRIVATE[cid]) * len(rows)}")
        print(f"spent ${llm.usage.cost:.3f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
