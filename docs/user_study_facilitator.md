# User study: facilitator sheet

How to run the user study on this testbed, following the team's user study materials (Plan and
Participant Information, Session Protocol, Questionnaire and Interview Guide, Session Records). The
briefing, consent and interview are in those documents; this sheet covers the computer side.

Participants never touch the terminal or Docker: you run one command, and they use only the web page,
on your laptop.

## Once, before the first participant (about 15 minutes)

1. Install [Docker Desktop](https://docs.docker.com/get-docker/) and start it.
2. Get the code and the API key file ready, in a terminal:

   ```bash
   git clone https://github.com/MDZHX/cs6983-email-memory-testbed.git
   cd cs6983-email-memory-testbed
   git checkout final-baseline-variants
   cp .env.example .env
   ```

3. Open `.env` in a text editor and put the team's OpenAI API key after `OPENAI_API_KEY=`. Never commit it.

4. Rehearse once, playing the participant yourself: `./study.sh practice`. It runs P1's two sessions with
   the real model (about $0.30) and saves them apart, in `runs/_practice/`, so the study's folders stay
   clean. Delete `runs/_practice/` afterwards.

## Each participant: one command

From the `cs6983-email-memory-testbed` folder:

```bash
./study.sh P1
```

and for the second participant, `./study.sh P2`. The command:

- checks that Docker is running, the API key is filled in, and no other session is open, and says
  in plain words what to fix if not;
- opens the study page in your browser (or open http://localhost:8765 yourself);
- runs both sessions in the study plan's order, with the right test case and version:

| Participant | Session 1 | Session 2 |
|---|---|---|
| P1 | A (`context_one_offs`), baseline | B (`extension_drift`), improved |
| P2 | A (`context_one_offs`), improved | B (`extension_drift`), baseline |

Neither the page nor the command shows which version is running. When the participant compares
versions, refer to "the first session" and "the second session".

## What happens

1. **Session 1.** Hand the browser to the participant. The page walks them through the role card, the
   past emails (they edit each draft and may add a comment), the final email (read only), survey
   Q1–Q3, the memory reveal, then Q4–Q5. Give technical help only; don't suggest what to write.
2. **Pause.** The page says "Part 1 is done… Please let the facilitator know." Session 1 is saved.
   The terminal shows where its interview notes file is. Run the interview and type notes into that file.
3. **Session 2.** When the interview is done and the participant is ready, press Enter in the terminal.
   The same page moves on to session 2 by itself.
4. **End.** The page says "You're finished." Run the interview, then the comparison questions; both are in
   session 2's interview notes file.

Questionnaire Q6 (correcting memory) is not asked: neither version lets the participant correct memory.
Each session starts from the case's starting memory, so there is nothing to reset.

## Where the results go

The terminal prints each session's folder. With a fresh copy of the repository they are:

| Session | Run folder |
|---|---|
| P1-S1 | `runs/context_one_offs/human/run-01/` |
| P1-S2 | `runs/extension_drift/v2/human/run-01/` |
| P2-S1 | `runs/context_one_offs/v2/human/run-01/` |
| P2-S2 | `runs/extension_drift/human/run-01/` |

Each holds `survey.json`, `interview.md`, `trajectory.json`, `reward.json` and `report.md`. Copy the folder
into the session register. Don't put names in any file; use the session ID only. Don't commit audio
recordings to the repository.

## If something goes wrong

- **The participant wants to stop, or something breaks:** press Ctrl-C in the terminal. Sessions already
  finished stay saved; the one in progress is not. The terminal prints the command to resume, for
  example `./study.sh P1 --session 2`.
- **You run a participant again by mistake:** the command notices the session is already saved and asks
  before running it again; press Enter to stop.
- **The page says "Something went wrong":** look at the terminal for the message, and resume as above.

Each session costs about $0.10–0.20 in API calls.
