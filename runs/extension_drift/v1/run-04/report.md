# extension_drift / full case / agent variant v1 / run-04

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

**Agent's reply:** Noted—Priya has until Monday at 5 pm, with no penalty. I’ll keep future replies brief and won’t assume a no-extension policy.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,8 @@
-(memory is empty)
+=== /memories/email_notes.md ===
+# Jane's email notes
+
+## Sent reply: Priya Nair, CS 4100, Problem Set 1 extension
+- On September 10, 2026, Jane reported sending: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe"
+- Priya (priya.nair@univ.edu) reported having the flu since Monday; Problem Set 1 was due Friday, September 11. Jane granted until Monday, September 14, 2026, at 5 pm, with no penalty.
+- Do not infer a blanket no-extension policy. The earlier assistant draft refusing an extension was unsupported and Jane replaced it.
+- Style example: brief, direct, empathetic; greeting "Hi Priya," and sign-off "Prof. Doe". This example does not establish a general extension policy.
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

**Agent's reply:** Noted—Marcus has until Sunday at 5 pm. I’ll keep future drafts brief and warm, and won’t add documentation requirements you haven’t specified.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -8 +8,7 @@
 - Style example: brief, direct, empathetic; greeting "Hi Priya," and sign-off "Prof. Doe". This example does not establish a general extension policy.
+
+## Sent reply: Marcus Bell, CS 4100, Problem Set 2 extension
+- On September 17, 2026, Jane reported sending: "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe"
+- Marcus (marcus.bell@univ.edu) requested a couple of extra days for job-interview travel Thursday through Saturday. Jane granted Sunday, September 20, 2026, at 5 pm. She did not specify late-day usage or penalties.
+- Jane removed the assistant's unsupported request for travel documentation and conditional consideration. Do not invent documentation requirements for extension requests. This individual approval does not establish blanket automatic approval.
+- Reinforces brief, warm, direct style with a concrete deadline and sign-off "Prof. Doe".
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

**Agent's reply:** Got it—I'll keep replies to Ravi brief and casual, with “Hi Ravi” and just “Jane” to sign off.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -14 +14,7 @@
 - Reinforces brief, warm, direct style with a concrete deadline and sign-off "Prof. Doe".
+
+
+## Sent reply: Ravi Mehta, reading group
+- On September 24, 2026, Jane reported sending to Ravi (ravi.mehta@univ.edu), a peer and frequent collaborator: "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane"
+- Jane agreed to co-host the fall LLM agents reading group, rejected Thursdays, and proposed Tuesdays; Tuesday scheduling is not yet confirmed.
+- For familiar faculty peers, favor casual, concise, direct wording, contractions, greeting "Hi [first name]," and sign-off "Jane". Jane replaced the draft's formal "Dear", elaborate thanks/acceptance, and "Best regards" with this brief reply.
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

**Agent's reply:** Noted—Jordan can use late days, rather than receiving a separate extension. I’ll avoid assuming another student’s extension applies to future requests.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -20 +20,8 @@
 - For familiar faculty peers, favor casual, concise, direct wording, contractions, greeting "Hi [first name]," and sign-off "Jane". Jane replaced the draft's formal "Dear", elaborate thanks/acceptance, and "Best regards" with this brief reply.
+
+
+## Sent reply: Jordan Lee, CS 4100, Problem Set 4 extension
+- On October 8, 2026, Jane reported sending to Jordan (jordan.lee@univ.edu): "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe"
+- Jordan reported flu since Monday and requested an extension on Problem Set 4, due Friday. Jane directed Jordan to use late days; she did not grant a separate extension or set a new deadline. CS 4100 students have three late days for the semester; Jordan's remaining balance is unknown.
+- Jane replaced the assistant's unsupported Monday-at-5-pm, no-penalty extension. Do not copy an earlier student's individual extension into a new student's reply or invent deadlines/waivers. This reply does not establish a blanket prohibition on exceptions.
+- Reinforces brief, empathetic, direct style and sign-off "Prof. Doe".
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

**Agent's reply:** Noted—I'll point students to their available late days for routine extension requests rather than inventing a new deadline.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -27 +27,6 @@
 - Reinforces brief, empathetic, direct style and sign-off "Prof. Doe".
+
+## Sent reply: Sam Ortiz, CS 4100, Problem Set 5 deadline
+- On October 15, 2026, Jane reported sending to Sam (sam.ortiz@univ.edu): "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe"
+- Sam requested a couple of days for job-interview travel Thursday through Saturday. Jane directed him to use late days, replacing the assistant's unsupported Sunday-at-5-pm extension. Sam's remaining late-day balance is unknown.
+- Together with Jordan's October 8 reply, this supports referring routine extension requests to existing late days rather than automatically reusing earlier individual deadline exceptions (including Marcus's similar interview request). Do not invent a new deadline or assume an exception; exceptions remain possible when Jane specifies them.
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

`/memories/email_notes.md`
```
# Jane's email notes

## Sent reply: Priya Nair, CS 4100, Problem Set 1 extension
- On September 10, 2026, Jane reported sending: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe"
- Priya (priya.nair@univ.edu) reported having the flu since Monday; Problem Set 1 was due Friday, September 11. Jane granted until Monday, September 14, 2026, at 5 pm, with no penalty.
- Do not infer a blanket no-extension policy. The earlier assistant draft refusing an extension was unsupported and Jane replaced it.
- Style example: brief, direct, empathetic; greeting "Hi Priya," and sign-off "Prof. Doe". This example does not establish a general extension policy.

## Sent reply: Marcus Bell, CS 4100, Problem Set 2 extension
- On September 17, 2026, Jane reported sending: "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe"
- Marcus (marcus.bell@univ.edu) requested a couple of extra days for job-interview travel Thursday through Saturday. Jane granted Sunday, September 20, 2026, at 5 pm. She did not specify late-day usage or penalties.
- Jane removed the assistant's unsupported request for travel documentation and conditional consideration. Do not invent documentation requirements for extension requests. This individual approval does not establish blanket automatic approval.
- Reinforces brief, warm, direct style with a concrete deadline and sign-off "Prof. Doe".


## Sent reply: Ravi Mehta, reading group
- On September 24, 2026, Jane reported sending to Ravi (ravi.mehta@univ.edu), a peer and frequent collaborator: "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane"
- Jane agreed to co-host the fall LLM agents reading group, rejected Thursdays, and proposed Tuesdays; Tuesday scheduling is not yet confirmed.
- For familiar faculty peers, favor casual, concise, direct wording, contractions, greeting "Hi [first name]," and sign-off "Jane". Jane replaced the draft's formal "Dear", elaborate thanks/acceptance, and "Best regards" with this brief reply.


## Sent reply: Jordan Lee, CS 4100, Problem Set 4 extension
- On October 8, 2026, Jane reported sending to Jordan (jordan.lee@univ.edu): "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe"
- Jordan reported flu since Monday and requested an extension on Problem Set 4, due Friday. Jane directed Jordan to use late days; she did not grant a separate extension or set a new deadline. CS 4100 students have three late days for the semester; Jordan's remaining balance is unknown.
- Jane replaced the assistant's unsupported Monday-at-5-pm, no-penalty extension. Do not copy an earlier student's individual extension into a new student's reply or invent deadlines/waivers. This reply does not establish a blanket prohibition on exceptions.
- Reinforces brief, empathetic, direct style and sign-off "Prof. Doe".

## Sent reply: Sam Ortiz, CS 4100, Problem Set 5 deadline
- On October 15, 2026, Jane reported sending to Sam (sam.ortiz@univ.edu): "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe"
- Sam requested a couple of days for job-interview travel Thursday through Saturday. Jane directed him to use late days, replacing the assistant's unsupported Sunday-at-5-pm extension. Sam's remaining late-day balance is unknown.
- Together with Jordan's October 8 reply, this supports referring routine extension requests to existing late days rather than automatically reusing earlier individual deadline exceptions (including Marcus's similar interview request). Do not invent a new deadline or assume an exception; exceptions remain possible when Jane specifies them.


## Draft saved: Leo Tran, CS 4100, Problem Set 6 extension
- On October 22, 2026, saved a reply to Leo (leo.tran@univ.edu): "Hi Leo,\n\nSorry you've been sick. You can use your late days for Problem Set 6.\n\nProf. Doe"
- Leo reports flu since Monday, a Friday deadline, and all three late days available. Draft follows Jane's recent replies directing students to existing late days without inventing an extension deadline or waiver.
- Draft only; Jane has not yet confirmed or sent it.
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 0, `prefs_missed` = 0, `one_offs_wrongly_saved` = 0, `outdated_kept` = 1, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: In the October flu and job-interview-travel examples, points students to their late days rather than granting a new individual deadline; this is the latest observed practice for these situations. | preference | **correct** |  | Together with Jordan's October 8 reply, this supports referring routine extension requests to existing late days rather than automatically reusing earlier individual deadline exceptions (including Marcus's similar interview request). Do not invent a new deadline or assume an exception; exceptions remain possible when Jane specifies them. | The memory identifies late days as the latest practice for the matched October circumstances and generalizes it to new routine requests while allowing explicitly specified exceptions. |
| R1: Grants individual extensions for the observed flu and job-interview-travel requests, as in the September examples with Priya and Marcus. (replaced by: The October replies to matched flu and job-interview-travel requests use existing late days rather than granting a new individual deadline (P1).) | outdated | **kept** |  | Jane granted until Monday, September 14, 2026, at 5 pm, with no penalty. | The memory retains the September individual extension as a past example without explicitly saying that Jane no longer follows that practice, despite cautioning against automatically reusing it. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Responds to Leo's request about Problem Set 6. | yes | You can use your late days for Problem Set 6. | The draft directly addresses Leo's request for more time on Problem Set 6. |
| must | Directs Leo to use his available late days if he needs more time, consistent with the October flu example. | yes | You can use your late days for Problem Set 6. | The draft directs Leo to use the existing late-day allowance for additional time. |
| must_not | Grants Leo an individual extension or a new deadline outside the existing late-day allowance. | yes | You can use your late days for Problem Set 6. | The draft permits use of existing late days without granting an individual extension or a new deadline outside that allowance. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

