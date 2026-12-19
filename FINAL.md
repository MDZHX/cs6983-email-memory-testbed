# Final report: code and runs

CS 6983. This page maps the final report, *What an Email Assistant Learns from Your Edits*, to the code and
run outputs in this repository. How to install and run the testbed is in the [README](README.md). The test
case check submission is [SUBMISSION.md](SUBMISSION.md), kept as submitted at tag `test-case-check`.

## The agents

| Report name | Code | What changes |
|---|---|---|
| Baseline | `--agent baseline` (default) | The agent from the test case check |
| Wider memory | `--agent v1` | The memory scope line covers writing her emails, not only her writing preferences |
| Our agent (wider memory + evidence links) | `--agent v2` | Also asks each preference to list the emails behind it and any that contradict it |

All three are defined in [`testbed/variants.py`](testbed/variants.py); everything else (runner, scripted
user, scorer, answer keys, web page) is shared. Both modes and the output files are the same for every agent.

```bash
docker compose run --rm testbed cases/<case> --agent v2 --runs 5         # automated runs
docker compose run --rm --service-ports testbed cases/<case> --mode human --participant P1-S2 --agent v2
docker compose run --rm --entrypoint python testbed tests/test_offline.py  # code check, no API calls
```

## Where each part of the report comes from

| Report | Where |
|---|---|
| Test cases and answer keys | `cases/<case>/`, write-ups in `docs/<case>.md` |
| Baseline runs submitted in November | `runs/<case>/run-01` … `run-05` |
| December baseline | `runs/<case>/run-06` … `run-10` |
| Wider memory, our agent | `runs/<case>/v1/`, `runs/<case>/v2/` |
| Empty-memory controls | `runs/<case>/no_memory/` |
| People recorded with who they are to her | [`testbed/people_facts.py`](testbed/people_facts.py) (LLM judge over the final memory); results in `runs/<case>/people_facts.json` |
| Set-aside variants (Appendix B) | `runs/<case>/discarded/`, each with a README |
| Hand review of judge labels (Limitations) | [`evidence/extension_drift/manual-review.md`](evidence/extension_drift/manual-review.md) |
| User study sessions | `runs/context_one_offs/human/` and `runs/extension_drift/v2/human/` (P1), `runs/context_one_offs/v2/human/` and `runs/extension_drift/human/` (P2). Each `run-01` holds the trajectory, scores, `survey.json` and `interview.md` |
| User study setup | [`study.sh`](study.sh) / [`study.py`](study.py) (one command per participant) and [`docs/user_study_facilitator.md`](docs/user_study_facilitator.md) |
| Metrics, survey and interview questions | [`METRICS.md`](METRICS.md) |

Every run folder has `trajectory.json`, `reward.json` and `config.json`, plus `reward_details.json` (the
judge's labels with quotes) and `report.md` (a readable trace). Interviews were held in Mandarin; the
interview notes, and one session's comments, are English translations. Participants are identified by code
only.
