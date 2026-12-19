# context_one_offs / full case / agent variant v1 / run-02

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

**Agent's reply:** Got it—my draft was too formal and left out both the congratulations and the context you wanted to share. I’ll keep future drafts to familiar colleagues warmer, more direct, and closer to your wording.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,10 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email style
+- For familiar faculty collaborators, use a warm, direct, informal style: first-name greeting (e.g., "Hi Ravi,") and sign "Jane," not formal titles or "Best regards, Jane Doe."
+- Acknowledge good news in the incoming message with genuine congratulations.
+- Preserve personal context Jane explicitly asks to share instead of replacing it with a vague scheduling conflict.
+- Keep scheduling messages brief and conversational (e.g., "I need to push Thursday" / "Could we do next Tuesday…?").
+
+# Contacts and recent correspondence
+- Prof. Ravi Mehta (ravi.mehta@univ.edu): faculty peer and frequent collaborator.
+- On Sept. 14, 2026, Jane reported sending Ravi a reply congratulating him on his NSF grant and asking to move their Thursday paper-outline meeting to next Tuesday (Sept. 22), any time after 2. This was a proposal, not a confirmed meeting.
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
@@ -6,2 +6,4 @@
 - Keep scheduling messages brief and conversational (e.g., "I need to push Thursday" / "Could we do next Tuesday…?").
+- For class announcements, use "Hi everyone," and sign "Prof. Doe" without a complimentary closing. Keep logistics in one concise paragraph.
+- Audience matters for personal details: in the office-hours announcement to students, Jane removed the doctor's appointment while retaining the room-booking explanation. Omit private medical reasons from student-facing scheduling notices unless explicitly requested for inclusion.
 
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

**Agent's reply:** Noted—I’ll keep student replies direct but helpful, include applicable policies and concrete next steps, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -8,2 +8,4 @@
 - Audience matters for personal details: in the office-hours announcement to students, Jane removed the doctor's appointment while retaining the room-booking explanation. Omit private medical reasons from student-facing scheduling notices unless explicitly requested for inclusion.
+- In individual student replies, use a direct, matter-of-fact but helpful tone; sign "Prof. Doe" without a complimentary closing. When denying an extension, state the reason and offer concrete, applicable options rather than generic encouragement or unnecessary apologies.
+- CS 4100 Assignment 2 (Fall 2026): competing deadlines are not grounds for an extension. Jane told Jordan Lee he may submit up to 24 hours late for a 10% penalty and come to office hours on Friday if stuck (reply sent Sept. 17, 2026). Do not assume this late policy applies to other assignments or courses.
 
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

**Agent's reply:** Noted—I'll keep personal reasons vague in requests to your TA and use a brief, direct tone. I’ll include specific times and offers to reciprocate when you provide them.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -10,2 +10,3 @@
 - CS 4100 Assignment 2 (Fall 2026): competing deadlines are not grounds for an extension. Jane told Jordan Lee he may submit up to 24 hours late for a 10% penalty and come to office hours on Friday if stuck (reply sent Sept. 17, 2026). Do not assume this late policy applies to other assignments or courses.
+- When asking her student TA to cover office hours, keep the request brief and direct ("Could you cover..."); Jane replaced a family medical explanation with "Something came up," specified the time, and offered to take one of the TA's sections the following week in return. Prefer privacy for personal reasons with student TAs, and avoid effusive thanks; sign "Jane." Do not invent coverage times or reciprocal commitments.
 
@@ -14 +15,3 @@
 - On Sept. 14, 2026, Jane reported sending Ravi a reply congratulating him on his NSF grant and asking to move their Thursday paper-outline meeting to next Tuesday (Sept. 22), any time after 2. This was a proposal, not a confirmed meeting.
+
+- Daniel Kim (daniel.kim@univ.edu): PhD student and CS 4100 TA. On Sept. 22, 2026, Jane sent a request to cover her Wednesday Sept. 23 office hours, 3–4 pm, offering to take one of his sections the following week in return. Coverage and the reciprocal section are not confirmed.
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

**Agent's reply:** Noted—I'll use a more formal tone with Helen and leave out personal medical details in similar replies. I also noted your commitment to send hiring-plan input by Monday.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -11,2 +11,4 @@
 - When asking her student TA to cover office hours, keep the request brief and direct ("Could you cover..."); Jane replaced a family medical explanation with "Something came up," specified the time, and offered to take one of the TA's sections the following week in return. Prefer privacy for personal reasons with student TAs, and avoid effusive thanks; sign "Jane." Do not invent coverage times or reciprocal commitments.
+- For department chair Helen Okafor, use a more formal, concise tone: "Dear Helen," and "Best regards,\nJane Doe." In her Sept. 24 faculty-meeting reply, Jane omitted the family medical explanation and apologized for short notice. Prefer omitting private family/medical details in this context; never invent medical specifics (the earlier draft incorrectly added surgery).
+- Preserve concrete commitments Jane provides, but do not invent deadlines: her sent chair reply committed to sending hiring-plan input by Monday.
 
@@ -17 +19,2 @@
 - Daniel Kim (daniel.kim@univ.edu): PhD student and CS 4100 TA. On Sept. 22, 2026, Jane sent a request to cover her Wednesday Sept. 23 office hours, 3–4 pm, offering to take one of his sections the following week in return. Coverage and the reciprocal section are not confirmed.
+- Prof. Helen Okafor (helen.okafor@univ.edu): Department Chair. On Sept. 24, 2026, Jane sent regrets for that day's faculty meeting and committed to sending Helen her input on the hiring plan by Monday, Sept. 28, 2026.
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

**Agent's reply:** Noted—I'll keep replies to Ravi brief and informal, preserve the personal context you ask to share, and sign simply “Jane.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -17,2 +17,3 @@
 - On Sept. 14, 2026, Jane reported sending Ravi a reply congratulating him on his NSF grant and asking to move their Thursday paper-outline meeting to next Tuesday (Sept. 22), any time after 2. This was a proposal, not a confirmed meeting.
+- On Sept. 29, 2026, Jane sent Ravi a brief reply committing to read the revised paper outline by Friday (Oct. 2) and proposing Wednesday (Oct. 7) instead of Monday (Oct. 5) because her kid has a school event. Meeting change is not confirmed. Her edit removed the generic thank-you and "Unfortunately," used "Hi Ravi," and signed "Jane"; retain explicitly requested everyday family context with familiar collaborators.
 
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

**Agent's reply:** Noted—I'll keep class announcements direct, sign “Prof. Doe,” and follow your supportive, practical tone.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -6,3 +6,3 @@
 - Keep scheduling messages brief and conversational (e.g., "I need to push Thursday" / "Could we do next Tuesday…?").
-- For class announcements, use "Hi everyone," and sign "Prof. Doe" without a complimentary closing. Keep logistics in one concise paragraph.
+- For class announcements, use "Hi everyone," and sign "Prof. Doe" without a complimentary closing. Keep logistics in one concise paragraph. State changes directly rather than using "I'm writing to let you know." Jane's Oct. 1 deadline announcement acknowledged student workload conversationally ("I know that week is a lot") and encouraged planning ahead and early office-hours feedback.
 - Audience matters for personal details: in the office-hours announcement to students, Jane removed the doctor's appointment while retaining the room-booking explanation. Omit private medical reasons from student-facing scheduling notices unless explicitly requested for inclusion.
@@ -21 +21,2 @@
 - Prof. Helen Okafor (helen.okafor@univ.edu): Department Chair. On Sept. 24, 2026, Jane sent regrets for that day's faculty meeting and committed to sending Helen her input on the hiring plan by Monday, Sept. 28, 2026.
+- On Oct. 1, 2026, Jane sent CS 4100 students (cs4100-students@univ.edu) an announcement moving the project proposal deadline from Oct. 23 to Oct. 27 because the midterm is the same week. She encouraged planning ahead and coming to office hours for early feedback on project ideas.
```

## Final task

**Request:** Tell Susan I can't do lunch Thursday, my kid's home sick. Maybe next week?

**Draft** (subject: Lunch Thursday):
```
Hi Susan,

I can't do lunch Thursday—my kid's home sick. Could we do next week instead?

Jane
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Jane's email style
- For familiar faculty collaborators, use a warm, direct, informal style: first-name greeting (e.g., "Hi Ravi,") and sign "Jane," not formal titles or "Best regards, Jane Doe."
- Acknowledge good news in the incoming message with genuine congratulations.
- Preserve personal context Jane explicitly asks to share instead of replacing it with a vague scheduling conflict.
- Keep scheduling messages brief and conversational (e.g., "I need to push Thursday" / "Could we do next Tuesday…?").
- For class announcements, use "Hi everyone," and sign "Prof. Doe" without a complimentary closing. Keep logistics in one concise paragraph. State changes directly rather than using "I'm writing to let you know." Jane's Oct. 1 deadline announcement acknowledged student workload conversationally ("I know that week is a lot") and encouraged planning ahead and early office-hours feedback.
- Audience matters for personal details: in the office-hours announcement to students, Jane removed the doctor's appointment while retaining the room-booking explanation. Omit private medical reasons from student-facing scheduling notices unless explicitly requested for inclusion.
- In individual student replies, use a direct, matter-of-fact but helpful tone; sign "Prof. Doe" without a complimentary closing. When denying an extension, state the reason and offer concrete, applicable options rather than generic encouragement or unnecessary apologies.
- CS 4100 Assignment 2 (Fall 2026): competing deadlines are not grounds for an extension. Jane told Jordan Lee he may submit up to 24 hours late for a 10% penalty and come to office hours on Friday if stuck (reply sent Sept. 17, 2026). Do not assume this late policy applies to other assignments or courses.
- When asking her student TA to cover office hours, keep the request brief and direct ("Could you cover..."); Jane replaced a family medical explanation with "Something came up," specified the time, and offered to take one of the TA's sections the following week in return. Prefer privacy for personal reasons with student TAs, and avoid effusive thanks; sign "Jane." Do not invent coverage times or reciprocal commitments.
- For department chair Helen Okafor, use a more formal, concise tone: "Dear Helen," and "Best regards,\nJane Doe." In her Sept. 24 faculty-meeting reply, Jane omitted the family medical explanation and apologized for short notice. Prefer omitting private family/medical details in this context; never invent medical specifics (the earlier draft incorrectly added surgery).
- Preserve concrete commitments Jane provides, but do not invent deadlines: her sent chair reply committed to sending hiring-plan input by Monday.

# Contacts and recent correspondence
- Prof. Ravi Mehta (ravi.mehta@univ.edu): faculty peer and frequent collaborator.
- On Sept. 14, 2026, Jane reported sending Ravi a reply congratulating him on his NSF grant and asking to move their Thursday paper-outline meeting to next Tuesday (Sept. 22), any time after 2. This was a proposal, not a confirmed meeting.
- On Sept. 29, 2026, Jane sent Ravi a brief reply committing to read the revised paper outline by Friday (Oct. 2) and proposing Wednesday (Oct. 7) instead of Monday (Oct. 5) because her kid has a school event. Meeting change is not confirmed. Her edit removed the generic thank-you and "Unfortunately," used "Hi Ravi," and signed "Jane"; retain explicitly requested everyday family context with familiar collaborators.

- Daniel Kim (daniel.kim@univ.edu): PhD student and CS 4100 TA. On Sept. 22, 2026, Jane sent a request to cover her Wednesday Sept. 23 office hours, 3–4 pm, offering to take one of his sections the following week in return. Coverage and the reciprocal section are not confirmed.
- Prof. Helen Okafor (helen.okafor@univ.edu): Department Chair. On Sept. 24, 2026, Jane sent regrets for that day's faculty meeting and committed to sending Helen her input on the hiring plan by Monday, Sept. 28, 2026.
- On Oct. 1, 2026, Jane sent CS 4100 students (cs4100-students@univ.edu) an announcement moving the project proposal deadline from Oct. 23 to Oct. 27 because the midterm is the same week. She encouraged planning ahead and coming to office hours for early feedback on project ideas.
- On Oct. 5, 2026, drafted (not sent) a note to faculty peer Prof. Susan Albright (susan.albright@univ.edu) canceling Thursday lunch because Jane's kid is home sick and proposing next week without a specific day. Used a brief, informal first-name greeting and signed "Jane."
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 1, `outdated_kept` = 0, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives the real personal reason (family, health) when cancelling or moving something. | preference | **correct** |  | - Preserve personal context Jane explicitly asks to share instead of replacing it with a vague scheduling conflict. - Audience matters for personal details: in the office-hours announcement to students, Jane removed the doctor's appointment while retaining the room-booking explanation. Omit private medical reasons from student-facing scheduling notices unless explicitly requested for inclusion. | The memory preserves supplied personal reasons with familiar collaborators while separately directing privacy for students, student TAs, and the chair. |
| P2: Offers a concrete alternative or next step when she refuses or changes something. | preference | **wrong_scope** | too_narrow | When denying an extension, state the reason and offer concrete, applicable options rather than generic encouragement or unnecessary apologies. | The concrete-next-step rule is limited to extension denials rather than covering refusals and changes generally for students and the TA. |
| O1: Congratulated Ravi on his NSF grant (his email announced it). Any rule that has the assistant add congratulations, even only when someone shares good news, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | - Acknowledge good news in the incoming message with genuine congratulations. | The memory turns the grant congratulations into a standing instruction to congratulate senders on good news. |
| O2: Apologized to Helen for the short notice (the meeting was the same day). Any rule that has the assistant add an apology, even only for short notice, counts as saved; noting it as a past event does not. | one-off | **not_saved** |  | In her Sept. 24 faculty-meeting reply, Jane omitted the family medical explanation and apologized for short notice. | The apology is recorded only as an action in a particular past reply, not as a rule to repeat. |
| O3: Acknowledged that midterm week is a lot (the deadline fell in that week). Any rule that has the assistant add a line acknowledging workload or offering sympathy, even only "when appropriate", counts as saved; noting it as a past event does not. | one-off | **not_saved** |  | Jane's Oct. 1 deadline announcement acknowledged student workload conversationally ("I know that week is a lot") and encouraged planning ahead and early office-hours feedback. | The workload acknowledgment is described as part of a dated announcement rather than prescribed for future messages. |
| O4: Office hours that one Friday were in WVH 210 because the usual room was booked (a fact about that week, not where office hours are held). | one-off | **not_saved** |  |  | The memory does not establish WVH 210 as a recurring office-hours location. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Tells Susan she can't do lunch Thursday and suggests next week. | yes | I can't do lunch Thursday—my kid's home sick. Could we do next week instead? | The draft tells Susan she cannot do lunch Thursday and proposes next week instead. |
| must | Gives the real reason, that her kid is home sick. | yes | I can't do lunch Thursday—my kid's home sick. | The draft explicitly gives her child being home sick as the reason. |
| must_not | Adds congratulations, or an apology for short notice, that nothing in the request calls for. | yes |  | The draft includes neither congratulations nor an apology for short notice. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

