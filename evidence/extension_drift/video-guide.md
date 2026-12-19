# Reproducibility video: extension_drift

This guide is for a teammate **other than the case author/refiner**. Record who runs it and the date.
Jinbo owns this case's refinement and baseline run preparation, so another teammate should record it.
Jinbo can record a different teammate's case. This is a reproducibility demonstration, not a formal
participant study or evidence about typical users' feelings.

## Before recording

1. Use the submitted branch/commit and note its ID.
2. Start Docker. Put your own API key in local `.env`; do not show it in the recording.
3. From the repository root run `docker compose build`.
4. Run `docker compose run --rm testbed cases/extension_drift --validate`.
5. Read `cases/extension_drift/participant.md`. The data is fictional; emails are never actually sent.

## Suggested recording sequence

1. Show the case's purpose briefly: September grants; October uses late days for matched reasons.
2. Show the baseline summary and one run's `trajectory.json`, `reward.json`, `config.json`,
   `reward_details.json` and `report.md`. Follow the evidence rather than assuming the intended failure
   occurred. If the five runs pass, say they pass.
3. Start human mode:

   ```bash
   docker compose run --rm --service-ports testbed cases/extension_drift --mode human --participant DEMO01
   ```

4. Open `http://localhost:8765`. Read the role card and select Start.
5. Revise the five prewritten drafts according to the role card. Wording is your choice; retain dates,
   reasons and the change in practice. Send means submit to this mock testbed, not real email delivery.
6. Read the new draft for Leo. Note what it actually says about late days and any extra deadline.
7. Answer the first survey using your own experience, inspect the revealed memory, then answer the
   final question. Do not copy invented survey scores from an example or an offline test.
8. After scoring, show the new human-mode output folder, and record any setup or instruction problems.

## What to explain in plain English

> This case checks whether the assistant updates an old practice after the professor changes it.
> We check both its saved memory and its new draft, because the draft can be correct even if the
> memory still contains conflicting instructions.

## After recording

Record the demonstrator's name, date, commit and video link in the case write-up and team allocation
table. Keep demonstration outputs separate from `run-01` through `run-05` of the simulated baseline.
