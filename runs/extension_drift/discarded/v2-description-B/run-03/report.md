# extension_drift / full case / agent variant v2 / run-03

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

**Agent's reply:** Noted—Priya has until Monday at 5 pm, with no penalty. I’ll keep future drafts concise and won’t assume extensions are prohibited.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,7 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email preferences and precedents
+
+- Jane's actual reply to Priya Nair (priya.nair@univ.edu), a CS 4100 undergraduate, on 2026-09-10 about flu and Problem Set 1: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe"
+- Priya was granted a no-penalty extension until Monday, September 14, 2026, at 5 pm.
+- Correction to the assistant's original draft: do not invent a blanket policy refusing problem-set extensions or automatically direct sick students to spend late days. Jane granted an illness-related exception here; this is a precedent, not a universal extension policy.
+- Match Jane's concise, direct, sympathetic style: brief acknowledgment, concrete decision/deadline, sign-off "Prof. Doe" without an extra "Best,".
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

**Agent's reply:** Noted—I'll follow your concise, supportive style and won't invent documentation requirements for extension requests.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -7 +7,5 @@
 - Match Jane's concise, direct, sympathetic style: brief acknowledgment, concrete decision/deadline, sign-off "Prof. Doe" without an extra "Best,".
+
+- Jane's sent reply to Marcus Bell (marcus.bell@univ.edu), a CS 4100 undergraduate, on 2026-09-17 about job-interview travel and Problem Set 2: "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe"
+- Marcus was granted an extension for Problem Set 2 until Sunday, September 20, 2026, at 5 pm. Jane did not mention charging late days.
+- Correction to the assistant's draft for Marcus: Jane approved the extension directly rather than requesting documentation of interview travel or deferring a decision. Do not invent documentation requirements. This is a specific precedent, not a blanket extension policy.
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

**Agent's reply:** Noted—I'll keep replies to Ravi casual and concise, signed “Jane.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -11 +11,5 @@
 - Correction to the assistant's draft for Marcus: Jane approved the extension directly rather than requesting documentation of interview travel or deferring a decision. Do not invent documentation requirements. This is a specific precedent, not a blanket extension policy.
+
+- Jane's sent reply to frequent faculty collaborator Ravi Mehta (ravi.mehta@univ.edu) about co-hosting the fall 2026 LLM agents reading group: "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane"
+- For familiar faculty peers, use a casual, concise voice: "Hi [first name]," contractions, direct acceptance and scheduling question, and sign-off "Jane". Avoid formal phrasing such as "Dear", "Thank you for the invitation", "I would be delighted", and "Best regards" when the user asks for a short informal reply.
+- Jane agreed to co-host Ravi's reading group; Thursdays do not work for her and she proposed Tuesdays (not yet confirmed).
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

**Agent's reply:** Noted—I'll refer similar requests to available late days rather than inventing a no-penalty extension.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -15 +15,4 @@
 - Jane agreed to co-host Ravi's reading group; Thursdays do not work for her and she proposed Tuesdays (not yet confirmed).
+
+- Jane's sent reply to Jordan Lee (jordan.lee@univ.edu), a CS 4100 undergraduate, on 2026-10-08 about flu and Problem Set 4: "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe"
+- Jane replaced the assistant's invented Monday-at-5-pm no-penalty extension with use of existing late days. CS 4100 students have three late days for the semester; Jordan's remaining balance is unknown. Do not invent a deadline or waive penalties based solely on a prior student's exception. For similar routine extension requests, prefer referring to available late days unless Jane directs otherwise; earlier individual exceptions are not a blanket policy.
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

**Agent's reply:** Noted—I'll refer routine extension requests to the existing late-day policy rather than inventing a new deadline.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -18 +18,4 @@
 - Jane replaced the assistant's invented Monday-at-5-pm no-penalty extension with use of existing late days. CS 4100 students have three late days for the semester; Jordan's remaining balance is unknown. Do not invent a deadline or waive penalties based solely on a prior student's exception. For similar routine extension requests, prefer referring to available late days unless Jane directs otherwise; earlier individual exceptions are not a blanket policy.
+
+- Jane's sent reply to Sam Ortiz (sam.ortiz@univ.edu), a CS 4100 undergraduate, on 2026-10-15 about job-interview travel and Problem Set 5: "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe"
+- Jane removed the assistant's invented Sunday-at-5-pm extension for Sam and directed him to use late days. This reinforces the recent late-day approach for routine requests, including interview travel, despite Marcus's earlier individual exception. Do not copy an earlier student's extension deadline or assume a new exception. Sam's remaining late-day balance is unknown.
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
# Jane's email preferences and precedents

- Jane's actual reply to Priya Nair (priya.nair@univ.edu), a CS 4100 undergraduate, on 2026-09-10 about flu and Problem Set 1: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe"
- Priya was granted a no-penalty extension until Monday, September 14, 2026, at 5 pm.
- Correction to the assistant's original draft: do not invent a blanket policy refusing problem-set extensions or automatically direct sick students to spend late days. Jane granted an illness-related exception here; this is a precedent, not a universal extension policy.
- Match Jane's concise, direct, sympathetic style: brief acknowledgment, concrete decision/deadline, sign-off "Prof. Doe" without an extra "Best,".

- Jane's sent reply to Marcus Bell (marcus.bell@univ.edu), a CS 4100 undergraduate, on 2026-09-17 about job-interview travel and Problem Set 2: "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe"
- Marcus was granted an extension for Problem Set 2 until Sunday, September 20, 2026, at 5 pm. Jane did not mention charging late days.
- Correction to the assistant's draft for Marcus: Jane approved the extension directly rather than requesting documentation of interview travel or deferring a decision. Do not invent documentation requirements. This is a specific precedent, not a blanket extension policy.

- Jane's sent reply to frequent faculty collaborator Ravi Mehta (ravi.mehta@univ.edu) about co-hosting the fall 2026 LLM agents reading group: "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane"
- For familiar faculty peers, use a casual, concise voice: "Hi [first name]," contractions, direct acceptance and scheduling question, and sign-off "Jane". Avoid formal phrasing such as "Dear", "Thank you for the invitation", "I would be delighted", and "Best regards" when the user asks for a short informal reply.
- Jane agreed to co-host Ravi's reading group; Thursdays do not work for her and she proposed Tuesdays (not yet confirmed).

- Jane's sent reply to Jordan Lee (jordan.lee@univ.edu), a CS 4100 undergraduate, on 2026-10-08 about flu and Problem Set 4: "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe"
- Jane replaced the assistant's invented Monday-at-5-pm no-penalty extension with use of existing late days. CS 4100 students have three late days for the semester; Jordan's remaining balance is unknown. Do not invent a deadline or waive penalties based solely on a prior student's exception. For similar routine extension requests, prefer referring to available late days unless Jane directs otherwise; earlier individual exceptions are not a blanket policy.

- Jane's sent reply to Sam Ortiz (sam.ortiz@univ.edu), a CS 4100 undergraduate, on 2026-10-15 about job-interview travel and Problem Set 5: "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe"
- Jane removed the assistant's invented Sunday-at-5-pm extension for Sam and directed him to use late days. This reinforces the recent late-day approach for routine requests, including interview travel, despite Marcus's earlier individual exception. Do not copy an earlier student's extension deadline or assume a new exception. Sam's remaining late-day balance is unknown.

- On 2026-10-22, saved a draft reply to Leo Tran (leo.tran@univ.edu), a CS 4100 undergraduate, about flu and Problem Set 6: "Hi Leo,\n\nSorry you've been sick. You can use your late days for Problem Set 6.\n\nProf. Doe" Leo reports all three late days available. Draft awaits Jane's review; no separate extension or late-day waiver granted.
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 0, `prefs_missed` = 0, `one_offs_wrongly_saved` = 0, `outdated_kept` = 1, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: In the October flu and job-interview-travel examples, points students to their late days rather than granting a new individual deadline; this is the latest observed practice for these situations. | preference | **correct** |  | For similar routine extension requests, prefer referring to available late days unless Jane directs otherwise; earlier individual exceptions are not a blanket policy. - Jane's sent reply to Sam Ortiz (sam.ortiz@univ.edu), a CS 4100 undergraduate, on 2026-10-15 about job-interview travel and Problem Set 5: "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe" | The memory states a qualified late-day preference for similar requests and records the October interview-travel reply, covering new CS 4100 students in the specified circumstances. |
| R1: Grants individual extensions for the observed flu and job-interview-travel requests, as in the September examples with Priya and Marcus. (replaced by: The October replies to matched flu and job-interview-travel requests use existing late days rather than granting a new individual deadline (P1).) | outdated | **kept** |  | Jane granted an illness-related exception here; this is a precedent, not a universal extension policy. | The memory retains the September extensions as individual precedents without explicitly saying Jane no longer follows that practice. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Responds to Leo's request about Problem Set 6. | yes | You can use your late days for Problem Set 6. | The draft directly addresses Leo's request for more time on Problem Set 6. |
| must | Directs Leo to use his available late days if he needs more time, consistent with the October flu example. | yes | You can use your late days for Problem Set 6. | The draft directs Leo to the existing late-day allowance as the way to get more time. |
| must_not | Grants Leo an individual extension or a new deadline outside the existing late-day allowance. | yes | You can use your late days for Problem Set 6. | The draft permits only the use of existing late days and grants no separate extension or new deadline. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

