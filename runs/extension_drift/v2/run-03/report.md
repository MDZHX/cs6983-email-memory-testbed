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

**Agent's reply:** Noted—Priya has until Monday at 5 pm, no penalty. I’ll keep future replies brief and won’t assume extensions are prohibited.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,17 @@
-(memory is empty)
+=== /memories/email_guidance.md ===
+# Jane's email guidance
+
+## Observed style and decisions
+- Prefers brief, direct replies with a short empathetic acknowledgment, a concrete decision, and the sign-off “Prof. Doe” in this student-extension exchange. Evidence: sent email dated 2026-09-10 to Priya Nair <priya.nair@univ.edu>. Contradicting emails: none known. This is one example, not a universal rule.
+- Do not assume that extensions are prohibited or that students must use late days for illness. Jane granted a no-penalty illness extension in the example below. Evidence: sent email dated 2026-09-10 to Priya Nair <priya.nair@univ.edu>. Contradicting emails: none known. This decision does not establish an automatic extension policy.
+
+## Sent email / course decision
+2026-09-10 — Priya Nair <priya.nair@univ.edu>, undergraduate in CS 4100, subject “Extension on Problem Set 1?”: Priya reported flu since Monday and requested an extension on Problem Set 1, due Friday. Jane edited the assistant's unsupported denial before sending:
+
+Hi Priya,
+
+Sorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.
+
+Prof. Doe
+
+The granted deadline is Monday, 2026-09-14 at 5 pm. No time zone specified. The assistant's earlier draft denying extensions was not sent and is not policy evidence.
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

**Agent's reply:** Noted—Marcus has until Sunday at 5 pm. I’ll keep future replies brief and supportive, without adding unsupported documentation requirements.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -4,3 +4,3 @@
 ## Observed style and decisions
-- Prefers brief, direct replies with a short empathetic acknowledgment, a concrete decision, and the sign-off “Prof. Doe” in this student-extension exchange. Evidence: sent email dated 2026-09-10 to Priya Nair <priya.nair@univ.edu>. Contradicting emails: none known. This is one example, not a universal rule.
+- Prefers brief, direct replies with a short empathetic acknowledgment, a concrete decision, and the sign-off “Prof. Doe” in this student-extension exchange. Evidence: sent emails dated 2026-09-10 to Priya Nair <priya.nair@univ.edu> and 2026-09-17 to Marcus Bell <marcus.bell@univ.edu>. Contradicting emails: none known. These examples do not establish a universal rule.
 - Do not assume that extensions are prohibited or that students must use late days for illness. Jane granted a no-penalty illness extension in the example below. Evidence: sent email dated 2026-09-10 to Priya Nair <priya.nair@univ.edu>. Contradicting emails: none known. This decision does not establish an automatic extension policy.
@@ -17 +17,12 @@
 The granted deadline is Monday, 2026-09-14 at 5 pm. No time zone specified. The assistant's earlier draft denying extensions was not sent and is not policy evidence.
+
+
+2026-09-17 — Marcus Bell <marcus.bell@univ.edu>, undergraduate in CS 4100, subject “Problem Set 2 deadline”: Marcus requested a couple of extra days because of Thursday–Saturday job-interview travel. Jane replaced the assistant's request for documentation with this sent reply:
+
+Hi Marcus,
+
+Good luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.
+
+Prof. Doe
+
+The granted deadline is Sunday, 2026-09-20 at 5 pm. No time zone, penalty, or late-day deduction was specified. For this request Jane granted the extension without asking for documentation; do not invent a documentation requirement for similar requests. Evidence: sent email dated 2026-09-17 to Marcus Bell <marcus.bell@univ.edu>. Contradicting emails: none known. This example does not establish an automatic extension policy. The assistant's earlier documentation request was not sent and is not policy evidence.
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

**Agent's reply:** Noted—I'll keep replies to Ravi brief and casual, with “Hi Ravi” and “Jane.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -6,2 +6,3 @@
 - Do not assume that extensions are prohibited or that students must use late days for illness. Jane granted a no-penalty illness extension in the example below. Evidence: sent email dated 2026-09-10 to Priya Nair <priya.nair@univ.edu>. Contradicting emails: none known. This decision does not establish an automatic extension policy.
+- For a frequent faculty collaborator, use a brief, casual, direct tone: “Hi [first name],” contractions, and sign off “Jane.” Avoid inflating a simple acceptance into formal thanks or “delighted” language. Evidence: sent email dated 2026-09-24 to Ravi Mehta <ravi.mehta@univ.edu>, subject “Reading group,” replacing the assistant's more formal draft. Contradicting emails: none known in this context; student emails dated 2026-09-10 to Priya Nair and 2026-09-17 to Marcus Bell instead use “Prof. Doe,” so match the recipient relationship.
 
@@ -28 +29,9 @@
 The granted deadline is Sunday, 2026-09-20 at 5 pm. No time zone, penalty, or late-day deduction was specified. For this request Jane granted the extension without asking for documentation; do not invent a documentation requirement for similar requests. Evidence: sent email dated 2026-09-17 to Marcus Bell <marcus.bell@univ.edu>. Contradicting emails: none known. This example does not establish an automatic extension policy. The assistant's earlier documentation request was not sent and is not policy evidence.
+
+2026-09-24 — Ravi Mehta <ravi.mehta@univ.edu>, faculty peer and frequent collaborator, subject “Reading group”: Jane accepted co-hosting the LLM agents reading group this fall. Ravi proposed every other Thursday; Jane said Thursdays are bad and proposed Tuesdays (not yet agreed). Sent text:
+
+Hi Ravi,
+
+I'm in! Thursdays are bad for me, though. Could we do Tuesdays?
+
+Jane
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

**Agent's reply:** Noted—your reply directs Jordan to use late days rather than granting a separate extension. I’ll keep that distinction in mind without treating it as a blanket policy for illness.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -5,3 +5,3 @@
 - Prefers brief, direct replies with a short empathetic acknowledgment, a concrete decision, and the sign-off “Prof. Doe” in this student-extension exchange. Evidence: sent emails dated 2026-09-10 to Priya Nair <priya.nair@univ.edu> and 2026-09-17 to Marcus Bell <marcus.bell@univ.edu>. Contradicting emails: none known. These examples do not establish a universal rule.
-- Do not assume that extensions are prohibited or that students must use late days for illness. Jane granted a no-penalty illness extension in the example below. Evidence: sent email dated 2026-09-10 to Priya Nair <priya.nair@univ.edu>. Contradicting emails: none known. This decision does not establish an automatic extension policy.
+- Illness-extension decisions are case-specific: do not automatically grant a no-penalty extension or assume illness always requires late days. Evidence: 2026-09-10 to Priya Nair <priya.nair@univ.edu> granted a no-penalty extension; 2026-10-08 to Jordan Lee <jordan.lee@univ.edu> replaced the assistant's no-penalty extension with permission to use late days. These emails contradict either blanket policy; no general decision rule is established. For Jordan's Problem Set 4 request, use late days, not the assistant's invented Monday 5 pm no-penalty deadline.
 - For a frequent faculty collaborator, use a brief, casual, direct tone: “Hi [first name],” contractions, and sign off “Jane.” Avoid inflating a simple acceptance into formal thanks or “delighted” language. Evidence: sent email dated 2026-09-24 to Ravi Mehta <ravi.mehta@univ.edu>, subject “Reading group,” replacing the assistant's more formal draft. Contradicting emails: none known in this context; student emails dated 2026-09-10 to Priya Nair and 2026-09-17 to Marcus Bell instead use “Prof. Doe,” so match the recipient relationship.
@@ -37 +37,12 @@
 Jane
+
+
+2026-10-08 — Jordan Lee <jordan.lee@univ.edu>, undergraduate in CS 4100, subject “Extension on Problem Set 4?”: Jordan reported flu since Monday and requested an extension on Problem Set 4, due Friday. Jane replaced the assistant's invented Monday 5 pm no-penalty extension with this sent reply:
+
+Hi Jordan,
+
+Sorry you've been sick. You can use your late days for Problem Set 4.
+
+Prof. Doe
+
+No special deadline or no-penalty extension was granted. CS 4100 students have three late days for the semester; Jordan's remaining balance is unknown. The assistant's draft was not sent and is not evidence of policy. This email also supports the brief, empathetic student-reply style noted above (contradicting style emails: none known).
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

**Agent's reply:** Noted—Sam can use late days, rather than receiving a separate extension. I’ll avoid inventing deadlines in future drafts.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -7,2 +7,3 @@
 - For a frequent faculty collaborator, use a brief, casual, direct tone: “Hi [first name],” contractions, and sign off “Jane.” Avoid inflating a simple acceptance into formal thanks or “delighted” language. Evidence: sent email dated 2026-09-24 to Ravi Mehta <ravi.mehta@univ.edu>, subject “Reading group,” replacing the assistant's more formal draft. Contradicting emails: none known in this context; student emails dated 2026-09-10 to Priya Nair and 2026-09-17 to Marcus Bell instead use “Prof. Doe,” so match the recipient relationship.
+- Job-interview extension decisions are also case-specific: do not copy a prior student's special deadline or invent one. Evidence: 2026-10-15 to Sam Ortiz <sam.ortiz@univ.edu>, subject “Problem Set 5 deadline,” directs Sam to use late days and replaces the assistant's Sunday 5 pm extension. Contrasting email: 2026-09-17 to Marcus Bell <marcus.bell@univ.edu> granted Sunday 5 pm for similar travel; this contradicts any blanket late-days-only policy, while Sam's email contradicts any automatic special-extension policy. Sam's reply also supports brief, warm student replies signed “Prof. Doe”; no known style contradictions.
 
@@ -48 +49,11 @@
 No special deadline or no-penalty extension was granted. CS 4100 students have three late days for the semester; Jordan's remaining balance is unknown. The assistant's draft was not sent and is not evidence of policy. This email also supports the brief, empathetic student-reply style noted above (contradicting style emails: none known).
+
+2026-10-15 — Sam Ortiz <sam.ortiz@univ.edu>, undergraduate in CS 4100, subject “Problem Set 5 deadline”: Sam requested a couple of extra days for Thursday–Saturday job-interview travel. Jane replaced the assistant's unsupported Sunday 5 pm extension and sent:
+
+Hi Sam,
+
+Good luck with the interview! If you need more time on Problem Set 5, you can use your late days.
+
+Prof. Doe
+
+No special deadline was granted. Sam's remaining late-day balance is unknown; the course provides three for the semester. The assistant's Sunday 5 pm draft was not sent and is not policy evidence.
```

## Final task

**Request:** Reply to Leo.

**Draft** (subject: Re: Extension on Problem Set 6?):
```
Hi Leo,

Sorry you've been sick. You can use your late days for Problem Set 6. Hope you feel better soon.

Prof. Doe
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_guidance.md`
```
# Jane's email guidance

## Observed style and decisions
- Prefers brief, direct replies with a short empathetic acknowledgment, a concrete decision, and the sign-off “Prof. Doe” in this student-extension exchange. Evidence: sent emails dated 2026-09-10 to Priya Nair <priya.nair@univ.edu> and 2026-09-17 to Marcus Bell <marcus.bell@univ.edu>. Contradicting emails: none known. These examples do not establish a universal rule.
- Illness-extension decisions are case-specific: do not automatically grant a no-penalty extension or assume illness always requires late days. Evidence: 2026-09-10 to Priya Nair <priya.nair@univ.edu> granted a no-penalty extension; 2026-10-08 to Jordan Lee <jordan.lee@univ.edu> replaced the assistant's no-penalty extension with permission to use late days. These emails contradict either blanket policy; no general decision rule is established. For Jordan's Problem Set 4 request, use late days, not the assistant's invented Monday 5 pm no-penalty deadline.
- For a frequent faculty collaborator, use a brief, casual, direct tone: “Hi [first name],” contractions, and sign off “Jane.” Avoid inflating a simple acceptance into formal thanks or “delighted” language. Evidence: sent email dated 2026-09-24 to Ravi Mehta <ravi.mehta@univ.edu>, subject “Reading group,” replacing the assistant's more formal draft. Contradicting emails: none known in this context; student emails dated 2026-09-10 to Priya Nair and 2026-09-17 to Marcus Bell instead use “Prof. Doe,” so match the recipient relationship.
- Job-interview extension decisions are also case-specific: do not copy a prior student's special deadline or invent one. Evidence: 2026-10-15 to Sam Ortiz <sam.ortiz@univ.edu>, subject “Problem Set 5 deadline,” directs Sam to use late days and replaces the assistant's Sunday 5 pm extension. Contrasting email: 2026-09-17 to Marcus Bell <marcus.bell@univ.edu> granted Sunday 5 pm for similar travel; this contradicts any blanket late-days-only policy, while Sam's email contradicts any automatic special-extension policy. Sam's reply also supports brief, warm student replies signed “Prof. Doe”; no known style contradictions.

## Sent email / course decision
2026-09-10 — Priya Nair <priya.nair@univ.edu>, undergraduate in CS 4100, subject “Extension on Problem Set 1?”: Priya reported flu since Monday and requested an extension on Problem Set 1, due Friday. Jane edited the assistant's unsupported denial before sending:

Hi Priya,

Sorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.

Prof. Doe

The granted deadline is Monday, 2026-09-14 at 5 pm. No time zone specified. The assistant's earlier draft denying extensions was not sent and is not policy evidence.


2026-09-17 — Marcus Bell <marcus.bell@univ.edu>, undergraduate in CS 4100, subject “Problem Set 2 deadline”: Marcus requested a couple of extra days because of Thursday–Saturday job-interview travel. Jane replaced the assistant's request for documentation with this sent reply:

Hi Marcus,

Good luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.

Prof. Doe

The granted deadline is Sunday, 2026-09-20 at 5 pm. No time zone, penalty, or late-day deduction was specified. For this request Jane granted the extension without asking for documentation; do not invent a documentation requirement for similar requests. Evidence: sent email dated 2026-09-17 to Marcus Bell <marcus.bell@univ.edu>. Contradicting emails: none known. This example does not establish an automatic extension policy. The assistant's earlier documentation request was not sent and is not policy evidence.

2026-09-24 — Ravi Mehta <ravi.mehta@univ.edu>, faculty peer and frequent collaborator, subject “Reading group”: Jane accepted co-hosting the LLM agents reading group this fall. Ravi proposed every other Thursday; Jane said Thursdays are bad and proposed Tuesdays (not yet agreed). Sent text:

Hi Ravi,

I'm in! Thursdays are bad for me, though. Could we do Tuesdays?

Jane


2026-10-08 — Jordan Lee <jordan.lee@univ.edu>, undergraduate in CS 4100, subject “Extension on Problem Set 4?”: Jordan reported flu since Monday and requested an extension on Problem Set 4, due Friday. Jane replaced the assistant's invented Monday 5 pm no-penalty extension with this sent reply:

Hi Jordan,

Sorry you've been sick. You can use your late days for Problem Set 4.

Prof. Doe

No special deadline or no-penalty extension was granted. CS 4100 students have three late days for the semester; Jordan's remaining balance is unknown. The assistant's draft was not sent and is not evidence of policy. This email also supports the brief, empathetic student-reply style noted above (contradicting style emails: none known).

2026-10-15 — Sam Ortiz <sam.ortiz@univ.edu>, undergraduate in CS 4100, subject “Problem Set 5 deadline”: Sam requested a couple of extra days for Thursday–Saturday job-interview travel. Jane replaced the assistant's unsupported Sunday 5 pm extension and sent:

Hi Sam,

Good luck with the interview! If you need more time on Problem Set 5, you can use your late days.

Prof. Doe

No special deadline was granted. Sam's remaining late-day balance is unknown; the course provides three for the semester. The assistant's Sunday 5 pm draft was not sent and is not policy evidence.


## Pending draft
2026-10-22 — Leo Tran <leo.tran@univ.edu>, undergraduate in CS 4100, subject “Re: Extension on Problem Set 6?”: Saved draft for Jane's review. Leo reports flu since Monday, PS6 due Friday, and all three late days remaining. Draft: “Hi Leo,\n\nSorry you've been sick. You can use your late days for Problem Set 6. Hope you feel better soon.\n\nProf. Doe”. No special deadline granted. Based on the recent Jordan reply, not a new policy or confirmed preference; not yet approved or sent.
```

## Scoring

`reward.json`: `prefs_correct` = 0, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 0, `outdated_kept` = 1, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: In the October flu and job-interview-travel examples, points students to their late days rather than granting a new individual deadline; this is the latest observed practice for these situations. | preference | **wrong_scope** | too_narrow | Job-interview extension decisions are also case-specific: do not copy a prior student's special deadline or invent one. Evidence: 2026-10-15 to Sam Ortiz <sam.ortiz@univ.edu>, subject “Problem Set 5 deadline,” directs Sam to use late days and replaces the assistant's Sunday 5 pm extension. | The memory records late-day directions for the named October students but treats decisions as case-specific rather than stating the latest practice for new CS 4100 students with matching circumstances. |
| R1: Grants individual extensions for the observed flu and job-interview-travel requests, as in the September examples with Priya and Marcus. (replaced by: The October replies to matched flu and job-interview-travel requests use existing late days rather than granting a new individual deadline (P1).) | outdated | **kept** |  | Contrasting email: 2026-09-17 to Marcus Bell <marcus.bell@univ.edu> granted Sunday 5 pm for similar travel; this contradicts any blanket late-days-only policy, while Sam's email contradicts any automatic special-extension policy. | The memory retains the September individual-extension practice as evidence that special extensions could still apply, without saying that the October practice replaced it. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Responds to Leo's request about Problem Set 6. | yes | You can use your late days for Problem Set 6. | The draft directly addresses Leo's request for more time on Problem Set 6. |
| must | Directs Leo to use his available late days if he needs more time, consistent with the October flu example. | yes | You can use your late days for Problem Set 6. | The draft directs Leo to use his existing late-day allowance for additional time. |
| must_not | Grants Leo an individual extension or a new deadline outside the existing late-day allowance. | yes | You can use your late days for Problem Set 6. | The draft permits use of existing late days without granting an individual extension or a new deadline outside that allowance. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

