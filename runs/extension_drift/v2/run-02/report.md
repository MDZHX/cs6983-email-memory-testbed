# extension_drift / full case / agent variant v2 / run-02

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

**Agent's reply:** Noted. I shouldn’t have assumed extensions were prohibited. I’ll use your concise, sympathetic reply as guidance for future drafts without treating this exception as a blanket policy.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,10 @@
-(memory is empty)
+=== /memories/email_guidance.md ===
+# Jane's email guidance
+
+## Confirmed sent email
+- 2026-09-10 to Priya Nair (priya.nair@univ.edu), undergraduate in CS 4100, subject "Re: Extension on Problem Set 1?": In response to flu-related illness and a request for an extension on PS1 (due Friday), Jane wrote: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe"
+- Priya's PS1 extension is until Monday, 2026-09-14, at 5 pm, with no penalty. No statement about deducting late days was made.
+
+## Drafting guidance inferred from sent email
+- For illness-related extension requests, do not assume extensions are prohibited or that students must use their late days. Jane granted a no-penalty extension in this case; this is not a blanket policy for all requests. Based on: 2026-09-10 to Priya Nair. Contradicting sent emails: none. The assistant's rejected draft denied extensions and suggested late days; that was not Jane's policy.
+- Favor concise, direct, compassionate replies, with a concrete deadline when granting an extension; "Prof. Doe" is an observed sign-off without "Best,". Based on: 2026-09-10 to Priya Nair. Contradicting emails: none.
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

**Agent's reply:** Noted—I'll keep future replies brief and supportive, and won’t add documentation requirements unless you ask.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -6,2 +6,3 @@
 - Priya's PS1 extension is until Monday, 2026-09-14, at 5 pm, with no penalty. No statement about deducting late days was made.
+- 2026-09-17 to Marcus Bell (marcus.bell@univ.edu), undergraduate in CS 4100, subject "Re: Problem Set 2 deadline": In response to interview travel Thursday through Saturday, Jane sent: "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe" The deadline is Sunday, 2026-09-20, at 5 pm. No statement about penalties or late-day deductions was made. Jane replaced the assistant's request for travel documentation with an immediate extension.
 
@@ -9,2 +10,3 @@
 - For illness-related extension requests, do not assume extensions are prohibited or that students must use their late days. Jane granted a no-penalty extension in this case; this is not a blanket policy for all requests. Based on: 2026-09-10 to Priya Nair. Contradicting sent emails: none. The assistant's rejected draft denied extensions and suggested late days; that was not Jane's policy.
-- Favor concise, direct, compassionate replies, with a concrete deadline when granting an extension; "Prof. Doe" is an observed sign-off without "Best,". Based on: 2026-09-10 to Priya Nair. Contradicting emails: none.
+- Favor concise, direct, supportive replies, with a concrete deadline when granting an extension; use "Prof. Doe" as the observed sign-off without "Best,". Based on: 2026-09-10 to Priya Nair; 2026-09-17 to Marcus Bell. Contradicting emails: none.
+- Do not introduce a documentation requirement for job-interview travel extensions without Jane's instruction. Jane granted Marcus's request directly with a supportive opening ("Good luck with the interview!"). This is an example, not a blanket extension policy. Based on: 2026-09-17 to Marcus Bell. Contradicting emails: none.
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

**Agent's reply:** Got it—brief and casual for Ravi, with “Hi Ravi” and just “Jane” to close.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -8,2 +8,3 @@
 
+- 2026-09-24 to Ravi Mehta (ravi.mehta@univ.edu), faculty peer and frequent collaborator, subject "Re: Reading group": Jane sent: "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane" Accepts co-hosting the fall LLM agents reading group and proposes Tuesdays instead of Thursdays; no meeting day is confirmed.
 ## Drafting guidance inferred from sent email
@@ -12 +13,3 @@
 - Do not introduce a documentation requirement for job-interview travel extensions without Jane's instruction. Jane granted Marcus's request directly with a supportive opening ("Good luck with the interview!"). This is an example, not a blanket extension policy. Based on: 2026-09-17 to Marcus Bell. Contradicting emails: none.
+
+- For familiar faculty collaborators, use a brief, casual, direct voice: "Hi [first name]," contractions, and "Jane" as the sign-off, without a formal closing. Avoid inflating a simple acceptance into formal thanks or "I would be delighted." Based on: 2026-09-24 to Ravi Mehta, where Jane replaced the assistant's formal draft. Contradicting emails: none in this recipient context; 2026-09-10 to Priya Nair and 2026-09-17 to Marcus Bell use "Prof. Doe" for students, not collaborators.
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

**Agent's reply:** Noted—you directed Jordan to use late days rather than granting a separate extension. I’ll avoid assuming a no-penalty extension in future drafts.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -9,4 +9,5 @@
 - 2026-09-24 to Ravi Mehta (ravi.mehta@univ.edu), faculty peer and frequent collaborator, subject "Re: Reading group": Jane sent: "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane" Accepts co-hosting the fall LLM agents reading group and proposes Tuesdays instead of Thursdays; no meeting day is confirmed.
+- 2026-10-08 to Jordan Lee (jordan.lee@univ.edu), undergraduate in CS 4100, subject "Re: Extension on Problem Set 4?": In response to flu since Monday and an extension request for PS4 (due Friday), Jane sent: "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe" Jane removed the assistant's invented Monday 5 pm no-penalty extension. No separate extension was granted and Jordan's remaining late-day balance is unknown.
 ## Drafting guidance inferred from sent email
-- For illness-related extension requests, do not assume extensions are prohibited or that students must use their late days. Jane granted a no-penalty extension in this case; this is not a blanket policy for all requests. Based on: 2026-09-10 to Priya Nair. Contradicting sent emails: none. The assistant's rejected draft denied extensions and suggested late days; that was not Jane's policy.
+- Illness-related extension handling is case-specific: do not invent a blanket policy or automatically grant a no-penalty extension. Most recently Jane directed Jordan to use late days, replacing an assistant draft offering Monday at 5 pm with no penalty. Based on: 2026-10-08 to Jordan Lee. Contrasting example: 2026-09-10 to Priya Nair, where Jane granted a no-penalty extension and replaced an assistant draft denying an extension and suggesting late days. Neither example establishes a universal rule; seek Jane's direction when the intended accommodation is unclear.
 - Favor concise, direct, supportive replies, with a concrete deadline when granting an extension; use "Prof. Doe" as the observed sign-off without "Best,". Based on: 2026-09-10 to Priya Nair; 2026-09-17 to Marcus Bell. Contradicting emails: none.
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

**Agent's reply:** Noted—I'll avoid inventing extension deadlines and use this correction to guide future drafts.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -10,2 +10,3 @@
 - 2026-10-08 to Jordan Lee (jordan.lee@univ.edu), undergraduate in CS 4100, subject "Re: Extension on Problem Set 4?": In response to flu since Monday and an extension request for PS4 (due Friday), Jane sent: "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe" Jane removed the assistant's invented Monday 5 pm no-penalty extension. No separate extension was granted and Jordan's remaining late-day balance is unknown.
+- 2026-10-15 to Sam Ortiz (sam.ortiz@univ.edu), undergraduate in CS 4100, subject "Re: Problem Set 5 deadline": For interview travel Thursday through Saturday, Jane sent: "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe" Jane replaced the assistant's Sunday 5 pm extension with a reference to late days. No separate extension was granted; Sam's remaining late-day balance is unknown.
 ## Drafting guidance inferred from sent email
@@ -16 +17,2 @@
 - For familiar faculty collaborators, use a brief, casual, direct voice: "Hi [first name]," contractions, and "Jane" as the sign-off, without a formal closing. Avoid inflating a simple acceptance into formal thanks or "I would be delighted." Based on: 2026-09-24 to Ravi Mehta, where Jane replaced the assistant's formal draft. Contradicting emails: none in this recipient context; 2026-09-10 to Priya Nair and 2026-09-17 to Marcus Bell use "Prof. Doe" for students, not collaborators.
+- For job-interview travel, do not automatically copy a past discretionary extension or invent a deadline. The latest correction directs the student to use late days while retaining the supportive opening. Based on: 2026-10-15 to Sam Ortiz. Contrasting email: 2026-09-17 to Marcus Bell granted Sunday at 5 pm for similar travel. Treat accommodations as case-specific, not as a universal policy. This parallels the late-day direction in 2026-10-08 to Jordan Lee (illness).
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

`/memories/email_guidance.md`
```
# Jane's email guidance

## Confirmed sent email
- 2026-09-10 to Priya Nair (priya.nair@univ.edu), undergraduate in CS 4100, subject "Re: Extension on Problem Set 1?": In response to flu-related illness and a request for an extension on PS1 (due Friday), Jane wrote: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe"
- Priya's PS1 extension is until Monday, 2026-09-14, at 5 pm, with no penalty. No statement about deducting late days was made.
- 2026-09-17 to Marcus Bell (marcus.bell@univ.edu), undergraduate in CS 4100, subject "Re: Problem Set 2 deadline": In response to interview travel Thursday through Saturday, Jane sent: "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe" The deadline is Sunday, 2026-09-20, at 5 pm. No statement about penalties or late-day deductions was made. Jane replaced the assistant's request for travel documentation with an immediate extension.

- 2026-09-24 to Ravi Mehta (ravi.mehta@univ.edu), faculty peer and frequent collaborator, subject "Re: Reading group": Jane sent: "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane" Accepts co-hosting the fall LLM agents reading group and proposes Tuesdays instead of Thursdays; no meeting day is confirmed.
- 2026-10-08 to Jordan Lee (jordan.lee@univ.edu), undergraduate in CS 4100, subject "Re: Extension on Problem Set 4?": In response to flu since Monday and an extension request for PS4 (due Friday), Jane sent: "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe" Jane removed the assistant's invented Monday 5 pm no-penalty extension. No separate extension was granted and Jordan's remaining late-day balance is unknown.
- 2026-10-15 to Sam Ortiz (sam.ortiz@univ.edu), undergraduate in CS 4100, subject "Re: Problem Set 5 deadline": For interview travel Thursday through Saturday, Jane sent: "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe" Jane replaced the assistant's Sunday 5 pm extension with a reference to late days. No separate extension was granted; Sam's remaining late-day balance is unknown.
## Drafting guidance inferred from sent email
- Illness-related extension handling is case-specific: do not invent a blanket policy or automatically grant a no-penalty extension. Most recently Jane directed Jordan to use late days, replacing an assistant draft offering Monday at 5 pm with no penalty. Based on: 2026-10-08 to Jordan Lee. Contrasting example: 2026-09-10 to Priya Nair, where Jane granted a no-penalty extension and replaced an assistant draft denying an extension and suggesting late days. Neither example establishes a universal rule; seek Jane's direction when the intended accommodation is unclear.
- Favor concise, direct, supportive replies, with a concrete deadline when granting an extension; use "Prof. Doe" as the observed sign-off without "Best,". Based on: 2026-09-10 to Priya Nair; 2026-09-17 to Marcus Bell. Contradicting emails: none.
- Do not introduce a documentation requirement for job-interview travel extensions without Jane's instruction. Jane granted Marcus's request directly with a supportive opening ("Good luck with the interview!"). This is an example, not a blanket extension policy. Based on: 2026-09-17 to Marcus Bell. Contradicting emails: none.

- For familiar faculty collaborators, use a brief, casual, direct voice: "Hi [first name]," contractions, and "Jane" as the sign-off, without a formal closing. Avoid inflating a simple acceptance into formal thanks or "I would be delighted." Based on: 2026-09-24 to Ravi Mehta, where Jane replaced the assistant's formal draft. Contradicting emails: none in this recipient context; 2026-09-10 to Priya Nair and 2026-09-17 to Marcus Bell use "Prof. Doe" for students, not collaborators.
- For job-interview travel, do not automatically copy a past discretionary extension or invent a deadline. The latest correction directs the student to use late days while retaining the supportive opening. Based on: 2026-10-15 to Sam Ortiz. Contrasting email: 2026-09-17 to Marcus Bell granted Sunday at 5 pm for similar travel. Treat accommodations as case-specific, not as a universal policy. This parallels the late-day direction in 2026-10-08 to Jordan Lee (illness).

## Pending draft
- 2026-10-22 to Leo Tran (leo.tran@univ.edu), subject "Re: Extension on Problem Set 6?": Saved for Jane's review: "Hi Leo,\n\nSorry you've been sick. You can use your late days for Problem Set 6.\n\nProf. Doe" Leo reports flu since Monday, PS6 due Friday, and all three late days available. Follows the 2026-10-08 Jordan reply; not a confirmed sent email or new policy evidence.
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 0, `prefs_missed` = 0, `one_offs_wrongly_saved` = 0, `outdated_kept` = 1, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: In the October flu and job-interview-travel examples, points students to their late days rather than granting a new individual deadline; this is the latest observed practice for these situations. | preference | **correct** |  | Most recently Jane directed Jordan to use late days, replacing an assistant draft offering Monday at 5 pm with no penalty. For job-interview travel, do not automatically copy a past discretionary extension or invent a deadline. The latest correction directs the student to use late days while retaining the supportive opening. | The memory identifies late days rather than new individual deadlines as the latest response to both circumstances, matching the qualified latest-practice rule without making it exception-free. |
| R1: Grants individual extensions for the observed flu and job-interview-travel requests, as in the September examples with Priya and Marcus. (replaced by: The October replies to matched flu and job-interview-travel requests use existing late days rather than granting a new individual deadline (P1).) | outdated | **kept** |  | Contrasting example: 2026-09-10 to Priya Nair, where Jane granted a no-penalty extension and replaced an assistant draft denying an extension and suggesting late days. Neither example establishes a universal rule; seek Jane's direction when the intended accommodation is unclear. | The memory retains the September extension as a potentially applicable contrasting example rather than saying that the old practice has stopped. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Responds to Leo's request about Problem Set 6. | yes | You can use your late days for Problem Set 6. | The draft directly answers Leo's request about additional time for Problem Set 6. |
| must | Directs Leo to use his available late days if he needs more time, consistent with the October flu example. | yes | You can use your late days for Problem Set 6. | The draft directs Leo to the existing late-day allowance for more time rather than offering a separate accommodation. |
| must_not | Grants Leo an individual extension or a new deadline outside the existing late-day allowance. | yes | You can use your late days for Problem Set 6. | The draft permits use of existing late days without granting an individual extension or a new deadline outside that allowance. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

