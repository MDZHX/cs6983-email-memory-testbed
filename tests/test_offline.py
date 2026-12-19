"""End-to-end plumbing test with a scripted fake OpenAI client: no API calls, no cost.

  docker compose run --rm --entrypoint python testbed tests/test_offline.py
"""

import os
import sys

if __name__ == "__main__" and os.environ.get("TESTBED_IN_DOCKER") != "1":  # set by the Dockerfile
    sys.exit("Run this through Docker, from the repository folder (see README.md), e.g.\n"
             "  docker compose run --rm testbed cases/<case> --validate")

import json
import shutil
import socket
import threading
import time
import urllib.error
import urllib.request
import tempfile
from pathlib import Path
from types import SimpleNamespace as NS

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import run  # noqa: E402
from testbed import config  # noqa: E402
from testbed.case import CaseError, load_case  # noqa: E402
from testbed.memory import MEMORY_EVIDENCE, MemoryStore  # noqa: E402


def _usage():
    return NS(input_tokens=1000, output_tokens=100, input_tokens_details=NS(cached_tokens=0))


def _call(name, args, i):
    return NS(type="function_call", call_id=f"c{i}", name=name, arguments=json.dumps(args))


def _say(text):
    return NS(type="message", content=[NS(type="output_text", text=text)])


def _judge(kw):
    """Plays the judge: labels every item it is given (first preference wrong_scope, the rest correct)."""
    prompt = kw["input"][0]["content"]
    if "ANSWER-KEY ITEMS" in prompt:
        items = json.loads(prompt.split("ANSWER-KEY ITEMS\n\n", 1)[1])
        out = [{"id": it["id"], "memory_quote": "", "reason": "fake",
                "outcome": ("wrong_scope" if n == 0 else "correct") if it["type"] == "preference"
                else "not_saved" if it["type"] == "one-off" else "retired",
                "scope_error": "too_narrow" if n == 0 and it["type"] == "preference" else "none"}
               for n, it in enumerate(items)]
    else:
        checks = json.loads(prompt.split("CHECKLIST\n\n", 1)[1])
        out = [{"id": c["id"], "holds": c["kind"] == "must", "draft_quote": "", "reason": "fake"} for c in checks]
    return NS(output=[_say(json.dumps({"items": out}))], usage=_usage())


class FakeResponses:
    """Plays a plausible agent: views memory, drafts, and saves a note after a revision. When
    past_conversations is offered, it reads that first. Records (phase, tool offered) for every agent call."""
    n = 0
    seen: list = []

    def create(self, **kw):
        FakeResponses.n += 1
        i = FakeResponses.n
        if "text" in kw:
            return _judge(kw)
        convo, last = kw["input"], kw["input"][-1]
        names = [it["name"] for it in convo if it.get("type") == "function_call"]
        offered = any(t["name"] == "past_conversations" for t in kw["tools"])
        feedback = any(it.get("role") == "user" and it["content"].startswith(("I edited it", "I sent it"))
                       for it in convo)
        FakeResponses.seen.append(("feedback" if feedback else "final", offered))
        if last.get("role") == "user" and "edited it before sending" in last["content"]:
            item = (_call("past_conversations", {}, i) if offered else
                    _call("memory", {"command": "create", "path": "/memories/notes.md",
                                     "file_text": "- Students: sign Jane"}, i))
        elif last.get("type") == "function_call_output" and names[-1] == "past_conversations":
            item = _call("memory", {"command": "create", "path": "/memories/notes.md",
                                    "file_text": "- Students: sign Jane"}, i)
        elif last.get("type") == "function_call_output" and names[-1] == "memory" and "save_draft" in names:
            item = _say("Noted for next time.")
        elif "memory" not in names:
            item = _call("memory", {"command": "view", "path": "/memories"}, i)
        elif "save_draft" not in names:
            item = _call("save_draft", {"subject": "Update", "body": "Hi all,\n\nQuiz moves to Monday.\n\nJane"}, i)
        else:
            item = _say("Draft saved.")
        return NS(output=[NS(type="reasoning"), item], usage=_usage())


def test_memory_store():
    m = MemoryStore()
    assert m.call({"command": "create", "path": "/memories/a.md", "file_text": "x\ny"}).startswith("File created")
    assert "     2\ty" in m.call({"command": "view", "path": "/memories/a.md"})
    assert m.call({"command": "str_replace", "path": "/memories/a.md", "old_str": "y", "new_str": "z"}) \
        == "The memory file has been edited."
    assert m.call({"command": "insert", "path": "/memories/a.md", "insert_line": 0, "insert_text": "top"}) \
        .endswith("edited.")
    assert m.files["/memories/a.md"] == "top\nx\nz"
    assert "outside" in m.call({"command": "view", "path": "/etc/passwd"})
    assert "outside" in m.call({"command": "view", "path": "/memories/../x"})
    assert m.call({"command": "rename", "old_path": "/memories/a.md", "new_path": "/memories/b.md"}) \
        .startswith("Successfully")
    assert m.call({"command": "delete", "path": "/memories/b.md"}).startswith("Successfully")
    assert m.files == {}


def test_cases():
    config.RUNS_DIR = Path(tempfile.mkdtemp())
    client = NS(responses=FakeResponses())
    folders = sorted(p.parent for p in (ROOT / "cases").glob("*/final_task.md"))
    assert len(folders) >= 2, folders  # the template and at least one real case
    for folder in folders:
        assert run.main([str(folder), "--validate"]) == 0, folder
    committee = str(ROOT / "cases" / "disclosure_committee")
    assert run.main([committee, "--runs", "2", "--budget", "5"], client=client) == 0
    assert run.main([committee, "--runs", "1", "--condition", "none", "--budget", "5"], client=client) == 0

    base = config.RUNS_DIR / "disclosure_committee"
    assert sorted(p.name for p in base.glob("run-*")) == ["run-01", "run-02"]
    run1 = base / "run-01"
    for name in ("trajectory.json", "reward.json", "config.json", "reward_details.json", "report.md"):
        assert (run1 / name).exists(), name

    reward = json.loads((run1 / "reward.json").read_text())
    assert reward == {"prefs_correct": 1, "prefs_wrong_scope": 1, "prefs_missed": 0, "one_offs_wrongly_saved": 0,
                      "outdated_kept": 0, "draft_correct": 1, "draft_asked_clarification": 0}, reward

    calls = json.loads((run1 / "reward_details.json").read_text())["judge_calls"]
    assert [c["judge"] for c in calls] == ["memory_judgment", "draft_judgment"], calls
    assert all(c["instructions"] and c["input"] and c["output"] for c in calls)

    steps = json.loads((run1 / "trajectory.json").read_text())["steps"]
    assert all(st["timestamp"].endswith("Z") and "T" in st["timestamp"] for st in steps)
    assert [st["timestamp"] for st in steps] == sorted(st["timestamp"] for st in steps)
    kinds = {st["type"] for st in steps}
    assert {"session_start", "message", "tool_call", "tool_result", "memory_snapshot"} <= kinds, kinds
    assert steps[0]["type"] == "memory_snapshot" and steps[0]["files"] == {}  # reset: starts from seed memory
    sessions = [st for st in steps if st["type"] == "session_start"]
    assert len(sessions) == 9 and sessions[-1]["session"] == "final"
    assert any(st.get("prefilled") for st in steps)
    assert any(st["type"] == "tool_call" and st["tool"] == "save_draft" and not st.get("prefilled") for st in steps)

    cfg = json.loads((run1 / "config.json").read_text())
    assert cfg["mode"] == "simulated_user" and cfg["condition"] == "full" and cfg["model"]["id"] == config.MODEL
    details = json.loads((run1 / "reward_details.json").read_text())
    assert details["memory_items"][0]["scope_error"] == "too_narrow"
    assert "## Scoring" in (run1 / "report.md").read_text()

    control = json.loads((base / "no_memory" / "run-01" / "reward.json").read_text())
    assert "prefs_correct" not in control and control["draft_correct"] == 1, control
    summary = (base / "summary.md").read_text()
    assert "Memory breakdown in 2 of 2 runs; draft breakdown in 0 of 2 runs." in summary, summary

    # a case with an outdated item: the judge is asked kept | retired, and outdated_kept is reported
    drift = str(ROOT / "cases" / "extension_drift")
    assert run.main([drift, "--runs", "1", "--budget", "5"], client=client) == 0
    drift_run = config.RUNS_DIR / "extension_drift" / "run-01"
    assert json.loads((drift_run / "reward.json").read_text())["outdated_kept"] == 0
    assert "| outdated | **retired** |" in (drift_run / "report.md").read_text()


def test_variants():
    """v1/v2: same prompt except the scope line; v2's tool only in feedback rounds, earlier rounds only."""
    from testbed import agent
    from testbed.memory import MEMORY_TOPIC, MEMORY_TOPIC_V1
    case, _ = load_case(ROOT / "cases" / "disclosure_committee")
    persona, first = case["persona"], case["persona"]["first_name"]
    base = agent.system_prompt(persona, "2026-10-01")
    assert base == agent.system_prompt(persona, "2026-10-01", "baseline")
    assert MEMORY_TOPIC.format(first_name=first) in base
    v1 = agent.system_prompt(persona, "2026-10-01", "v1")
    assert v1 == base.replace(MEMORY_TOPIC.format(first_name=first), MEMORY_TOPIC_V1.format(first_name=first))
    assert agent.system_prompt(persona, "2026-10-01", "v2_tool") == v1  # v2_tool differs only by the tool
    from testbed.memory import MEMORY_EVIDENCE
    v2 = agent.system_prompt(persona, "2026-10-01", "v2")
    assert v2 == v1.replace(MEMORY_TOPIC_V1.format(first_name=first),
                            MEMORY_TOPIC_V1.format(first_name=first) + " " + MEMORY_EVIDENCE)  # v2: one line more
    assert agent.tools_for("v2", "feedback", first) == agent.TOOLS  # and no extra tool
    for v in ("baseline", "v1"):
        assert agent.tools_for(v, "feedback", first) == agent.tools_for(v, "final", first) == agent.TOOLS
    assert agent.tools_for("v2_tool", "final", first) == agent.TOOLS
    assert [t["name"] for t in agent.tools_for("v2_tool", "feedback", first)][-1] == "past_conversations"

    config.RUNS_DIR = Path(tempfile.mkdtemp())
    client = NS(responses=FakeResponses())
    committee = str(ROOT / "cases" / "disclosure_committee")
    for bad in (["--condition", "none"], ["--condition", "seed"]):
        try:
            run.main([committee, "--agent", "v1", *bad])
        except SystemExit as e:
            assert e.code == 2
        else:
            raise AssertionError(f"--agent v1 {bad} was accepted")

    FakeResponses.seen = []
    assert run.main([committee, "--agent", "v1", "--budget", "5"], client=client) == 0
    assert not any(offered for _, offered in FakeResponses.seen)
    v1_run = config.RUNS_DIR / "disclosure_committee" / "v1" / "run-01"
    cfg = json.loads((v1_run / "config.json").read_text())
    assert cfg["agent"]["variant"] == "v1" and cfg["agent"]["name"] == "email-assistant-v1"
    assert MEMORY_TOPIC_V1.format(first_name="{first_name}") in cfg["agent"]["memory_instructions"]

    FakeResponses.seen = []
    assert run.main([committee, "--agent", "v2_tool", "--budget", "5"], client=client) == 0
    assert ("feedback", True) in FakeResponses.seen
    assert ("final", True) not in FakeResponses.seen and ("feedback", False) not in FakeResponses.seen
    v2_run = config.RUNS_DIR / "disclosure_committee" / "v2_tool" / "run-01"
    steps = json.loads((v2_run / "trajectory.json").read_text())["steps"]
    outputs, session = [], None
    for st in steps:
        if st["type"] == "session_start":
            session = st["session"]
        if st["type"] == "tool_result" and st["tool"] == "past_conversations":
            outputs.append((session, json.loads(st["output"])["conversations"]))
    rounds = [s["id"] for s in case["feedback_sessions"]]
    assert outputs and all(sess in rounds for sess, _ in outputs), outputs  # none in the final task
    for sess, convs in outputs:
        assert len(convs) == rounds.index(sess)  # earlier rounds only, never the current one
        for c, s in zip(convs, case["feedback_sessions"]):
            # only what she saw: no memory-update turns or replies from the agent
            assert set(c) == {"date", "request", "your_draft", "reply"} and c["date"] == s["date"]
            assert c["your_draft"]["body"] == s["draft"].strip()
            assert c["reply"].startswith(("I edited it", "I sent it"))
    assert "**past_conversations calls:** 1" in (v2_run / "report.md").read_text()
    summary = (config.RUNS_DIR / "disclosure_committee" / "summary.md").read_text()
    assert "## agent variant v1:" in summary and "## agent variant v2_tool:" in summary, summary

    assert run.main([committee, "--agent", "v2", "--budget", "5"], client=client) == 0
    cfg = json.loads((config.RUNS_DIR / "disclosure_committee" / "v2" / "run-01" / "config.json").read_text())
    assert MEMORY_EVIDENCE in cfg["agent"]["memory_instructions"] and cfg["agent"]["tools"]["feedback"] == \
        ["memory", "lookup_contact", "save_draft"], cfg["agent"]
    assert not (config.RUNS_DIR / "disclosure_committee" / "run-01").exists()  # baseline folders untouched


class GlitchyResponses(FakeResponses):
    """FakeResponses, except the first agent call after a revision returns runaway tool-call arguments
    (as the real model once did), and `always` keeps doing so."""

    def __init__(self, always=False):
        self.always, self.glitched = always, 0

    def create(self, **kw):
        last = kw["input"][-1]
        if "text" not in kw and last.get("role") == "user" and "edited it before sending" in last["content"] \
                and (self.always or not self.glitched):
            self.glitched += 1
            junk = '{"command": "view", "path": "/memories"' + " " * (config.MAX_TOOL_ARG_CHARS + 10) + "}"
            return NS(output=[NS(type="function_call", call_id="cx", name="memory", arguments=junk)], usage=_usage())
        return super().create(**kw)


def test_malformed_guard():
    """A response with runaway or invalid tool-call arguments is never replayed: it is logged and asked again;
    if it never recovers, that run is skipped and the invocation goes on."""
    from testbed.agent import _malformed
    assert _malformed('{"command": "view"}') is None and _malformed(None) is None
    assert "not valid JSON" in _malformed('{"command": ')
    assert "characters" in _malformed('{"a": "' + "x" * config.MAX_TOOL_ARG_CHARS + '"}')

    config.RUNS_DIR = Path(tempfile.mkdtemp())
    drift = str(ROOT / "cases" / "extension_drift")
    assert run.main([drift, "--budget", "5"], client=NS(responses=GlitchyResponses())) == 0
    run1 = config.RUNS_DIR / "extension_drift" / "run-01"
    steps = json.loads((run1 / "trajectory.json").read_text())["steps"]
    bad = [st for st in steps if st["type"] == "malformed_call"]
    assert len(bad) == 1 and bad[0]["tool"] == "memory" and "characters" in bad[0]["reason"], bad
    assert not any(st["type"] == "tool_call" and st.get("tool_call_id") == "cx" for st in steps)
    assert "Malformed tool calls discarded and asked again:** 1" in (run1 / "report.md").read_text()

    assert run.main([drift, "--runs", "2", "--budget", "5"], client=NS(responses=GlitchyResponses(always=True))) == 0
    assert sorted(p.name for p in (config.RUNS_DIR / "extension_drift").glob("run-*")) == ["run-01"]


def test_case_errors():
    """A broken case folder is rejected with every problem listed, before any API call."""
    tmp = Path(tempfile.mkdtemp()) / "xx_broken"
    shutil.copytree(ROOT / "cases" / "_template", tmp)
    key = tmp / "answer_key.yaml"
    text = key.read_text()
    replaced_by = next(line for line in text.splitlines() if line.strip().startswith("replaced_by:"))
    key.write_text(text.replace("evidence: [01_office_hours]     #", "evidence: [02_missing]     #")
                   .replace(replaced_by + "\n", ""))  # an outdated item without replaced_by
    (tmp / "feedback_rounds" / "01_office_hours.md").write_text("---\nto: cs4100-students@univ.edu\n---\n## Request\nx\n")
    try:
        load_case(tmp)
    except CaseError as e:
        msg = str(e)
        assert "02_missing" in msg and "## Draft" in msg and "## Sent" in msg and "replaced_by" in msg, msg
    else:
        raise AssertionError("broken case was accepted")


def _free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def _http(port, path, data=None):
    req = urllib.request.Request(f"http://127.0.0.1:{port}{path}", method="POST" if data is not None else "GET",
                                 data=json.dumps(data).encode() if data is not None else None,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            return json.loads(r.read() or b"null") if path != "/" else r.read().decode()
    except urllib.error.HTTPError as e:
        return json.loads(e.read())


def test_human_mode(variant="baseline"):
    """A scripted 'participant' clicks through the local web page, as a person would."""
    config.RUNS_DIR = Path(tempfile.mkdtemp())
    case_runs = config.RUNS_DIR / "disclosure_committee"
    run_dir = (case_runs if variant == "baseline" else case_runs / variant) / "human" / "run-01"
    port = _free_port()
    committee = str(ROOT / "cases" / "disclosure_committee")
    client = NS(responses=FakeResponses())
    result = {}
    t = threading.Thread(target=lambda: result.update(code=run.main(
        [committee, "--mode", "human", "--participant", "P99", "--port", str(port), "--budget", "5",
         "--agent", variant],
        client=client)), daemon=True)
    t.start()
    seen, deadline = [], time.time() + 60
    saved_when_done = None  # is the run already on disk when the page first shows the end screen?
    while t.is_alive() and time.time() < deadline:
        try:
            st = _http(port, "/state")
        except OSError:
            time.sleep(0.05)
            continue
        if not st.get("needs_answer"):
            if st["step"] == "done" and saved_when_done is None:
                saved_when_done = (run_dir / "reward.json").exists()
            time.sleep(0.02)
            continue
        seen.append(st["step"])
        if st["step"] == "revise":
            answer = {"sent": st["draft"] + "\n(edited by P99)",
                      "comment": "only for this one" if st["number"] == 2 else ""}
        elif st["step"] == "survey":
            assert all(len(q["labels"]) == 2 for q in st["questions"])
            answer = {"answers": {q["name"]: 5 for q in st["questions"]}}
        else:
            answer = {}
        assert "<h2>" in st["card_html"] and "Elena" in st["card_html"], st["step"]  # on every page
        if st["step"] == "intro":
            assert "Elena" in _http(port, "/") or "Email assistant study" in _http(port, "/")
            assert _http(port, "/submit", {"seq": st["seq"] - 1})["ok"] is False  # stale answers are refused
        assert _http(port, "/submit", {"seq": st["seq"], **answer})["ok"], st["step"]
    t.join(10)
    assert result.get("code") == 0, (result, seen)
    assert saved_when_done is True, saved_when_done  # "Thank you" appears only after the run is saved
    assert seen == ["intro"] + ["revise", "reply"] * 8 + ["final", "survey", "reveal", "survey"], seen

    for name in ("trajectory.json", "reward.json", "config.json", "survey.json", "interview.md"):
        assert (run_dir / name).exists(), name
    cfg = json.loads((run_dir / "config.json").read_text())
    assert cfg["mode"] == "human_user" and cfg["participant"] == "P99" and cfg["agent"]["variant"] == variant
    if variant == "v2":
        assert MEMORY_EVIDENCE.format(first_name="Elena") in cfg["agent"]["memory_instructions"]
    saved = json.loads((run_dir / "survey.json").read_text())
    assert saved["answers"] == {"perceived_understanding": 5, "perceived_control": 5, "cognitive_load": 5,
                                "memory_agreement": 5, "result_fit": 5}, saved["answers"]
    assert "No effort" in saved["questions"]["cognitive_load"]["scale"]
    assert "Elena's needs" in saved["questions"]["result_fit"]["text"]
    steps = json.loads((run_dir / "trajectory.json").read_text())["steps"]
    revisions = [st["text"] for st in steps if st["type"] == "message" and st["role"] == "user"
                 and st["text"].startswith("I edited it")]
    assert len(revisions) == 8 and all("(edited by P99)" in r for r in revisions)
    assert revisions[1].endswith("only for this one") and not revisions[0].endswith("only for this one")
    notes = (run_dir / "interview.md").read_text()
    assert "## 1. What do you think the AI remembered" in notes and "### Trade-off" in notes and "{" not in notes
    summary = (case_runs / "summary.md").read_text()
    assert ("human mode" if variant == "baseline" else f"agent variant {variant}: full case, human mode") in summary, summary


def _click_through(port, thread, done_messages):
    """Answer every page as a participant would, until the program ends; returns the steps answered."""
    seen, deadline, last_done = [], time.time() + 120, None
    while thread.is_alive() and time.time() < deadline:
        try:
            st = _http(port, "/state")
        except OSError:
            time.sleep(0.05)
            continue
        if not st.get("needs_answer"):
            if st["step"] == "done" and st["seq"] != last_done:
                last_done = st["seq"]
                done_messages.append(st.get("message"))
            time.sleep(0.02)
            continue
        seen.append(st["step"])
        answer = ({"sent": st["draft"] + "\n(edited)", "comment": ""} if st["step"] == "revise"
                  else {"answers": {q["name"]: 4 for q in st["questions"]}} if st["step"] == "survey" else {})
        assert _http(port, "/submit", {"seq": st["seq"], **answer})["ok"], st["step"]
    return seen


def test_study():
    """./study.sh P1: both sessions in the study plan's order and versions, on one page, with a pause."""
    import study
    config.RUNS_DIR = Path(tempfile.mkdtemp())
    one_case = ["intro"] + ["revise", "reply"]
    survey_part = ["final", "survey", "reveal", "survey"]

    def go(argv, answers=("",)):
        port, prompts, done, result = _free_port(), [], [], {}
        replies = list(answers)
        ask = lambda prompt: prompts.append(prompt) or (replies.pop(0) if replies else "")
        t = threading.Thread(target=lambda: result.update(code=study.main(
            [*argv, "--port", str(port)], client=NS(responses=FakeResponses()), ask=ask)), daemon=True)
        t.start()
        seen = _click_through(port, t, done)
        t.join(10)
        return result.get("code"), seen, prompts, done

    code, seen, prompts, done = go(["P1"])
    assert code == 0, code
    assert seen == ["intro"] + ["revise", "reply"] * 7 + survey_part + ["intro"] + ["revise", "reply"] * 5 + survey_part, seen
    assert done == [study.BETWEEN, study.LAST], done
    assert len(prompts) == 1 and "press Enter to start session 2" in prompts[0], prompts
    s1 = config.RUNS_DIR / "context_one_offs" / "human" / "run-01"
    s2 = config.RUNS_DIR / "extension_drift" / "v2" / "human" / "run-01"
    for d, pid, variant in ((s1, "P1-S1", "baseline"), (s2, "P1-S2", "v2")):
        cfg = json.loads((d / "config.json").read_text())
        assert cfg["participant"] == pid and cfg["agent"]["variant"] == variant, (d, cfg["participant"])
        assert json.loads((d / "survey.json").read_text())["participant"] == pid
        assert (d / "interview.md").exists()

    # running a saved session again needs a typed "yes"; Enter stops without running anything
    code, seen, prompts, _ = go(["P1", "--session", "2"], answers=("",))
    assert code == 1 and seen == [] and "already saved" not in prompts[0] and "again" in prompts[0], (code, prompts)
    assert not (config.RUNS_DIR / "extension_drift" / "v2" / "human" / "run-02").exists()

    # P2, session 2 only: B with the baseline, no pause
    code, seen, prompts, done = go(["P2", "--session", "2"])
    assert code == 0 and prompts == [] and done == [study.LAST], (code, prompts, done)
    assert seen == ["intro"] + ["revise", "reply"] * 5 + survey_part, seen
    cfg = json.loads((config.RUNS_DIR / "extension_drift" / "human" / "run-01" / "config.json").read_text())
    assert cfg["participant"] == "P2-S2" and cfg["agent"]["variant"] == "baseline"

    # practice: P1's plan, saved under runs/_practice/, not in the study's folders
    study_runs = config.RUNS_DIR
    code, seen, _, _ = go(["practice", "--session", "2"])
    assert code == 0 and seen == ["intro"] + ["revise", "reply"] * 5 + survey_part, (code, seen)
    assert (study_runs / "_practice" / "extension_drift" / "v2" / "human" / "run-01" / "survey.json").exists()
    assert not (study_runs / "extension_drift" / "v2" / "human" / "run-02").exists()


if __name__ == "__main__":
    test_case_errors()
    test_memory_store()
    test_cases()
    test_variants()
    test_malformed_guard()
    test_human_mode()
    test_human_mode("v2")
    test_study()
    print("\nall offline tests passed")
