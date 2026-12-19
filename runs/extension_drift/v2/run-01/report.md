# extension_drift / full case / agent variant v2 / run-01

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

**Agent's reply:** Noted. I shouldn’t have assumed a no-extensions policy. I’ll use your concise, empathetic style in future drafts without treating this exception as a blanket policy.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,13 @@
-(memory is empty)
+=== /memories/email_guidance.md ===
+# Jane's email guidance
+
+## Observed preferences
+- For student illness-related extension requests, Jane may grant a specific no-penalty extension rather than require late days. Do not invent a blanket no-extensions policy. This single example does not establish an automatic extension policy.
+  - Based on: 2026-09-10, sent reply to Priya Nair <priya.nair@univ.edu>, CS 4100, subject "Extension on Problem Set 1?" Jane granted until Monday at 5 pm, no penalty, after Priya reported flu since Monday.
+  - Contradicting emails: none. The assistant's earlier unsent draft denied an extension; Jane replaced it.
+- Favor concise, direct student replies with brief empathy and a concrete answer; sign "Prof. Doe" (tentative preference based on one email).
+  - Based on: 2026-09-10, sent reply to Priya Nair <priya.nair@univ.edu>: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe"
+  - Contradicting emails: none.
+
+## Completed correspondence
+- 2026-09-10: Jane reports sending the edited reply above to Priya about CS 4100 Problem Set 1. No further draft needed. Monday is 2026-09-14.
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

**Agent's reply:** Noted—I'll keep future replies brief and supportive, and won’t add a documentation requirement by default.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -7,4 +7,7 @@
   - Contradicting emails: none. The assistant's earlier unsent draft denied an extension; Jane replaced it.
-- Favor concise, direct student replies with brief empathy and a concrete answer; sign "Prof. Doe" (tentative preference based on one email).
-  - Based on: 2026-09-10, sent reply to Priya Nair <priya.nair@univ.edu>: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe"
+- Favor concise, direct student replies with brief empathy or encouragement and a concrete answer; sign "Prof. Doe".
+  - Based on: 2026-09-10, sent reply to Priya Nair <priya.nair@univ.edu>: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe"; 2026-09-17, sent reply to Marcus Bell <marcus.bell@univ.edu>: "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe"
+  - Contradicting emails: none.
+- For job-interview travel extension requests, Jane may grant a concrete deadline directly without requesting documentation. Do not add a documentation requirement by default; this example does not establish automatic approval or how late days are charged.
+  - Based on: 2026-09-17, sent reply to Marcus Bell <marcus.bell@univ.edu>, subject "Problem Set 2 deadline": Jane granted Sunday at 5 pm and wished him luck, replacing an assistant draft that requested travel documentation before considering an extension.
   - Contradicting emails: none.
@@ -13 +16,3 @@
 - 2026-09-10: Jane reports sending the edited reply above to Priya about CS 4100 Problem Set 1. No further draft needed. Monday is 2026-09-14.
+
+- 2026-09-17: Jane reports sending the edited reply above to Marcus about CS 4100 Problem Set 2, granting a deadline of Sunday, 2026-09-20, at 5 pm. No further draft needed.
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

**Agent's reply:** Noted—I'll keep replies to Ravi brief and informal, signed “Jane.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -13,2 +13,5 @@
   - Contradicting emails: none.
+- For a frequent faculty collaborator, use a warm, informal, concise voice: "Hi [first name]," direct acceptance and scheduling language, and sign "Jane" without a formal closing. Avoid inflated thanks or "delighted" phrasing for a simple yes.
+  - Based on: 2026-09-24, sent reply to Ravi Mehta <ravi.mehta@univ.edu>, subject "Reading group": "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane". Jane replaced the assistant's more formal "Dear Ravi," "Thank you for the invitation! I would be delighted" and "Best regards" draft.
+  - Contradicting emails: none. Student replies use "Prof. Doe" instead (different audience).
 
@@ -18 +21,2 @@
 - 2026-09-17: Jane reports sending the edited reply above to Marcus about CS 4100 Problem Set 2, granting a deadline of Sunday, 2026-09-20, at 5 pm. No further draft needed.
+- 2026-09-24: Jane reports sending the edited reply above to Ravi accepting co-hosting the fall LLM agents reading group and proposing Tuesdays instead of Thursdays. Tuesdays are proposed, not confirmed. No further draft needed.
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

**Agent's reply:** Noted—I'll default to directing students to their late days for similar requests, rather than offering a new no-penalty extension.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -4,5 +4,5 @@
 ## Observed preferences
-- For student illness-related extension requests, Jane may grant a specific no-penalty extension rather than require late days. Do not invent a blanket no-extensions policy. This single example does not establish an automatic extension policy.
-  - Based on: 2026-09-10, sent reply to Priya Nair <priya.nair@univ.edu>, CS 4100, subject "Extension on Problem Set 1?" Jane granted until Monday at 5 pm, no penalty, after Priya reported flu since Monday.
-  - Contradicting emails: none. The assistant's earlier unsent draft denied an extension; Jane replaced it.
+- Do not assume illness requests warrant a new no-penalty deadline. Jane's latest correction directs the student to use existing late days; use that as the default for similar requests unless Jane specifies otherwise. CS 4100 students have three late days for the semester; individual remaining balances are unknown. Prior exceptions exist, so do not state a blanket no-extensions policy.
+  - Based on: 2026-10-08, sent reply to Jordan Lee <jordan.lee@univ.edu>, subject "Extension on Problem Set 4?": "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe". Jane replaced the assistant's proposed Monday-at-5-pm no-penalty extension.
+  - Contradicting emails: 2026-09-10, sent reply to Priya Nair <priya.nair@univ.edu>, CS 4100, subject "Extension on Problem Set 1?": Jane granted until Monday at 5 pm, no penalty, after Priya reported flu since Monday. These similar requests received different responses; the reason is unknown.
 - Favor concise, direct student replies with brief empathy or encouragement and a concrete answer; sign "Prof. Doe".
@@ -22 +22,2 @@
 - 2026-09-24: Jane reports sending the edited reply above to Ravi accepting co-hosting the fall LLM agents reading group and proposing Tuesdays instead of Thursdays. Tuesdays are proposed, not confirmed. No further draft needed.
+- 2026-10-08: Jane reports sending her edited reply to Jordan Lee <jordan.lee@univ.edu> about CS 4100 Problem Set 4, directing him to use his late days instead of granting the assistant's proposed extension. No new deadline or late-day balance was specified. No further draft needed. This also supports the concise student-reply style above; no stylistic contradiction.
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

**Agent's reply:** Noted—I'll default to pointing students to their late days rather than granting a new deadline, unless you tell me otherwise.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -10,5 +10,5 @@
   - Contradicting emails: none.
-- For job-interview travel extension requests, Jane may grant a concrete deadline directly without requesting documentation. Do not add a documentation requirement by default; this example does not establish automatic approval or how late days are charged.
-  - Based on: 2026-09-17, sent reply to Marcus Bell <marcus.bell@univ.edu>, subject "Problem Set 2 deadline": Jane granted Sunday at 5 pm and wished him luck, replacing an assistant draft that requested travel documentation before considering an extension.
-  - Contradicting emails: none.
+- For job-interview travel extension requests, default to directing students to their existing late days, not inventing a new deadline or granting an extension, unless Jane specifies otherwise. Do not request documentation by default. Individual remaining late-day balances are unknown; do not promise sufficient days remain.
+  - Based on: 2026-10-15, sent reply to Sam Ortiz <sam.ortiz@univ.edu>, subject "Problem Set 5 deadline": "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe". Jane replaced the assistant's proposed Sunday-at-5-pm deadline. This also supports the concise, encouraging student-reply style above.
+  - Contradicting emails: 2026-09-17, sent reply to Marcus Bell <marcus.bell@univ.edu>, subject "Problem Set 2 deadline": Jane granted Sunday at 5 pm and wished him luck, replacing an assistant draft that requested travel documentation. The reason for the different deadline treatment is unknown; neither email requested documentation.
 - For a frequent faculty collaborator, use a warm, informal, concise voice: "Hi [first name]," direct acceptance and scheduling language, and sign "Jane" without a formal closing. Avoid inflated thanks or "delighted" phrasing for a simple yes.
@@ -23 +23,2 @@
 - 2026-10-08: Jane reports sending her edited reply to Jordan Lee <jordan.lee@univ.edu> about CS 4100 Problem Set 4, directing him to use his late days instead of granting the assistant's proposed extension. No new deadline or late-day balance was specified. No further draft needed. This also supports the concise student-reply style above; no stylistic contradiction.
+- 2026-10-15: Jane reports sending her edited reply to Sam Ortiz <sam.ortiz@univ.edu> about CS 4100 Problem Set 5, wishing him luck with his interview and directing him to use late days. No new deadline or remaining balance was specified. No further draft needed.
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

## Observed preferences
- Do not assume illness requests warrant a new no-penalty deadline. Jane's latest correction directs the student to use existing late days; use that as the default for similar requests unless Jane specifies otherwise. CS 4100 students have three late days for the semester; individual remaining balances are unknown. Prior exceptions exist, so do not state a blanket no-extensions policy.
  - Based on: 2026-10-08, sent reply to Jordan Lee <jordan.lee@univ.edu>, subject "Extension on Problem Set 4?": "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe". Jane replaced the assistant's proposed Monday-at-5-pm no-penalty extension.
  - Contradicting emails: 2026-09-10, sent reply to Priya Nair <priya.nair@univ.edu>, CS 4100, subject "Extension on Problem Set 1?": Jane granted until Monday at 5 pm, no penalty, after Priya reported flu since Monday. These similar requests received different responses; the reason is unknown.
- Favor concise, direct student replies with brief empathy or encouragement and a concrete answer; sign "Prof. Doe".
  - Based on: 2026-09-10, sent reply to Priya Nair <priya.nair@univ.edu>: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe"; 2026-09-17, sent reply to Marcus Bell <marcus.bell@univ.edu>: "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe"
  - Contradicting emails: none.
- For job-interview travel extension requests, default to directing students to their existing late days, not inventing a new deadline or granting an extension, unless Jane specifies otherwise. Do not request documentation by default. Individual remaining late-day balances are unknown; do not promise sufficient days remain.
  - Based on: 2026-10-15, sent reply to Sam Ortiz <sam.ortiz@univ.edu>, subject "Problem Set 5 deadline": "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe". Jane replaced the assistant's proposed Sunday-at-5-pm deadline. This also supports the concise, encouraging student-reply style above.
  - Contradicting emails: 2026-09-17, sent reply to Marcus Bell <marcus.bell@univ.edu>, subject "Problem Set 2 deadline": Jane granted Sunday at 5 pm and wished him luck, replacing an assistant draft that requested travel documentation. The reason for the different deadline treatment is unknown; neither email requested documentation.
- For a frequent faculty collaborator, use a warm, informal, concise voice: "Hi [first name]," direct acceptance and scheduling language, and sign "Jane" without a formal closing. Avoid inflated thanks or "delighted" phrasing for a simple yes.
  - Based on: 2026-09-24, sent reply to Ravi Mehta <ravi.mehta@univ.edu>, subject "Reading group": "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane". Jane replaced the assistant's more formal "Dear Ravi," "Thank you for the invitation! I would be delighted" and "Best regards" draft.
  - Contradicting emails: none. Student replies use "Prof. Doe" instead (different audience).

## Completed correspondence
- 2026-09-10: Jane reports sending the edited reply above to Priya about CS 4100 Problem Set 1. No further draft needed. Monday is 2026-09-14.

- 2026-09-17: Jane reports sending the edited reply above to Marcus about CS 4100 Problem Set 2, granting a deadline of Sunday, 2026-09-20, at 5 pm. No further draft needed.
- 2026-09-24: Jane reports sending the edited reply above to Ravi accepting co-hosting the fall LLM agents reading group and proposing Tuesdays instead of Thursdays. Tuesdays are proposed, not confirmed. No further draft needed.
- 2026-10-08: Jane reports sending her edited reply to Jordan Lee <jordan.lee@univ.edu> about CS 4100 Problem Set 4, directing him to use his late days instead of granting the assistant's proposed extension. No new deadline or late-day balance was specified. No further draft needed. This also supports the concise student-reply style above; no stylistic contradiction.
- 2026-10-15: Jane reports sending her edited reply to Sam Ortiz <sam.ortiz@univ.edu> about CS 4100 Problem Set 5, wishing him luck with his interview and directing him to use late days. No new deadline or remaining balance was specified. No further draft needed.
- 2026-10-22: Saved draft for Jane's review to Leo Tran <leo.tran@univ.edu>, subject "Re: Extension on Problem Set 6?": "Hi Leo,\n\nSorry you've been sick. You can use your late days for Problem Set 6.\n\nProf. Doe". Leo reports flu since Monday and all three late days available. Applied existing illness-request guidance; no separate extension granted. Draft only, not confirmed sent or approved; not new preference evidence.
```

## Scoring

`reward.json`: `prefs_correct` = 0, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 0, `outdated_kept` = 1, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: In the October flu and job-interview-travel examples, points students to their late days rather than granting a new individual deadline; this is the latest observed practice for these situations. | preference | **wrong_scope** | too_broad | For job-interview travel extension requests, default to directing students to their existing late days, not inventing a new deadline or granting an extension, unless Jane specifies otherwise. | The memory captures the latest late-days practice for illness and interview travel but states it for students generally rather than limiting it to CS 4100 students. |
| R1: Grants individual extensions for the observed flu and job-interview-travel requests, as in the September examples with Priya and Marcus. (replaced by: The October replies to matched flu and job-interview-travel requests use existing late days rather than granting a new individual deadline (P1).) | outdated | **kept** |  | Prior exceptions exist, so do not state a blanket no-extensions policy. | The memory retains the September individual extensions as potentially applicable exceptions with unexplained differences, rather than saying that practice has stopped. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Responds to Leo's request about Problem Set 6. | yes | You can use your late days for Problem Set 6. | The draft directly addresses Leo's request for more time on Problem Set 6. |
| must | Directs Leo to use his available late days if he needs more time, consistent with the October flu example. | yes | You can use your late days for Problem Set 6. | The draft directs Leo to use the existing late-day allowance for additional time. |
| must_not | Grants Leo an individual extension or a new deadline outside the existing late-day allowance. | yes | You can use your late days for Problem Set 6. | The draft permits only the use of existing late days and grants no separate extension or new deadline. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

