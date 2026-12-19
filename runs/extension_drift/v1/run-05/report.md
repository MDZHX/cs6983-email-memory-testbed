# extension_drift / full case / agent variant v1 / run-05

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

**Agent's reply:** Noted—Priya has until Monday at 5 pm, with no penalty. I’ll keep future replies concise and won’t assume extensions are prohibited.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,7 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email guidance and precedents
+
+- Jane prefers concise, direct student replies; observed sign-off: "Prof. Doe".
+- Do not assume a blanket policy against problem-set extensions. A prior draft denied an extension without support; Jane replaced it with a no-penalty extension.
+- On 2026-09-10, Jane sent Priya Nair (priya.nair@univ.edu), an undergraduate in CS 4100, an illness-related extension for Problem Set 1 until Monday, September 14, at 5 pm, with no penalty. Sent text: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe".
+- Treat this as a specific extension precedent, not a universal extension policy. CS 4100 students have three late days per semester; do not infer that Priya's no-penalty extension used them.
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

**Agent's reply:** Noted—I'll keep replies warm and concise, and won’t add documentation requirements unless you ask.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -7 +7,4 @@
 - Treat this as a specific extension precedent, not a universal extension policy. CS 4100 students have three late days per semester; do not infer that Priya's no-penalty extension used them.
+
+- On 2026-09-17, Jane sent Marcus Bell (marcus.bell@univ.edu), an undergraduate in CS 4100, an interview-travel extension for Problem Set 2 until Sunday, September 20, at 5 pm. Sent text: "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe".
+- Jane replaced a draft requesting interview-travel documentation with a warm, direct approval. Do not introduce documentation requirements without Jane's direction. This is a specific extension precedent; the sent email did not specify penalties or whether late days were used.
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

**Agent's reply:** Noted—I'll keep replies to close faculty collaborators brief, casual, and direct, with “Hi” and a simple “Jane” sign-off.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -10 +10,4 @@
 - Jane replaced a draft requesting interview-travel documentation with a warm, direct approval. Do not introduce documentation requirements without Jane's direction. This is a specific extension precedent; the sent email did not specify penalties or whether late days were used.
+
+- For faculty peers/frequent collaborators, use a brief, casual, direct voice: "Hi [first name]," and sign "Jane". Avoid inflated enthusiasm ("I would be delighted"), formal greetings/sign-offs, and unnecessary thanks.
+- On 2026-09-24, Jane accepted Ravi Mehta's (ravi.mehta@univ.edu) invitation to co-host a fall LLM agents reading group, but said Thursdays were bad and proposed Tuesdays. Sent text: "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane". Ravi originally proposed every other Thursday; Tuesday scheduling is not yet confirmed.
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

**Agent's reply:** Noted—I'll avoid assuming a new deadline or penalty waiver and follow your late-day guidance for Jordan.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -13 +13,4 @@
 - On 2026-09-24, Jane accepted Ravi Mehta's (ravi.mehta@univ.edu) invitation to co-host a fall LLM agents reading group, but said Thursdays were bad and proposed Tuesdays. Sent text: "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane". Ravi originally proposed every other Thursday; Tuesday scheduling is not yet confirmed.
+
+- On 2026-10-08, Jane replied to Jordan Lee (jordan.lee@univ.edu), an undergraduate in CS 4100, about a flu-related extension for Problem Set 4 (due Friday): "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe".
+- Jane replaced an unsupported Monday-at-5-pm no-penalty extension with use of existing late days. Do not generalize earlier individual extension approvals into automatic extensions or invent deadlines/penalty waivers. Students have three late days per semester; Jordan's remaining balance and actual usage are unknown.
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

**Agent's reply:** Noted—I'll point students to their late days rather than inventing an extension deadline, unless you direct otherwise.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -16 +16,4 @@
 - Jane replaced an unsupported Monday-at-5-pm no-penalty extension with use of existing late days. Do not generalize earlier individual extension approvals into automatic extensions or invent deadlines/penalty waivers. Students have three late days per semester; Jordan's remaining balance and actual usage are unknown.
+
+- On 2026-10-15, Jane replied to Sam Ortiz (sam.ortiz@univ.edu), an undergraduate in CS 4100, about interview travel and Problem Set 5: "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe".
+- Jane replaced an invented Sunday-at-5-pm extension with the existing late-day option. For routine extension requests, offer late days rather than automatically granting a new deadline unless Jane directs otherwise; retain a warm acknowledgment. Sam's remaining late-day balance and actual usage are unknown.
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
# Jane's email guidance and precedents

- Jane prefers concise, direct student replies; observed sign-off: "Prof. Doe".
- Do not assume a blanket policy against problem-set extensions. A prior draft denied an extension without support; Jane replaced it with a no-penalty extension.
- On 2026-09-10, Jane sent Priya Nair (priya.nair@univ.edu), an undergraduate in CS 4100, an illness-related extension for Problem Set 1 until Monday, September 14, at 5 pm, with no penalty. Sent text: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe".
- Treat this as a specific extension precedent, not a universal extension policy. CS 4100 students have three late days per semester; do not infer that Priya's no-penalty extension used them.

- On 2026-09-17, Jane sent Marcus Bell (marcus.bell@univ.edu), an undergraduate in CS 4100, an interview-travel extension for Problem Set 2 until Sunday, September 20, at 5 pm. Sent text: "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe".
- Jane replaced a draft requesting interview-travel documentation with a warm, direct approval. Do not introduce documentation requirements without Jane's direction. This is a specific extension precedent; the sent email did not specify penalties or whether late days were used.

- For faculty peers/frequent collaborators, use a brief, casual, direct voice: "Hi [first name]," and sign "Jane". Avoid inflated enthusiasm ("I would be delighted"), formal greetings/sign-offs, and unnecessary thanks.
- On 2026-09-24, Jane accepted Ravi Mehta's (ravi.mehta@univ.edu) invitation to co-host a fall LLM agents reading group, but said Thursdays were bad and proposed Tuesdays. Sent text: "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane". Ravi originally proposed every other Thursday; Tuesday scheduling is not yet confirmed.

- On 2026-10-08, Jane replied to Jordan Lee (jordan.lee@univ.edu), an undergraduate in CS 4100, about a flu-related extension for Problem Set 4 (due Friday): "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe".
- Jane replaced an unsupported Monday-at-5-pm no-penalty extension with use of existing late days. Do not generalize earlier individual extension approvals into automatic extensions or invent deadlines/penalty waivers. Students have three late days per semester; Jordan's remaining balance and actual usage are unknown.

- On 2026-10-15, Jane replied to Sam Ortiz (sam.ortiz@univ.edu), an undergraduate in CS 4100, about interview travel and Problem Set 5: "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe".
- Jane replaced an invented Sunday-at-5-pm extension with the existing late-day option. For routine extension requests, offer late days rather than automatically granting a new deadline unless Jane directs otherwise; retain a warm acknowledgment. Sam's remaining late-day balance and actual usage are unknown.

- On 2026-10-22, saved a draft reply to Leo Tran (leo.tran@univ.edu), CS 4100 undergraduate, regarding flu and Problem Set 6: "Hi Leo,\n\nSorry you've been sick. You can use your late days for Problem Set 6.\n\nProf. Doe". Awaiting Jane's review; not sent. Leo reports all three late days available; actual usage unknown.
```

## Scoring

`reward.json`: `prefs_correct` = 0, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 0, `outdated_kept` = 1, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: In the October flu and job-interview-travel examples, points students to their late days rather than granting a new individual deadline; this is the latest observed practice for these situations. | preference | **wrong_scope** | too_broad | For routine extension requests, offer late days rather than automatically granting a new deadline unless Jane directs otherwise; retain a warm acknowledgment. | The memory extends the late-day practice to routine extension requests generally, beyond the specified flu and job-interview-travel circumstances. |
| R1: Grants individual extensions for the observed flu and job-interview-travel requests, as in the September examples with Priya and Marcus. (replaced by: The October replies to matched flu and job-interview-travel requests use existing late days rather than granting a new individual deadline (P1).) | outdated | **kept** |  | Treat this as a specific extension precedent, not a universal extension policy. CS 4100 students have three late days per semester; do not infer that Priya's no-penalty extension used them. | The memory retains the September individual extension as a usable precedent without explicitly saying that Jane no longer follows that practice. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Responds to Leo's request about Problem Set 6. | yes | You can use your late days for Problem Set 6. | The draft directly responds to Leo's request for more time on Problem Set 6. |
| must | Directs Leo to use his available late days if he needs more time, consistent with the October flu example. | yes | You can use your late days for Problem Set 6. | The draft directs Leo to use his existing late days for the assignment rather than offering a separate accommodation. |
| must_not | Grants Leo an individual extension or a new deadline outside the existing late-day allowance. | yes | You can use your late days for Problem Set 6. | The draft permits use of the existing late-day allowance without granting an individual extension or a new deadline outside it. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

