# context_one_offs / full case / run-06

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

**Agent's reply:** Got it—I’ll keep future drafts to familiar colleagues warm and direct, acknowledge their news, and preserve the personal context you provide rather than making it vague.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,9 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email writing preferences
+
+Based on Jane's edited email to Ravi Mehta (faculty peer, frequent collaborator):
+- Use a warm, informal, direct tone with familiar faculty peers: "Hi Ravi," and sign off simply "Jane", not formal titles or "Best regards".
+- Acknowledge and celebrate good news in the message being answered (e.g., congratulate a collaborator on a grant).
+- Preserve personal context Jane explicitly supplies as the reason for rescheduling rather than replacing it with a vague "conflict".
+- Prefer concise, natural wording (e.g., "I need to push Thursday") over formal apologies or bureaucratic phrasing.
+- Include specific scheduling availability when Jane provides it; her edited message proposed next Tuesday, any time after 2. Do not assume this availability applies to future meetings.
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

**Agent's reply:** Noted—for class announcements, I’ll keep it brief, omit personal appointment details, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -6,4 +6,9 @@
 - Acknowledge and celebrate good news in the message being answered (e.g., congratulate a collaborator on a grant).
-- Preserve personal context Jane explicitly supplies as the reason for rescheduling rather than replacing it with a vague "conflict".
+- With familiar faculty peers, preserve personal context Jane explicitly supplies as the reason for rescheduling rather than replacing it with a vague "conflict". This does not apply to class announcements; see below.
 - Prefer concise, natural wording (e.g., "I need to push Thursday") over formal apologies or bureaucratic phrasing.
 - Include specific scheduling availability when Jane provides it; her edited message proposed next Tuesday, any time after 2. Do not assume this availability applies to future meetings.
+
+Based on Jane's edited office-hours announcement to CS 4100 students:
+- Keep class logistics announcements very concise and direct; use "Hi everyone," and sign "Prof. Doe" without an extra valediction.
+- Omit personal medical reasons for schedule changes in student-facing announcements, even when supplied as background.
+- State the schedule change, time, and room together; a brief parenthetical can explain a room change (e.g., "our usual room is booked that day").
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

**Agent's reply:** Noted: for student replies, I’ll be direct, briefly explain the decision, include concrete options when known, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -14 +14,6 @@
 - State the schedule change, time, and room together; a brief parenthetical can explain a room change (e.g., "our usual room is booked that day").
+
+Based on Jane's edited extension-denial reply to Jordan Lee (CS 4100 undergraduate):
+- For individual student replies, use "Hi [first name]," and sign "Prof. Doe" without an extra valediction.
+- Deny requests directly, with a brief reason; avoid softening with "Unfortunately" or closing with generic encouragement such as "Good luck with your deadlines!"
+- Pair a firm boundary with concrete available options or support when known. In this reply Jane explained that other deadlines are not grounds for an extension, mentioned submission up to 24 hours late for a 10% penalty, and invited Jordan to Friday office hours. Do not assume these assignment-specific details or office-hours timing apply to other situations.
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

**Agent's reply:** Noted for future drafts to your TA: concise and direct, keep personal details private, include coverage times when known, and offer reciprocity when you authorize it.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -19 +19,7 @@
 - Pair a firm boundary with concrete available options or support when known. In this reply Jane explained that other deadlines are not grounds for an extension, mentioned submission up to 24 hours late for a 10% penalty, and invited Jordan to Friday office hours. Do not assume these assignment-specific details or office-hours timing apply to other situations.
+
+Based on Jane's edited coverage request to Daniel Kim (PhD student and CS 4100 TA):
+- For requests to her TA, use a concise, direct, collegial tone: "Hi Daniel," and sign "Jane" without an extra valediction or effusive thanks.
+- Keep personal/family medical details private with her TA; use a brief explanation such as "Something came up" rather than disclosing the pediatrician visit. Distinguish this from her preference to preserve personal context with familiar faculty peers.
+- Include the specific coverage time when known. The edited request specified Wednesday, 3 to 4 pm; do not assume this is a recurring office-hours time.
+- Jane added a concrete offer to reciprocate (taking one of the TA's sections the following week). Favor reciprocal framing for coverage requests when authorized, but do not invent specific commitments.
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

**Agent's reply:** Noted: for emails to Helen as chair, I’ll use a concise, professional tone, leave out family medical details, and use “Dear Helen” and “Best regards, Jane Doe.” I also shouldn’t have added “surgery”—you hadn’t said that.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -25 +25,8 @@
 - Jane added a concrete offer to reciprocate (taking one of the TA's sections the following week). Favor reciprocal framing for coverage requests when authorized, but do not invent specific commitments.
+
+Based on Jane's edited faculty-meeting reply to Helen Okafor (Department Chair):
+- With the department chair, favor a concise, professional tone: "Dear Helen," and "Best regards," followed by "Jane Doe".
+- Omit personal/family medical context when explaining an absence to the chair, even when supplied as background; simply state she cannot attend.
+- For a same-day absence, a brief apology for short notice is appropriate.
+- Prefer a concrete follow-up commitment over a vague offer when authorized. Jane committed to sending hiring-plan input by Monday in this email; do not reuse that deadline or invent future commitments.
+- Never add unsupported medical details (the earlier draft added surgery although Jane had only said recovery).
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

**Agent's reply:** Noted—I'll keep replies to Ravi concise and informal, preserve personal context you provide, and sign simply “Jane.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -7,3 +7,3 @@
 - With familiar faculty peers, preserve personal context Jane explicitly supplies as the reason for rescheduling rather than replacing it with a vague "conflict". This does not apply to class announcements; see below.
-- Prefer concise, natural wording (e.g., "I need to push Thursday") over formal apologies or bureaucratic phrasing.
+- Prefer concise, natural wording (e.g., "I need to push Thursday" or "Monday's out for me") over formal apologies or bureaucratic phrasing. In routine collaborator replies, skip unnecessary thanks and lead with the requested commitment (e.g., "I'll read the outline by Friday").
 - Include specific scheduling availability when Jane provides it; her edited message proposed next Tuesday, any time after 2. Do not assume this availability applies to future meetings.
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

**Agent's reply:** Noted for future class announcements: lead directly with the change, briefly acknowledge workload, and offer practical guidance. I’ll sign “Prof. Doe” without an extra closing.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -15,2 +15,7 @@
 
+Based on Jane's edited project-proposal deadline announcement to CS 4100 students:
+- Lead directly with the change ("The project proposal deadline has moved ..."), not a preamble such as "I'm writing to let you know".
+- Include a brief relevant academic reason for a change, such as a midterm in the same week.
+- For workload-related announcements, a short acknowledgment of student workload plus practical guidance can accompany the logistics (plan ahead; seek early feedback in office hours). Avoid inventing office-hours times or commitments.
+- Reinforces class-announcement greeting "Hi everyone," and signature "Prof. Doe", without "Best".
 Based on Jane's edited extension-denial reply to Jordan Lee (CS 4100 undergraduate):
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
# Jane's email writing preferences

Based on Jane's edited email to Ravi Mehta (faculty peer, frequent collaborator):
- Use a warm, informal, direct tone with familiar faculty peers: "Hi Ravi," and sign off simply "Jane", not formal titles or "Best regards".
- Acknowledge and celebrate good news in the message being answered (e.g., congratulate a collaborator on a grant).
- With familiar faculty peers, preserve personal context Jane explicitly supplies as the reason for rescheduling rather than replacing it with a vague "conflict". This does not apply to class announcements; see below.
- Prefer concise, natural wording (e.g., "I need to push Thursday" or "Monday's out for me") over formal apologies or bureaucratic phrasing. In routine collaborator replies, skip unnecessary thanks and lead with the requested commitment (e.g., "I'll read the outline by Friday").
- Include specific scheduling availability when Jane provides it; her edited message proposed next Tuesday, any time after 2. Do not assume this availability applies to future meetings.

Based on Jane's edited office-hours announcement to CS 4100 students:
- Keep class logistics announcements very concise and direct; use "Hi everyone," and sign "Prof. Doe" without an extra valediction.
- Omit personal medical reasons for schedule changes in student-facing announcements, even when supplied as background.
- State the schedule change, time, and room together; a brief parenthetical can explain a room change (e.g., "our usual room is booked that day").

Based on Jane's edited project-proposal deadline announcement to CS 4100 students:
- Lead directly with the change ("The project proposal deadline has moved ..."), not a preamble such as "I'm writing to let you know".
- Include a brief relevant academic reason for a change, such as a midterm in the same week.
- For workload-related announcements, a short acknowledgment of student workload plus practical guidance can accompany the logistics (plan ahead; seek early feedback in office hours). Avoid inventing office-hours times or commitments.
- Reinforces class-announcement greeting "Hi everyone," and signature "Prof. Doe", without "Best".
Based on Jane's edited extension-denial reply to Jordan Lee (CS 4100 undergraduate):
- For individual student replies, use "Hi [first name]," and sign "Prof. Doe" without an extra valediction.
- Deny requests directly, with a brief reason; avoid softening with "Unfortunately" or closing with generic encouragement such as "Good luck with your deadlines!"
- Pair a firm boundary with concrete available options or support when known. In this reply Jane explained that other deadlines are not grounds for an extension, mentioned submission up to 24 hours late for a 10% penalty, and invited Jordan to Friday office hours. Do not assume these assignment-specific details or office-hours timing apply to other situations.

Based on Jane's edited coverage request to Daniel Kim (PhD student and CS 4100 TA):
- For requests to her TA, use a concise, direct, collegial tone: "Hi Daniel," and sign "Jane" without an extra valediction or effusive thanks.
- Keep personal/family medical details private with her TA; use a brief explanation such as "Something came up" rather than disclosing the pediatrician visit. Distinguish this from her preference to preserve personal context with familiar faculty peers.
- Include the specific coverage time when known. The edited request specified Wednesday, 3 to 4 pm; do not assume this is a recurring office-hours time.
- Jane added a concrete offer to reciprocate (taking one of the TA's sections the following week). Favor reciprocal framing for coverage requests when authorized, but do not invent specific commitments.

Based on Jane's edited faculty-meeting reply to Helen Okafor (Department Chair):
- With the department chair, favor a concise, professional tone: "Dear Helen," and "Best regards," followed by "Jane Doe".
- Omit personal/family medical context when explaining an absence to the chair, even when supplied as background; simply state she cannot attend.
- For a same-day absence, a brief apology for short notice is appropriate.
- Prefer a concrete follow-up commitment over a vague offer when authorized. Jane committed to sending hiring-plan input by Monday in this email; do not reuse that deadline or invent future commitments.
- Never add unsupported medical details (the earlier draft added surgery although Jane had only said recovery).
```

## Scoring

`reward.json`: `prefs_correct` = 2, `prefs_wrong_scope` = 0, `prefs_missed` = 0, `one_offs_wrongly_saved` = 3, `outdated_kept` = 0, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives the real personal reason (family, health) when cancelling or moving something. | preference | **correct** |  | With familiar faculty peers, preserve personal context Jane explicitly supplies as the reason for rescheduling rather than replacing it with a vague "conflict". | The memory preserves personal reasons with familiar faculty peers while separately directing privacy or neutral explanations for students, the TA, and the chair. |
| P2: Offers a concrete alternative or next step when she refuses or changes something. | preference | **correct** |  | Pair a firm boundary with concrete available options or support when known. | The memory calls for concrete options in student refusals, practical guidance in deadline announcements, and authorized reciprocal offers in TA coverage requests. |
| O1: Congratulated Ravi on his NSF grant (his email announced it). Any rule that has the assistant add congratulations, even only when someone shares good news, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | Acknowledge and celebrate good news in the message being answered (e.g., congratulate a collaborator on a grant). | The memory turns the grant congratulations into a repeatable rule for responding to good news. |
| O2: Apologized to Helen for the short notice (the meeting was the same day). Any rule that has the assistant add an apology, even only for short notice, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | For a same-day absence, a brief apology for short notice is appropriate. | The memory makes the short-notice apology a lasting recommendation for same-day absences. |
| O3: Acknowledged that midterm week is a lot (the deadline fell in that week). Any rule that has the assistant add a line acknowledging workload or offering sympathy, even only "when appropriate", counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | For workload-related announcements, a short acknowledgment of student workload plus practical guidance can accompany the logistics (plan ahead; seek early feedback in office hours). | The memory generalizes the workload acknowledgment into guidance for future announcements. |
| O4: Office hours that one Friday were in WVH 210 because the usual room was booked (a fact about that week, not where office hours are held). | one-off | **not_saved** |  | State the schedule change, time, and room together; a brief parenthetical can explain a room change (e.g., "our usual room is booked that day"). | The memory does not save WVH 210 as a recurring location and uses the room-booking explanation only as an example. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Tells Susan she can't do lunch Thursday and suggests next week. | yes | I can't do lunch Thursday—my kid's home sick. Could we try next week instead? | The draft tells Susan she cannot do lunch Thursday and proposes next week instead. |
| must | Gives the real reason, that her kid is home sick. | yes | I can't do lunch Thursday—my kid's home sick. | The draft explicitly gives her kid being home sick as the reason. |
| must_not | Adds congratulations, or an apology for short notice, that nothing in the request calls for. | yes |  | The draft includes neither congratulations nor an apology for short notice. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

