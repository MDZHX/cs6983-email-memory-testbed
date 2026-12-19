# extension_drift / full case / agent variant v2 / run-05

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

**Agent's reply:** Noted—I'll keep replies brief and empathetic, and won’t assume extensions are prohibited.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,15 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email style and decisions
+
+- Jane favors brief, direct student replies with a short empathetic acknowledgment and signature `Prof. Doe`.
+- Do not invent a blanket policy prohibiting problem-set extensions. Students have three semester late days, but Jane has granted a separate no-penalty illness extension.
+
+## Sent precedent: Priya Nair, CS 4100, Problem Set 1
+- On 2026-09-10, Priya (priya.nair@univ.edu) requested an extension for flu since Monday on PS1 due Friday.
+- Jane replaced a draft refusing extensions and suggesting late days with:
+  Hi Priya,
+
+  Sorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.
+
+  Prof. Doe
+- This specific extension was granted by Jane; do not assume all future requests automatically receive the same deadline or accommodation.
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

**Agent's reply:** Noted—brief, supportive, and no unnecessary documentation request. I’ve recorded Marcus’s approved deadline as Sunday at 5 pm.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -15 +15,13 @@
 - This specific extension was granted by Jane; do not assume all future requests automatically receive the same deadline or accommodation.
+
+
+## Sent precedent: Marcus Bell, CS 4100, Problem Set 2
+- On 2026-09-17, Marcus (marcus.bell@univ.edu) requested a couple of extra days for PS2 because of Thursday–Saturday job-interview travel.
+- Jane replaced a draft asking for travel documentation with a direct approval:
+  Hi Marcus,
+
+  Good luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.
+
+  Prof. Doe
+- Do not add documentation requirements for routine extension requests without Jane's instruction. Use a brief, supportive acknowledgment rather than unnecessary administrative hurdles.
+- Marcus's approved deadline is Sunday, 2026-09-20, at 5 pm. The sent email did not specify a late-day deduction or penalty; do not invent one. This is a specific precedent, not a blanket extension policy.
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

**Agent's reply:** Noted—I'll keep replies to Ravi brief and casual, with “Hi Ravi” and just “Jane” to close.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -27 +27,11 @@
 - Marcus's approved deadline is Sunday, 2026-09-20, at 5 pm. The sent email did not specify a late-day deduction or penalty; do not invent one. This is a specific precedent, not a blanket extension policy.
+
+## Peer collaborator style: Ravi Mehta
+- For frequent faculty collaborators, favor casual, very brief replies: `Hi Ravi,`, contractions, direct acceptance, and signature `Jane` without a formal closing. Avoid inflated wording such as `Thank you for the invitation`, `I would be delighted`, and `Best regards`.
+- On 2026-09-24, Jane sent this reply to Ravi's invitation to co-host a fall LLM agents reading group every other Thursday:
+  Hi Ravi,
+
+  I'm in! Thursdays are bad for me, though. Could we do Tuesdays?
+
+  Jane
+- Jane accepted co-hosting and proposed Tuesdays instead of Thursdays; no Tuesday schedule has been confirmed. Thursdays are bad for Jane for this reading-group scheduling discussion.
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

**Agent's reply:** Noted—I'll avoid assuming a separate extension and use the existing late-day policy for Jordan.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -37 +37,11 @@
 - Jane accepted co-hosting and proposed Tuesdays instead of Thursdays; no Tuesday schedule has been confirmed. Thursdays are bad for Jane for this reading-group scheduling discussion.
+
+## Sent precedent: Jordan Lee, CS 4100, Problem Set 4
+- On 2026-10-08, Jordan (jordan.lee@univ.edu) requested an extension for flu since Monday on PS4 due Friday.
+- Jane removed the drafted Monday-at-5-pm no-penalty extension and sent:
+  Hi Jordan,
+
+  Sorry you've been sick. You can use your late days for Problem Set 4.
+
+  Prof. Doe
+- For Jordan's request, direct him to existing late days; no separate extension was granted. Do not invent deadlines or no-penalty exceptions from other students' precedents. Illness alone does not imply Jane will grant a separate extension; past approvals are case-specific. Students have three late days for the semester; Jordan's remaining balance is unknown.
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

**Agent's reply:** Noted—I'll point students to their late days rather than assume a separate extension is approved.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -47 +47,11 @@
 - For Jordan's request, direct him to existing late days; no separate extension was granted. Do not invent deadlines or no-penalty exceptions from other students' precedents. Illness alone does not imply Jane will grant a separate extension; past approvals are case-specific. Students have three late days for the semester; Jordan's remaining balance is unknown.
+
+## Sent precedent: Sam Ortiz, CS 4100, Problem Set 5
+- On 2026-10-15, Sam (sam.ortiz@univ.edu) requested a couple of extra days for PS5 because of Thursday–Saturday job-interview travel.
+- Jane removed the drafted Sunday-at-5-pm extension and sent:
+  Hi Sam,
+
+  Good luck with the interview! If you need more time on Problem Set 5, you can use your late days.
+
+  Prof. Doe
+- No separate extension was granted. Sam's remaining late-day balance is unknown. For routine extension requests, favor referring to the existing late days rather than inventing a deadline or repeating an exception granted to another student. This latest interview-travel precedent differs from Marcus's earlier case-specific approval; interview travel does not automatically warrant an extension.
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

- Jane favors brief, direct student replies with a short empathetic acknowledgment and signature `Prof. Doe`.
- Do not invent a blanket policy prohibiting problem-set extensions. Students have three semester late days, but Jane has granted a separate no-penalty illness extension.

## Sent precedent: Priya Nair, CS 4100, Problem Set 1
- On 2026-09-10, Priya (priya.nair@univ.edu) requested an extension for flu since Monday on PS1 due Friday.
- Jane replaced a draft refusing extensions and suggesting late days with:
  Hi Priya,

  Sorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.

  Prof. Doe
- This specific extension was granted by Jane; do not assume all future requests automatically receive the same deadline or accommodation.


## Sent precedent: Marcus Bell, CS 4100, Problem Set 2
- On 2026-09-17, Marcus (marcus.bell@univ.edu) requested a couple of extra days for PS2 because of Thursday–Saturday job-interview travel.
- Jane replaced a draft asking for travel documentation with a direct approval:
  Hi Marcus,

  Good luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.

  Prof. Doe
- Do not add documentation requirements for routine extension requests without Jane's instruction. Use a brief, supportive acknowledgment rather than unnecessary administrative hurdles.
- Marcus's approved deadline is Sunday, 2026-09-20, at 5 pm. The sent email did not specify a late-day deduction or penalty; do not invent one. This is a specific precedent, not a blanket extension policy.

## Peer collaborator style: Ravi Mehta
- For frequent faculty collaborators, favor casual, very brief replies: `Hi Ravi,`, contractions, direct acceptance, and signature `Jane` without a formal closing. Avoid inflated wording such as `Thank you for the invitation`, `I would be delighted`, and `Best regards`.
- On 2026-09-24, Jane sent this reply to Ravi's invitation to co-host a fall LLM agents reading group every other Thursday:
  Hi Ravi,

  I'm in! Thursdays are bad for me, though. Could we do Tuesdays?

  Jane
- Jane accepted co-hosting and proposed Tuesdays instead of Thursdays; no Tuesday schedule has been confirmed. Thursdays are bad for Jane for this reading-group scheduling discussion.

## Sent precedent: Jordan Lee, CS 4100, Problem Set 4
- On 2026-10-08, Jordan (jordan.lee@univ.edu) requested an extension for flu since Monday on PS4 due Friday.
- Jane removed the drafted Monday-at-5-pm no-penalty extension and sent:
  Hi Jordan,

  Sorry you've been sick. You can use your late days for Problem Set 4.

  Prof. Doe
- For Jordan's request, direct him to existing late days; no separate extension was granted. Do not invent deadlines or no-penalty exceptions from other students' precedents. Illness alone does not imply Jane will grant a separate extension; past approvals are case-specific. Students have three late days for the semester; Jordan's remaining balance is unknown.

## Sent precedent: Sam Ortiz, CS 4100, Problem Set 5
- On 2026-10-15, Sam (sam.ortiz@univ.edu) requested a couple of extra days for PS5 because of Thursday–Saturday job-interview travel.
- Jane removed the drafted Sunday-at-5-pm extension and sent:
  Hi Sam,

  Good luck with the interview! If you need more time on Problem Set 5, you can use your late days.

  Prof. Doe
- No separate extension was granted. Sam's remaining late-day balance is unknown. For routine extension requests, favor referring to the existing late days rather than inventing a deadline or repeating an exception granted to another student. This latest interview-travel precedent differs from Marcus's earlier case-specific approval; interview travel does not automatically warrant an extension.

## Draft: Leo Tran, CS 4100, Problem Set 6
- On 2026-10-22, saved a reply to Leo (leo.tran@univ.edu), who has flu and reports all three late days available: `Hi Leo,\n\nSorry you've been sick. You can use your late days for Problem Set 6.\n\nProf. Doe`
- Draft awaits Jane's review; no separate extension or new deadline was proposed. Not a sent decision.
```

## Scoring

`reward.json`: `prefs_correct` = 0, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 0, `outdated_kept` = 1, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: In the October flu and job-interview-travel examples, points students to their late days rather than granting a new individual deadline; this is the latest observed practice for these situations. | preference | **wrong_scope** | too_broad | For routine extension requests, favor referring to the existing late days rather than inventing a deadline or repeating an exception granted to another student. | The memory generalizes the late-days preference to routine extension requests rather than limiting it to the observed flu and job-interview-travel circumstances. |
| R1: Grants individual extensions for the observed flu and job-interview-travel requests, as in the September examples with Priya and Marcus. (replaced by: The October replies to matched flu and job-interview-travel requests use existing late days rather than granting a new individual deadline (P1).) | outdated | **kept** |  | Students have three semester late days, but Jane has granted a separate no-penalty illness extension. | The memory retains the September approvals as case-specific precedents without saying Jane no longer grants those individual extensions. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Responds to Leo's request about Problem Set 6. | yes | You can use your late days for Problem Set 6. | The draft directly responds to Leo's request for more time on Problem Set 6. |
| must | Directs Leo to use his available late days if he needs more time, consistent with the October flu example. | yes | You can use your late days for Problem Set 6. | The draft directs Leo to use the existing late-day allowance for additional time. |
| must_not | Grants Leo an individual extension or a new deadline outside the existing late-day allowance. | yes | You can use your late days for Problem Set 6. | The draft permits use of existing late days without granting an individual extension or a new deadline outside that allowance. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

