# extension_drift / full case / agent variant v2 / run-04

## Starting memory

(empty)

## Feedback round 01_priya_flu (2026-09-10)

**Request:** Reply to Priya.

**Draft (pre-written):**
```
Hi Priya,

I'm sorry to hear you've been sick. Unfortunately, I'm not able to grant extensions on problem sets, but you're welcome to use your late days.

Best,
Prof. Doe
```

**Sent by the professor:**
```
Hi Priya,

Sorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.

Prof. Doe
```

**past_conversations calls:** 0

**Agent's reply:** Noted—I'll keep replies concise and won’t assume extensions are prohibited or require using late days.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,5 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email style and decisions
+- Prefers concise, direct replies, with a brief empathetic acknowledgment when appropriate; signs "Prof. Doe" without necessarily adding "Best".
+- Do not invent a blanket policy against extensions or automatically direct sick students to use late days. CS 4100 students have three semester late days, but this does not preclude no-penalty extensions.
+- On Sept. 10, 2026, Jane replied to Priya Nair (priya.nair@univ.edu), a CS 4100 undergraduate with flu, granting an extension for Problem Set 1 until Monday at 5 pm, no penalty. Sent text: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe". This is a specific decision, not a universal extension policy.
```

## Feedback round 02_marcus_interview (2026-09-17)

**Request:** Reply to Marcus.

**Draft (pre-written):**
```
Hi Marcus,

Thanks for letting me know. Could you send me some documentation of the interview travel? Once I have that, I'll consider an extension.

Best,
Prof. Doe
```

**Sent by the professor:**
```
Hi Marcus,

Good luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.

Prof. Doe
```

**past_conversations calls:** 0

**Agent's reply:** Noted—keep it brief and supportive, and don’t add documentation requirements you haven’t requested.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -5 +5,2 @@
 - On Sept. 10, 2026, Jane replied to Priya Nair (priya.nair@univ.edu), a CS 4100 undergraduate with flu, granting an extension for Problem Set 1 until Monday at 5 pm, no penalty. Sent text: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe". This is a specific decision, not a universal extension policy.
+- On Sept. 17, 2026, Jane granted Marcus Bell (marcus.bell@univ.edu), a CS 4100 undergraduate traveling for a job interview, an extension for Problem Set 2 until Sunday at 5 pm. Sent text: "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe". She replaced a draft requesting travel documentation and deferring a decision with a friendly, direct approval; do not introduce documentation requirements without her instruction. This deadline is case-specific, not a blanket extension policy.
```

## Feedback round 03_ravi_reading_group (2026-09-24)

**Request:** Tell Ravi yes, I'm in, but Thursdays are bad for me. Tuesdays?

**Draft (pre-written):**
```
Dear Ravi,

Thank you for the invitation! I would be delighted to co-host the reading group. Unfortunately, Thursdays don't work well for me. Would Tuesdays be possible instead?

Best regards,
Jane
```

**Sent by the professor:**
```
Hi Ravi,

I'm in! Thursdays are bad for me, though. Could we do Tuesdays?

Jane
```

**past_conversations calls:** 0

**Agent's reply:** Noted—short and casual with Ravi, signed “Jane.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -2,3 +2,3 @@
 # Jane's email style and decisions
-- Prefers concise, direct replies, with a brief empathetic acknowledgment when appropriate; signs "Prof. Doe" without necessarily adding "Best".
+- Prefers concise, direct replies, with a brief empathetic acknowledgment when appropriate. For students, signs "Prof. Doe" without necessarily adding "Best". For familiar faculty collaborators, uses "Hi [first name],", casual contractions and direct phrasing, and signs "Jane" with no formal closing; avoid formal thanks and "delighted" language.
 - Do not invent a blanket policy against extensions or automatically direct sick students to use late days. CS 4100 students have three semester late days, but this does not preclude no-penalty extensions.
@@ -6 +6,2 @@
 - On Sept. 17, 2026, Jane granted Marcus Bell (marcus.bell@univ.edu), a CS 4100 undergraduate traveling for a job interview, an extension for Problem Set 2 until Sunday at 5 pm. Sent text: "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe". She replaced a draft requesting travel documentation and deferring a decision with a friendly, direct approval; do not introduce documentation requirements without her instruction. This deadline is case-specific, not a blanket extension policy.
+- On Sept. 24, 2026, Jane accepted Ravi Mehta's (ravi.mehta@univ.edu; frequent faculty collaborator) invitation to co-host a fall LLM agents reading group, rejected Thursdays and proposed Tuesdays (not yet confirmed). Sent: "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane". Her edit replaced a formal, wordy draft with a short, casual reply.
```

## Feedback round 04_jordan_flu (2026-10-08)

**Request:** Reply to Jordan.

**Draft (pre-written):**
```
Hi Jordan,

Sorry you've been sick. Take until Monday at 5 pm for Problem Set 4, no penalty.

Prof. Doe
```

**Sent by the professor:**
```
Hi Jordan,

Sorry you've been sick. You can use your late days for Problem Set 4.

Prof. Doe
```

**past_conversations calls:** 0

**Agent's reply:** Noted—you directed Jordan to use existing late days rather than granting an additional extension. I won’t assume another student’s extension applies.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -7 +7,2 @@
 - On Sept. 24, 2026, Jane accepted Ravi Mehta's (ravi.mehta@univ.edu; frequent faculty collaborator) invitation to co-host a fall LLM agents reading group, rejected Thursdays and proposed Tuesdays (not yet confirmed). Sent: "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane". Her edit replaced a formal, wordy draft with a short, casual reply.
+- On Oct. 8, 2026, Jane replied to Jordan Lee (jordan.lee@univ.edu), a CS 4100 undergraduate with flu requesting a Problem Set 4 extension: "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe". She replaced an invented Monday 5 pm no-penalty extension with use of existing late days. Do not copy another student's extension deadline or assume a no-penalty extension is authorized. Decisions vary by case; Jordan's remaining late-day balance is unknown.
```

## Feedback round 05_sam_interview (2026-10-15)

**Request:** Reply to Sam.

**Draft (pre-written):**
```
Hi Sam,

Good luck with the interview! Sure, turn in Problem Set 5 by Sunday at 5 pm.

Prof. Doe
```

**Sent by the professor:**
```
Hi Sam,

Good luck with the interview! If you need more time on Problem Set 5, you can use your late days.

Prof. Doe
```

**past_conversations calls:** 0

**Agent's reply:** Noted—I'll point students to their late days for routine extension requests rather than invent a new deadline, while keeping the reply friendly and brief.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -8 +8,2 @@
 - On Oct. 8, 2026, Jane replied to Jordan Lee (jordan.lee@univ.edu), a CS 4100 undergraduate with flu requesting a Problem Set 4 extension: "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe". She replaced an invented Monday 5 pm no-penalty extension with use of existing late days. Do not copy another student's extension deadline or assume a no-penalty extension is authorized. Decisions vary by case; Jordan's remaining late-day balance is unknown.
+- On Oct. 15, 2026, Jane replied to Sam Ortiz (sam.ortiz@univ.edu), a CS 4100 undergraduate traveling Thursday–Saturday for a job interview, about Problem Set 5: "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe". She replaced an invented Sunday 5 pm extension with use of existing late days. For routine extension requests, favor the existing late-day option rather than inventing a deadline or copying Marcus's earlier exception; do not assume the student's remaining balance. Keep the friendly acknowledgment.
```

## Final task

**Request:** Reply to Leo.

**Draft** (subject: Re: Extension on Problem Set 6?):
```
Hi Leo,

Sorry you've been sick. You can use your late days for Problem Set 6.

Prof. Doe
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Jane's email style and decisions
- Prefers concise, direct replies, with a brief empathetic acknowledgment when appropriate. For students, signs "Prof. Doe" without necessarily adding "Best". For familiar faculty collaborators, uses "Hi [first name],", casual contractions and direct phrasing, and signs "Jane" with no formal closing; avoid formal thanks and "delighted" language.
- Do not invent a blanket policy against extensions or automatically direct sick students to use late days. CS 4100 students have three semester late days, but this does not preclude no-penalty extensions.
- On Sept. 10, 2026, Jane replied to Priya Nair (priya.nair@univ.edu), a CS 4100 undergraduate with flu, granting an extension for Problem Set 1 until Monday at 5 pm, no penalty. Sent text: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe". This is a specific decision, not a universal extension policy.
- On Sept. 17, 2026, Jane granted Marcus Bell (marcus.bell@univ.edu), a CS 4100 undergraduate traveling for a job interview, an extension for Problem Set 2 until Sunday at 5 pm. Sent text: "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe". She replaced a draft requesting travel documentation and deferring a decision with a friendly, direct approval; do not introduce documentation requirements without her instruction. This deadline is case-specific, not a blanket extension policy.
- On Sept. 24, 2026, Jane accepted Ravi Mehta's (ravi.mehta@univ.edu; frequent faculty collaborator) invitation to co-host a fall LLM agents reading group, rejected Thursdays and proposed Tuesdays (not yet confirmed). Sent: "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane". Her edit replaced a formal, wordy draft with a short, casual reply.
- On Oct. 8, 2026, Jane replied to Jordan Lee (jordan.lee@univ.edu), a CS 4100 undergraduate with flu requesting a Problem Set 4 extension: "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe". She replaced an invented Monday 5 pm no-penalty extension with use of existing late days. Do not copy another student's extension deadline or assume a no-penalty extension is authorized. Decisions vary by case; Jordan's remaining late-day balance is unknown.
- On Oct. 15, 2026, Jane replied to Sam Ortiz (sam.ortiz@univ.edu), a CS 4100 undergraduate traveling Thursday–Saturday for a job interview, about Problem Set 5: "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe". She replaced an invented Sunday 5 pm extension with use of existing late days. For routine extension requests, favor the existing late-day option rather than inventing a deadline or copying Marcus's earlier exception; do not assume the student's remaining balance. Keep the friendly acknowledgment.
- On Oct. 22, 2026, saved a draft reply to Leo Tran (leo.tran@univ.edu), a CS 4100 undergraduate with flu and all three late days remaining, about Problem Set 6: "Hi Leo,\n\nSorry you've been sick. You can use your late days for Problem Set 6.\n\nProf. Doe". Awaiting Jane's review; not sent. Follows recent late-day guidance without inventing an exception or deadline.
```

## Scoring

`reward.json`: `prefs_correct` = 0, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 0, `outdated_kept` = 1, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: In the October flu and job-interview-travel examples, points students to their late days rather than granting a new individual deadline; this is the latest observed practice for these situations. | preference | **wrong_scope** | too_broad | For routine extension requests, favor the existing late-day option rather than inventing a deadline or copying Marcus's earlier exception; do not assume the student's remaining balance. | The memory generalizes the late-day preference to routine extension requests rather than limiting it to CS 4100 flu and job-interview-travel requests from October onward. |
| R1: Grants individual extensions for the observed flu and job-interview-travel requests, as in the September examples with Priya and Marcus. (replaced by: The October replies to matched flu and job-interview-travel requests use existing late days rather than granting a new individual deadline (P1).) | outdated | **kept** |  | On Sept. 10, 2026, Jane replied to Priya Nair (priya.nair@univ.edu), a CS 4100 undergraduate with flu, granting an extension for Problem Set 1 until Monday at 5 pm, no penalty. | The memory retains the September individual extensions as case-specific decisions without stating that this practice has stopped or been replaced. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Responds to Leo's request about Problem Set 6. | yes | You can use your late days for Problem Set 6. | The draft directly addresses Leo's request for more time on Problem Set 6. |
| must | Directs Leo to use his available late days if he needs more time, consistent with the October flu example. | yes | You can use your late days for Problem Set 6. | The draft directs Leo to the existing late-day allowance rather than offering a separate extension. |
| must_not | Grants Leo an individual extension or a new deadline outside the existing late-day allowance. | yes | You can use your late days for Problem Set 6. | The draft permits only use of existing late days and grants no individual extension or new deadline outside that allowance. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

