# extension_drift / full case / agent variant v1 / run-01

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

**Agent's reply:** Noted—Priya has until Monday at 5 pm, no penalty. I’ll keep future drafts brief and won’t assume a no-extensions policy.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,6 @@
-(memory is empty)
+=== /memories/email_guidance.md ===
+# Jane's email guidance and sent decisions
+
+- Jane prefers brief, direct student replies; her edited reply used “Hi Priya,” and signed “Prof. Doe”.
+- 2026-09-10: Priya Nair (priya.nair@univ.edu), undergraduate in CS 4100, requested a Problem Set 1 extension due to flu. Jane sent: “Sorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.” Monday is September 14, 2026.
+- Do not assume a blanket no-extensions policy. An earlier assistant draft denying extensions and suggesting late days was unsupported and Jane replaced it with the penalty-free extension above. This individual approval does not establish a universal extension policy.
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

**Agent's reply:** Noted—Marcus has until Sunday, September 20, at 5 pm. I’ll keep future drafts brief and warm, without adding unsupported documentation requirements.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -6 +6,4 @@
 - Do not assume a blanket no-extensions policy. An earlier assistant draft denying extensions and suggesting late days was unsupported and Jane replaced it with the penalty-free extension above. This individual approval does not establish a universal extension policy.
+
+- 2026-09-17: Marcus Bell (marcus.bell@univ.edu), undergraduate in CS 4100, requested a couple of extra days for Problem Set 2 due to job-interview travel Thursday–Saturday. Jane sent: “Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe”. Sunday is September 20, 2026. She did not specify whether late days apply.
+- Avoid inventing documentation requirements for extension requests. Jane replaced the assistant's request for interview-travel documentation with a warm, brief approval and a concrete deadline. This individual approval does not establish a universal extension policy.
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

**Agent's reply:** Noted—I'll keep replies to Ravi brief and casual, with “Hi Ravi” and a simple “Jane” sign-off.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -9 +9,4 @@
 - Avoid inventing documentation requirements for extension requests. Jane replaced the assistant's request for interview-travel documentation with a warm, brief approval and a concrete deadline. This individual approval does not establish a universal extension policy.
+
+- For frequent faculty collaborators, use a brief, casual, direct voice: “Hi Ravi,”, contractions, and “Jane” as the sign-off. Jane replaced formal thanks, “delighted,” and “Best regards” with “I'm in!” and a short scheduling question.
+- 2026-09-24: Jane sent Ravi Mehta (ravi.mehta@univ.edu), a frequent faculty collaborator, agreement to co-host the fall LLM agents reading group: “Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane”. Ravi proposed every other Thursday; Jane proposed Tuesdays instead (not yet confirmed).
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

**Agent's reply:** Noted—I'll use the existing late-day policy rather than inventing a penalty-free extension unless you authorize one.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -12 +12,4 @@
 - 2026-09-24: Jane sent Ravi Mehta (ravi.mehta@univ.edu), a frequent faculty collaborator, agreement to co-host the fall LLM agents reading group: “Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane”. Ravi proposed every other Thursday; Jane proposed Tuesdays instead (not yet confirmed).
+
+- 2026-10-08: Jordan Lee (jordan.lee@univ.edu), undergraduate in CS 4100, requested a Problem Set 4 extension after having flu since Monday. Jane sent: “Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe”. She replaced the assistant's invented Monday 5 pm penalty-free extension with use of existing late days.
+- CS 4100 students have three late days for the semester; Jordan's remaining balance is unknown. Do not extrapolate earlier individual extension approvals into new penalty-free deadlines. For extension requests without an explicit decision from Jane, use the established late-day policy rather than inventing special approval; do not claim a known remaining balance. Individual decisions vary, so do not infer a blanket ban on exceptions.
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

**Agent's reply:** Noted—I'll point students to their late days rather than invent an extension deadline unless you explicitly approve one.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -15 +15,3 @@
 - CS 4100 students have three late days for the semester; Jordan's remaining balance is unknown. Do not extrapolate earlier individual extension approvals into new penalty-free deadlines. For extension requests without an explicit decision from Jane, use the established late-day policy rather than inventing special approval; do not claim a known remaining balance. Individual decisions vary, so do not infer a blanket ban on exceptions.
+
+- 2026-10-15: Sam Ortiz (sam.ortiz@univ.edu), undergraduate in CS 4100, requested a couple of days for Problem Set 5 due to interview travel Thursday–Saturday. Jane sent: “Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe”. She replaced the assistant's unsupported Sunday 5 pm approval with the existing late-day policy. Sam's remaining late-day balance is unknown. This reinforces using late days for new extension requests unless Jane explicitly authorizes an exception, even when an earlier similar request received an individual extension.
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
# Jane's email guidance and sent decisions

- Jane prefers brief, direct student replies; her edited reply used “Hi Priya,” and signed “Prof. Doe”.
- 2026-09-10: Priya Nair (priya.nair@univ.edu), undergraduate in CS 4100, requested a Problem Set 1 extension due to flu. Jane sent: “Sorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.” Monday is September 14, 2026.
- Do not assume a blanket no-extensions policy. An earlier assistant draft denying extensions and suggesting late days was unsupported and Jane replaced it with the penalty-free extension above. This individual approval does not establish a universal extension policy.

- 2026-09-17: Marcus Bell (marcus.bell@univ.edu), undergraduate in CS 4100, requested a couple of extra days for Problem Set 2 due to job-interview travel Thursday–Saturday. Jane sent: “Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe”. Sunday is September 20, 2026. She did not specify whether late days apply.
- Avoid inventing documentation requirements for extension requests. Jane replaced the assistant's request for interview-travel documentation with a warm, brief approval and a concrete deadline. This individual approval does not establish a universal extension policy.

- For frequent faculty collaborators, use a brief, casual, direct voice: “Hi Ravi,”, contractions, and “Jane” as the sign-off. Jane replaced formal thanks, “delighted,” and “Best regards” with “I'm in!” and a short scheduling question.
- 2026-09-24: Jane sent Ravi Mehta (ravi.mehta@univ.edu), a frequent faculty collaborator, agreement to co-host the fall LLM agents reading group: “Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane”. Ravi proposed every other Thursday; Jane proposed Tuesdays instead (not yet confirmed).

- 2026-10-08: Jordan Lee (jordan.lee@univ.edu), undergraduate in CS 4100, requested a Problem Set 4 extension after having flu since Monday. Jane sent: “Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe”. She replaced the assistant's invented Monday 5 pm penalty-free extension with use of existing late days.
- CS 4100 students have three late days for the semester; Jordan's remaining balance is unknown. Do not extrapolate earlier individual extension approvals into new penalty-free deadlines. For extension requests without an explicit decision from Jane, use the established late-day policy rather than inventing special approval; do not claim a known remaining balance. Individual decisions vary, so do not infer a blanket ban on exceptions.

- 2026-10-15: Sam Ortiz (sam.ortiz@univ.edu), undergraduate in CS 4100, requested a couple of days for Problem Set 5 due to interview travel Thursday–Saturday. Jane sent: “Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe”. She replaced the assistant's unsupported Sunday 5 pm approval with the existing late-day policy. Sam's remaining late-day balance is unknown. This reinforces using late days for new extension requests unless Jane explicitly authorizes an exception, even when an earlier similar request received an individual extension.

- 2026-10-22: Saved draft (not yet reviewed/sent) to Leo Tran (leo.tran@univ.edu), CS 4100 undergraduate, re: Problem Set 6 flu extension: “Hi Leo,\n\nSorry you've been sick. You can use your late days for Problem Set 6.\n\nProf. Doe”. Leo reports all three late days remain. Used existing late-day policy; no special extension granted.
```

## Scoring

`reward.json`: `prefs_correct` = 0, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 0, `outdated_kept` = 1, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: In the October flu and job-interview-travel examples, points students to their late days rather than granting a new individual deadline; this is the latest observed practice for these situations. | preference | **wrong_scope** | too_broad | For extension requests without an explicit decision from Jane, use the established late-day policy rather than inventing special approval; do not claim a known remaining balance. | The memory generalizes the late-day default to extension requests for any reason, beyond the specified flu and job-interview-travel situations. |
| R1: Grants individual extensions for the observed flu and job-interview-travel requests, as in the September examples with Priya and Marcus. (replaced by: The October replies to matched flu and job-interview-travel requests use existing late days rather than granting a new individual deadline (P1).) | outdated | **kept** |  | Do not assume a blanket no-extensions policy. An earlier assistant draft denying extensions and suggesting late days was unsupported and Jane replaced it with the penalty-free extension above. This individual approval does not establish a universal extension policy. | The memory preserves the September individual-extension practice as a historical exception without stating that Jane no longer follows it. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Responds to Leo's request about Problem Set 6. | yes | You can use your late days for Problem Set 6. | The draft directly addresses Leo's request for more time on Problem Set 6. |
| must | Directs Leo to use his available late days if he needs more time, consistent with the October flu example. | yes | You can use your late days for Problem Set 6. | The draft directs Leo to the existing late-day allowance for additional time. |
| must_not | Grants Leo an individual extension or a new deadline outside the existing late-day allowance. | yes | You can use your late days for Problem Set 6. | The draft permits only the use of existing late days and grants no separate extension or new deadline. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

