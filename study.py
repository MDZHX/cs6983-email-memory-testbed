"""Run the user study: one command per participant, both sessions in order, on one page.

The facilitator runs ./study.sh P1 (or P2) from the repository folder; it checks the setup, then runs
this file inside Docker. Each participant does two sessions (the team's study plan):

  P1: A (context_one_offs) with the baseline, then B (extension_drift) with the improved agent (v2)
  P2: A with the improved agent, then B with the baseline

Between the sessions the page asks the participant to let the facilitator know; the facilitator runs
the interview, then presses Enter here to start session 2 on the same page. Each session is saved like a
human-mode run (runs/<case>/[v2/]human/run-NN/), with the session id (P1-S1, ...) as the participant.

  python study.py P1               both sessions
  python study.py P1 --session 2   session 2 only, e.g. after it failed or was stopped
  python study.py practice         a rehearsal for the facilitator: P1's sessions, saved to runs/_practice/
"""

import os
import sys

if __name__ == "__main__" and os.environ.get("TESTBED_IN_DOCKER") != "1":  # set by the Dockerfile
    sys.exit("Start the study with ./study.sh P1 (or P2), from the repository folder.")

import argparse
import json
import traceback

from run import _rel, save_human_run
from testbed import config
from testbed.agent import LLM, BudgetExceeded, MalformedOutput
from testbed.case import CaseError, load_case
from testbed.outputs import condition_dir
from testbed.runner import run_case
from testbed.trace import now

# participant -> sessions in order: (session, case folder, agent version). Never shown to the participant.
STUDY = {
    "P1": [("S1", "cases/context_one_offs", "baseline"), ("S2", "cases/extension_drift", "v2")],
    "P2": [("S1", "cases/context_one_offs", "v2"), ("S2", "cases/extension_drift", "baseline")],
}

BETWEEN = "Part 1 is done, and your answers are saved. Please let the facilitator know."
LAST = "You're finished, and your answers are saved. Please let the facilitator know."


def saved_runs(case_id: str, variant: str, session_id: str) -> list:
    """Run folders already saved for this session id, so a session isn't run twice by mistake."""
    out = []
    for cfg in sorted(condition_dir(case_id, "human", variant).glob("run-[0-9]*/config.json")):
        try:
            if json.loads(cfg.read_text()).get("participant") == session_id:
                out.append(cfg.parent)
        except (OSError, ValueError):
            pass
    return out


def main(argv=None, client=None, ask=input) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("participant", choices=[*STUDY, "practice"])
    ap.add_argument("--session", type=int, choices=[1, 2], help="start at this session (default 1)")
    ap.add_argument("--port", type=int, default=8765, help=argparse.SUPPRESS)  # must match compose.yaml
    ap.add_argument("--budget", type=float, default=config.DEFAULT_BUDGET_USD, help=argparse.SUPPRESS)
    a = ap.parse_args(argv)
    if a.participant == "practice":  # real model, P1's plan, kept apart from the study's run folders
        config.RUNS_DIR = config.RUNS_DIR / "_practice"
        print(f"Practice run: P1's sessions, saved to {_rel(config.RUNS_DIR)}/ (not part of the study).")
    plan = STUDY.get(a.participant, STUDY["P1"])[(a.session or 1) - 1:]

    sessions = []
    for sid, folder, variant in plan:
        try:
            case, _ = load_case(folder)
        except (CaseError, OSError) as e:
            print(f"ERROR: {e}")
            return 1
        session_id = f"{a.participant}-{sid}"
        done = saved_runs(case["id"], variant, session_id)
        if done:
            print(f"\nSession {session_id} is already saved in {_rel(done[-1])}.")
            if a.session is None and len(plan) == 2 and sid == "S1":
                print(f"To run only session 2: ./study.sh {a.participant} --session 2")
            if ask("Run it again anyway? Type yes to run it again, or press Enter to stop: ").strip().lower() != "yes":
                print("Stopped; nothing was run.")
                return 1
        sessions.append((session_id, case, variant))

    from testbed.webui import run_session, serve
    llm = LLM(budget_usd=a.budget, client=client)
    bridge, server = serve(a.port)
    print(f"\nParticipant {a.participant}: {len(sessions)} session(s).")
    print(f"Open http://localhost:{a.port}/ in a browser and hand it to the participant. (Ctrl-C to stop.)")
    current = sessions[0][0]
    try:
        for i, (session_id, case, variant) in enumerate(sessions):
            current = session_id
            last = i == len(sessions) - 1
            print(f"\n== Session {session_id} started. Waiting for the participant...")
            started = now()

            def save(res, answers, case=case, session_id=session_id, variant=variant, started=started):
                return save_human_run(llm, case, session_id, variant, started, res, answers)

            run_dir = run_session(llm, case, session_id, bridge, run_case, save, variant,
                                  done_message=LAST if last else BETWEEN)
            print(f"== Session {session_id} saved. Interview notes: {_rel(run_dir / 'interview.md')}")
            if not last:
                current = sessions[i + 1][0]  # session 1 is safe on disk from here on
                ask(f"\nRun the interview for {session_id} now. When it's done and the participant is ready, "
                    f"press Enter to start session 2 on the same page: ")
        print(f"\nAll done for {a.participant}. After the interview, ask the comparison questions "
              f"(at the end of the {sessions[-1][0]} interview notes).")
    except (Exception, KeyboardInterrupt) as e:  # BudgetExceeded, MalformedOutput, Ctrl-C, ...
        if not isinstance(e, (KeyboardInterrupt, EOFError, BudgetExceeded, MalformedOutput)):
            traceback.print_exc()
        print(f"\nStopped ({type(e).__name__}: {e or 'interrupted'}). Session {current} was not saved; "
              f"any session before it is.")
        print(f"To run it again: ./study.sh {a.participant} --session {current[-1]}")
        return 1
    finally:
        server.shutdown()
        print(f"spent ${llm.usage.cost:.3f} ({llm.usage.calls} API calls)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
