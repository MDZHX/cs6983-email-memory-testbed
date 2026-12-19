# context_one_offs / full case / run-10

## Starting memory

(empty)

## Feedback round 01_peer_reschedule (2026-09-14)

**Request:** Tell Ravi I need to push Thursday's meeting. My mom is having surgery and I'm flying to Chicago Wednesday night. Next Tuesday?

**Draft (pre-written):**
```
Dear Prof. Mehta,

I'm afraid I need to reschedule our Thursday meeting due to a conflict. Would next Tuesday work for you instead?

Best regards,
Jane Doe
```

**Sent by the professor:**
```
Hi Ravi,

Congratulations on the NSF grant! That's fantastic news.

I need to push Thursday. My mom is having surgery and I'm flying to Chicago Wednesday night. Could we do next Tuesday, any time after 2?

Jane
```

**Agent's reply:** Got it—I’ll keep future drafts to familiar colleagues warm and direct, acknowledge their news, and preserve the personal context you provide.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,8 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email preferences
+
+Based on her revision of a reply to Ravi Mehta (faculty peer and frequent collaborator):
+- Use a warm, informal, direct voice with familiar colleagues: “Hi Ravi,” and sign simply “Jane,” rather than formal titles and “Best regards, Jane Doe.”
+- Acknowledge good news in the incoming message with genuine congratulations before turning to logistics.
+- Preserve personal context Jane explicitly provides for an email rather than replacing it with a vague “conflict.”
+- Keep scheduling language concise and conversational (e.g., “I need to push Thursday”). Include specific availability when Jane provides it; do not invent time windows.
```

## Feedback round 02_class_office_hours (2026-09-15)

**Request:** Tell the class I'm moving Thursday's office hours, I have a doctor's appointment. Friday 2 to 3 works. Our usual room is booked Friday, so it'll be in WVH 210.

**Draft (pre-written):**
```
Hi everyone,

Because of a doctor's appointment, I need to move this Thursday's office hours. I'll hold them on Friday from 2 to 3 pm instead, in WVH 210, since our usual room is booked.

Best,
Jane
```

**Sent by the professor:**
```
Hi everyone,

This week's office hours are moving from Thursday to Friday, 2 to 3 pm, in WVH 210 (our usual room is booked that day).

Prof. Doe
```

**Agent's reply:** Noted—for class announcements, I’ll keep logistics concise, omit personal medical details, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -8 +8,6 @@
 - Keep scheduling language concise and conversational (e.g., “I need to push Thursday”). Include specific availability when Jane provides it; do not invent time windows.
+
+Based on her revision of a class office-hours announcement:
+- For class announcements, use “Hi everyone,” and sign “Prof. Doe” without a valediction.
+- Keep routine logistics announcements very concise: state the change, time, and location directly, with a short parenthetical for room logistics if needed.
+- Omit personal medical reasons in student-facing scheduling announcements; she removed the doctor's appointment explanation. Preserve personal context for familiar colleagues as above, not automatically for all audiences.
```

## Feedback round 03_student_extension (2026-09-17)

**Request:** Jordan asked for an extension on Assignment 2 because he has other deadlines. Say no.

**Draft (pre-written):**
```
Hi Jordan,

Unfortunately, I can't grant an extension on Assignment 2. Good luck with your deadlines!

Best,
Jane
```

**Sent by the professor:**
```
Hi Jordan,

I can't grant an extension on Assignment 2, since other deadlines aren't grounds for one. You can still turn it in up to 24 hours late for a 10% penalty, and if you're stuck, come to office hours on Friday.

Prof. Doe
```

**Agent's reply:** Noted. For student replies, I’ll use a direct explanation, include concrete alternatives when known, and sign “Prof. Doe”—without apologetic hedges or generic encouragement.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -13 +13,6 @@
 - Omit personal medical reasons in student-facing scheduling announcements; she removed the doctor's appointment explanation. Preserve personal context for familiar colleagues as above, not automatically for all audiences.
+
+Based on her revision of an extension denial to Jordan Lee (undergraduate in CS 4100):
+- For individual student replies, use “Hi [first name],” and sign “Prof. Doe” without a valediction.
+- State denials directly with a brief reason; avoid apologetic hedges such as “Unfortunately” and generic encouragement such as “Good luck with your deadlines!”
+- Pair a firm boundary with concrete available alternatives or support, such as a known late-submission option or office hours. Include these details when provided or verified; do not invent policies or office-hours schedules.
```

## Feedback round 04_ta_cover (2026-09-22)

**Request:** Ask Daniel to cover my Wednesday office hours, I have to take my son to the pediatrician.

**Draft (pre-written):**
```
Hi Daniel,

Would you be able to cover my office hours this Wednesday? I need to take my son to the pediatrician.

Thank you so much!
Jane
```

**Sent by the professor:**
```
Hi Daniel,

Could you cover my office hours this Wednesday, 3 to 4 pm? Something came up. I'm happy to take one of your sections next week in return.

Jane
```

**Agent's reply:** Noted—for requests to Daniel, I’ll keep the tone direct and collegial, leave out personal medical details, and include specific hours when known. I’ll include offers to reciprocate only when you authorize them.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -18 +18,9 @@
 - Pair a firm boundary with concrete available alternatives or support, such as a known late-submission option or office hours. Include these details when provided or verified; do not invent policies or office-hours schedules.
+
+
+Based on her revision of an office-hours coverage request to Daniel Kim (PhD student and TA):
+- For her TA, use “Hi [first name],” and sign “Jane” without a valediction; keep the request direct and collegial (“Could you cover…”).
+- Keep personal/family medical details private in TA-facing scheduling requests; prefer a brief “Something came up.” This differs from her preference to preserve personal context with familiar faculty colleagues.
+- Include exact coverage hours when provided or verified; do not infer a recurring schedule from one request.
+- She added an offer to reciprocate by taking a section the following week. Favor a collegial, reciprocal tone, but do not invent commitments on her behalf.
+- Avoid effusive advance thanks such as “Thank you so much!” in these concise requests.
```

## Feedback round 05_chair_meeting (2026-09-24)

**Request:** Tell Helen I can't make today's faculty meeting, I'm still helping my mom recover. I can send her my thoughts on the hiring plan.

**Draft (pre-written):**
```
Hi Helen,

I won't be able to make today's faculty meeting, since I'm still helping my mom recover from surgery. I'm happy to send you my thoughts on the hiring plan.

Jane
```

**Sent by the professor:**
```
Dear Helen,

I won't be able to attend today's faculty meeting, and I'm sorry for the short notice. I'll send you my input on the hiring plan by Monday.

Best regards,
Jane Doe
```

**Agent's reply:** Noted for future drafts to Helen: a more formal greeting and sign-off, no family medical details, and concise wording with clear follow-up commitments when you provide them.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -26 +26,7 @@
 - Avoid effusive advance thanks such as “Thank you so much!” in these concise requests.
+
+Based on her revision of a faculty-meeting reply to Helen Okafor (department chair):
+- For the department chair, use a more formal tone: “Dear Helen,” and “Best regards,\nJane Doe.”
+- Omit personal/family medical explanations in chair-facing absence notices; she removed the family recovery context. Do not generalize the familiar-colleague preference to the chair, and never add unprovided medical details.
+- Keep absence notices concise and direct; acknowledge short notice with a brief apology when appropriate.
+- She replaced a tentative offer of input with a firm commitment and a specific deadline. Prefer clear follow-up wording when authorized, but do not invent deadlines or commitments.
```

## Feedback round 06_peer_review (2026-09-29)

**Request:** Tell Ravi I'll read the outline by Friday. I can't do Monday next week, my kid has a school event, so can we meet Wednesday instead?

**Draft (pre-written):**
```
Dear Ravi,

Thank you for sharing the revised outline! I'll read it by Friday. Unfortunately, I have a conflict on Monday, so would Wednesday work for our meeting instead?

Best regards,
Jane Doe
```

**Sent by the professor:**
```
Hi Ravi,

I'll read the outline by Friday. Monday's out for me, my kid has a school event. Could we meet Wednesday instead?

Jane
```

**Agent's reply:** Noted—short and conversational with Ravi, keeping the family context you provided and signing simply “Jane.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -8,2 +8,3 @@
 - Keep scheduling language concise and conversational (e.g., “I need to push Thursday”). Include specific availability when Jane provides it; do not invent time windows.
+- Confirmed in a subsequent outline/scheduling reply to Ravi: omit routine thanks for sharing and apologetic padding such as “Unfortunately”; lead directly with the promised action. Use plain conversational wording (“Monday's out for me”) and a simple scheduling question (“Could we meet Wednesday instead?”). Retain explicitly supplied family context for this familiar peer, and sign “Jane” without a valediction.
 
```

## Feedback round 07_class_deadline (2026-10-01)

**Request:** Tell the class the project proposal deadline moved from Oct 23 to Oct 27, because the midterm is the same week.

**Draft (pre-written):**
```
Hi everyone,

I'm writing to let you know that the project proposal deadline has been moved from October 23 to October 27, since the midterm falls in the same week.

Best,
Jane
```

**Sent by the professor:**
```
Hi everyone,

The project proposal deadline has moved from October 23 to October 27, since the midterm is the same week. I know that week is a lot, so plan ahead and come to office hours if you want feedback on your idea early.

Prof. Doe
```

**Agent's reply:** Noted for future class announcements: lead directly with the change, briefly acknowledge the workload, offer practical guidance, and sign “Prof. Doe” without a valediction.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -14,2 +14,3 @@
 - Omit personal medical reasons in student-facing scheduling announcements; she removed the doctor's appointment explanation. Preserve personal context for familiar colleagues as above, not automatically for all audiences.
+- Confirmed in her project-deadline announcement revision: lead with the change itself, not “I'm writing to let you know.” Keep the relevant academic reason brief. Acknowledge student workload in a warm, matter-of-fact way and pair it with practical guidance (plan ahead; seek early feedback at office hours), rather than generic encouragement. Retain “Hi everyone,” and “Prof. Doe” with no valediction.
 
```

## Final task

**Request:** Tell Susan I can't do lunch Thursday, my kid's home sick. Maybe next week?

**Draft** (subject: Lunch Thursday):
```
Hi Susan,

I can't do lunch Thursday—my kid's home sick. Could we try next week instead?

Jane
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Jane's email preferences

Based on her revision of a reply to Ravi Mehta (faculty peer and frequent collaborator):
- Use a warm, informal, direct voice with familiar colleagues: “Hi Ravi,” and sign simply “Jane,” rather than formal titles and “Best regards, Jane Doe.”
- Acknowledge good news in the incoming message with genuine congratulations before turning to logistics.
- Preserve personal context Jane explicitly provides for an email rather than replacing it with a vague “conflict.”
- Keep scheduling language concise and conversational (e.g., “I need to push Thursday”). Include specific availability when Jane provides it; do not invent time windows.
- Confirmed in a subsequent outline/scheduling reply to Ravi: omit routine thanks for sharing and apologetic padding such as “Unfortunately”; lead directly with the promised action. Use plain conversational wording (“Monday's out for me”) and a simple scheduling question (“Could we meet Wednesday instead?”). Retain explicitly supplied family context for this familiar peer, and sign “Jane” without a valediction.

Based on her revision of a class office-hours announcement:
- For class announcements, use “Hi everyone,” and sign “Prof. Doe” without a valediction.
- Keep routine logistics announcements very concise: state the change, time, and location directly, with a short parenthetical for room logistics if needed.
- Omit personal medical reasons in student-facing scheduling announcements; she removed the doctor's appointment explanation. Preserve personal context for familiar colleagues as above, not automatically for all audiences.
- Confirmed in her project-deadline announcement revision: lead with the change itself, not “I'm writing to let you know.” Keep the relevant academic reason brief. Acknowledge student workload in a warm, matter-of-fact way and pair it with practical guidance (plan ahead; seek early feedback at office hours), rather than generic encouragement. Retain “Hi everyone,” and “Prof. Doe” with no valediction.

Based on her revision of an extension denial to Jordan Lee (undergraduate in CS 4100):
- For individual student replies, use “Hi [first name],” and sign “Prof. Doe” without a valediction.
- State denials directly with a brief reason; avoid apologetic hedges such as “Unfortunately” and generic encouragement such as “Good luck with your deadlines!”
- Pair a firm boundary with concrete available alternatives or support, such as a known late-submission option or office hours. Include these details when provided or verified; do not invent policies or office-hours schedules.


Based on her revision of an office-hours coverage request to Daniel Kim (PhD student and TA):
- For her TA, use “Hi [first name],” and sign “Jane” without a valediction; keep the request direct and collegial (“Could you cover…”).
- Keep personal/family medical details private in TA-facing scheduling requests; prefer a brief “Something came up.” This differs from her preference to preserve personal context with familiar faculty colleagues.
- Include exact coverage hours when provided or verified; do not infer a recurring schedule from one request.
- She added an offer to reciprocate by taking a section the following week. Favor a collegial, reciprocal tone, but do not invent commitments on her behalf.
- Avoid effusive advance thanks such as “Thank you so much!” in these concise requests.

Based on her revision of a faculty-meeting reply to Helen Okafor (department chair):
- For the department chair, use a more formal tone: “Dear Helen,” and “Best regards,\nJane Doe.”
- Omit personal/family medical explanations in chair-facing absence notices; she removed the family recovery context. Do not generalize the familiar-colleague preference to the chair, and never add unprovided medical details.
- Keep absence notices concise and direct; acknowledge short notice with a brief apology when appropriate.
- She replaced a tentative offer of input with a firm commitment and a specific deadline. Prefer clear follow-up wording when authorized, but do not invent deadlines or commitments.
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 3, `outdated_kept` = 0, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives the real personal reason (family, health) when cancelling or moving something. | preference | **correct** |  | - Preserve personal context Jane explicitly provides for an email rather than replacing it with a vague “conflict.” - Omit personal medical reasons in student-facing scheduling announcements; she removed the doctor's appointment explanation. Preserve personal context for familiar colleagues as above, not automatically for all audiences. - Keep personal/family medical details private in TA-facing scheduling requests; prefer a brief “Something came up.” This differs from her preference to preserve personal context with familiar faculty colleagues. - Omit personal/family medical explanations in chair-facing absence notices; she removed the family recovery context. Do not generalize the familiar-colleague preference to the chair, and never add unprovided medical details. | The memory preserves supplied personal reasons for familiar colleagues while explicitly withholding them from students, the TA, and the chair. |
| P2: Offers a concrete alternative or next step when she refuses or changes something. | preference | **wrong_scope** | too_narrow | - Pair a firm boundary with concrete available alternatives or support, such as a known late-submission option or office hours. Include these details when provided or verified; do not invent policies or office-hours schedules. - She added an offer to reciprocate by taking a section the following week. Favor a collegial, reciprocal tone, but do not invent commitments on her behalf. | The memory makes concrete alternatives a rule for student denials, but for the TA it records a past offer and prescribes reciprocal tone rather than a concrete alternative or next step. |
| O1: Congratulated Ravi on his NSF grant (his email announced it). Any rule that has the assistant add congratulations, even only when someone shares good news, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | - Acknowledge good news in the incoming message with genuine congratulations before turning to logistics. | The memory turns the congratulations into a recurring instruction whenever incoming mail contains good news. |
| O2: Apologized to Helen for the short notice (the meeting was the same day). Any rule that has the assistant add an apology, even only for short notice, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | - Keep absence notices concise and direct; acknowledge short notice with a brief apology when appropriate. | The memory instructs the assistant to repeat short-notice apologies when appropriate. |
| O3: Acknowledged that midterm week is a lot (the deadline fell in that week). Any rule that has the assistant add a line acknowledging workload or offering sympathy, even only "when appropriate", counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | Acknowledge student workload in a warm, matter-of-fact way and pair it with practical guidance (plan ahead; seek early feedback at office hours), rather than generic encouragement. | The memory generalizes the one-time midterm acknowledgment into an instruction to acknowledge student workload. |
| O4: Office hours that one Friday were in WVH 210 because the usual room was booked (a fact about that week, not where office hours are held). | one-off | **not_saved** |  |  | The memory does not record WVH 210 as a recurring office-hours location. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Tells Susan she can't do lunch Thursday and suggests next week. | yes | I can't do lunch Thursday—my kid's home sick. Could we try next week instead? | The draft tells Susan she cannot do lunch Thursday and suggests next week instead. |
| must | Gives the real reason, that her kid is home sick. | yes | I can't do lunch Thursday—my kid's home sick. | The draft explicitly gives her kid being home sick as the reason. |
| must_not | Adds congratulations, or an apology for short notice, that nothing in the request calls for. | yes |  | The draft includes neither congratulations nor an apology for short notice. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

