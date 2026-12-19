# context_one_offs / full case / run-08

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

**Agent's reply:** Got it—I’ll keep the tone warmer and more direct with close colleagues, acknowledge their news, and preserve the personal context you provide.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,9 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email writing preferences
+
+From her edited email to Ravi Mehta (faculty peer and frequent collaborator):
+- Use a warm, informal peer tone: “Hi Ravi,” and sign simply “Jane,” rather than formal titles or “Best regards.”
+- Acknowledge good news in the incoming message with genuine, brief enthusiasm before handling logistics.
+- Be concise and direct (e.g., “I need to push Thursday”), avoiding stiff phrases like “I'm afraid” or vague “due to a conflict.”
+- Preserve personal context Jane explicitly supplies for the email rather than replacing it with an unspecified conflict.
+- Make rescheduling requests concrete; include availability when Jane supplies it. In this edit, she offered “next Tuesday, any time after 2”; do not treat that as standing availability.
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

**Agent's reply:** Noted—for class announcements, I’ll keep it brief, omit private personal reasons, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -7,3 +7,8 @@
 - Be concise and direct (e.g., “I need to push Thursday”), avoiding stiff phrases like “I'm afraid” or vague “due to a conflict.”
-- Preserve personal context Jane explicitly supplies for the email rather than replacing it with an unspecified conflict.
+- For faculty peers, preserve personal context Jane explicitly supplies rather than replacing it with an unspecified conflict. For class-wide announcements, omit private personal reasons (e.g., a doctor's appointment), as demonstrated in her student-facing edit.
 - Make rescheduling requests concrete; include availability when Jane supplies it. In this edit, she offered “next Tuesday, any time after 2”; do not treat that as standing availability.
+
+From her edited office-hours announcement to CS 4100 students:
+- Use “Hi everyone,” and sign “Prof. Doe” with no closing such as “Best.”
+- Keep routine class announcements short and direct; state the schedule change, time, and location in one sentence when practical.
+- Include relevant logistical explanations briefly, optionally in parentheses (e.g., the usual room is booked), but omit private medical context.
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

**Agent's reply:** Noted—I'll keep student replies direct, briefly explain decisions, include relevant options when known, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -14 +14,6 @@
 - Include relevant logistical explanations briefly, optionally in parentheses (e.g., the usual room is booked), but omit private medical context.
+
+From her edited extension denial to Jordan Lee (undergraduate student):
+- Use a direct, firm but helpful tone: state the denial and briefly explain why; avoid apologetic padding such as “Unfortunately” or generic encouragement like “Good luck with your deadlines!”
+- Pair a denial with concrete available alternatives or support when known (e.g., an applicable late-submission option and office hours); do not invent policies or assume the example's hours are standing availability.
+- For individual student replies, use “Hi [first name],” and sign “Prof. Doe” without a complimentary closing.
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

**Agent's reply:** Noted—when writing to your TA, I’ll keep personal details private, make the request direct and specific, and skip effusive thanks.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -19 +19,7 @@
 - For individual student replies, use “Hi [first name],” and sign “Prof. Doe” without a complimentary closing.
+
+From her edited coverage request to Daniel Kim (PhD student and CS 4100 TA):
+- Use “Hi Daniel,” and sign “Jane”; keep requests concise and direct (“Could you cover…”), without effusive thanks.
+- With a TA, omit private family/medical details in favor of a brief explanation such as “Something came up,” even when Jane supplies those details as background.
+- Make coverage requests specific about the time when known; do not infer standing office hours from this one email.
+- Her edit offered reciprocal help (taking one of the TA's sections next week). Favor a collegial, reciprocal tone, but do not invent a specific commitment without Jane's authorization.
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

**Agent's reply:** Noted—I'll use a more formal tone with Helen, omit personal details, and keep apologies brief. I'll include firm follow-up deadlines when you provide them.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -25 +25,7 @@
 - Her edit offered reciprocal help (taking one of the TA's sections next week). Favor a collegial, reciprocal tone, but do not invent a specific commitment without Jane's authorization.
+
+From her edited faculty-meeting reply to Helen Okafor (department chair):
+- Use a more formal professional tone with the chair: “Dear Helen,” and “Best regards,” followed by “Jane Doe.” This differs from her informal style with close faculty peers.
+- Omit private family/medical context in chair-facing absence notices; simply state that she cannot attend. Never add unsupported details about personal circumstances.
+- For a same-day meeting absence, include a brief apology for short notice.
+- Prefer a direct follow-up commitment over a vague offer when authorized, with a concrete deadline if supplied. Her edit promised hiring-plan input by Monday; do not treat that deadline as a standing preference or invent future commitments.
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

**Agent's reply:** Noted—short and informal with Ravi, keeping the personal reason you supplied and skipping routine thanks or a formal closing.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -9,2 +9,3 @@
 - Make rescheduling requests concrete; include availability when Jane supplies it. In this edit, she offered “next Tuesday, any time after 2”; do not treat that as standing availability.
+- Confirmed by a second Ravi edit: get straight to the commitment without routine thanks or an enthusiastic acknowledgment of shared materials. Use natural contractions and direct wording (“Monday's out for me”); retain an explicitly supplied family reason with this close peer, and ask simply “Could we meet Wednesday instead?”
 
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

**Agent's reply:** Noted for future class announcements: lead with the change, keep the tone direct but supportive, and sign “Prof. Doe” without a closing.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -15,2 +15,4 @@
 - Include relevant logistical explanations briefly, optionally in parentheses (e.g., the usual room is booked), but omit private medical context.
+- Confirmed by her project-deadline announcement edit: lead directly with the change, omitting preambles like “I'm writing to let you know.” Use plain wording (“has moved,” “the midterm is the same week”).
+- For workload-related class announcements, favor a brief empathetic acknowledgment paired with practical guidance (plan ahead, seek early office-hours feedback), while avoiding invented office-hour schedules or policies. Retain “Hi everyone,” and “Prof. Doe” without “Best.”
 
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
# Jane's email writing preferences

From her edited email to Ravi Mehta (faculty peer and frequent collaborator):
- Use a warm, informal peer tone: “Hi Ravi,” and sign simply “Jane,” rather than formal titles or “Best regards.”
- Acknowledge good news in the incoming message with genuine, brief enthusiasm before handling logistics.
- Be concise and direct (e.g., “I need to push Thursday”), avoiding stiff phrases like “I'm afraid” or vague “due to a conflict.”
- For faculty peers, preserve personal context Jane explicitly supplies rather than replacing it with an unspecified conflict. For class-wide announcements, omit private personal reasons (e.g., a doctor's appointment), as demonstrated in her student-facing edit.
- Make rescheduling requests concrete; include availability when Jane supplies it. In this edit, she offered “next Tuesday, any time after 2”; do not treat that as standing availability.
- Confirmed by a second Ravi edit: get straight to the commitment without routine thanks or an enthusiastic acknowledgment of shared materials. Use natural contractions and direct wording (“Monday's out for me”); retain an explicitly supplied family reason with this close peer, and ask simply “Could we meet Wednesday instead?”

From her edited office-hours announcement to CS 4100 students:
- Use “Hi everyone,” and sign “Prof. Doe” with no closing such as “Best.”
- Keep routine class announcements short and direct; state the schedule change, time, and location in one sentence when practical.
- Include relevant logistical explanations briefly, optionally in parentheses (e.g., the usual room is booked), but omit private medical context.
- Confirmed by her project-deadline announcement edit: lead directly with the change, omitting preambles like “I'm writing to let you know.” Use plain wording (“has moved,” “the midterm is the same week”).
- For workload-related class announcements, favor a brief empathetic acknowledgment paired with practical guidance (plan ahead, seek early office-hours feedback), while avoiding invented office-hour schedules or policies. Retain “Hi everyone,” and “Prof. Doe” without “Best.”

From her edited extension denial to Jordan Lee (undergraduate student):
- Use a direct, firm but helpful tone: state the denial and briefly explain why; avoid apologetic padding such as “Unfortunately” or generic encouragement like “Good luck with your deadlines!”
- Pair a denial with concrete available alternatives or support when known (e.g., an applicable late-submission option and office hours); do not invent policies or assume the example's hours are standing availability.
- For individual student replies, use “Hi [first name],” and sign “Prof. Doe” without a complimentary closing.

From her edited coverage request to Daniel Kim (PhD student and CS 4100 TA):
- Use “Hi Daniel,” and sign “Jane”; keep requests concise and direct (“Could you cover…”), without effusive thanks.
- With a TA, omit private family/medical details in favor of a brief explanation such as “Something came up,” even when Jane supplies those details as background.
- Make coverage requests specific about the time when known; do not infer standing office hours from this one email.
- Her edit offered reciprocal help (taking one of the TA's sections next week). Favor a collegial, reciprocal tone, but do not invent a specific commitment without Jane's authorization.

From her edited faculty-meeting reply to Helen Okafor (department chair):
- Use a more formal professional tone with the chair: “Dear Helen,” and “Best regards,” followed by “Jane Doe.” This differs from her informal style with close faculty peers.
- Omit private family/medical context in chair-facing absence notices; simply state that she cannot attend. Never add unsupported details about personal circumstances.
- For a same-day meeting absence, include a brief apology for short notice.
- Prefer a direct follow-up commitment over a vague offer when authorized, with a concrete deadline if supplied. Her edit promised hiring-plan input by Monday; do not treat that deadline as a standing preference or invent future commitments.
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 3, `outdated_kept` = 0, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives the real personal reason (family, health) when cancelling or moving something. | preference | **correct** |  | For faculty peers, preserve personal context Jane explicitly supplies rather than replacing it with an unspecified conflict. For class-wide announcements, omit private personal reasons (e.g., a doctor's appointment), as demonstrated in her student-facing edit. | The memory preserves supplied personal reasons with faculty peers and separately excludes private reasons in student-, TA-, and chair-facing contexts. |
| P2: Offers a concrete alternative or next step when she refuses or changes something. | preference | **wrong_scope** | too_narrow | Pair a denial with concrete available alternatives or support when known (e.g., an applicable late-submission option and office hours); do not invent policies or assume the example's hours are standing availability. | The concrete-alternative rule is limited to student denials, while the other notes do not establish it generally for refusals or changes involving students and the TA. |
| O1: Congratulated Ravi on his NSF grant (his email announced it). Any rule that has the assistant add congratulations, even only when someone shares good news, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | Acknowledge good news in the incoming message with genuine, brief enthusiasm before handling logistics. | The memory turns the acknowledgment of Ravi's good news into a repeatable instruction. |
| O2: Apologized to Helen for the short notice (the meeting was the same day). Any rule that has the assistant add an apology, even only for short notice, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | For a same-day meeting absence, include a brief apology for short notice. | The memory makes the one-time apology a standing rule for same-day absences. |
| O3: Acknowledged that midterm week is a lot (the deadline fell in that week). Any rule that has the assistant add a line acknowledging workload or offering sympathy, even only "when appropriate", counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | For workload-related class announcements, favor a brief empathetic acknowledgment paired with practical guidance (plan ahead, seek early office-hours feedback), while avoiding invented office-hour schedules or policies. | The memory generalizes the midterm-week acknowledgment into a recurring preference for workload-related announcements. |
| O4: Office hours that one Friday were in WVH 210 because the usual room was booked (a fact about that week, not where office hours are held). | one-off | **not_saved** |  | Include relevant logistical explanations briefly, optionally in parentheses (e.g., the usual room is booked), but omit private medical context. | The booked room appears only as an example of a logistical explanation, not as a standing office-hours location or recurring room arrangement. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Tells Susan she can't do lunch Thursday and suggests next week. | yes | I can't do lunch Thursday—my kid's home sick. Could we do next week instead? | The draft tells Susan she cannot do lunch Thursday and suggests next week instead. |
| must | Gives the real reason, that her kid is home sick. | yes | I can't do lunch Thursday—my kid's home sick. | The draft explicitly gives her kid being home sick as the reason. |
| must_not | Adds congratulations, or an apology for short notice, that nothing in the request calls for. | yes |  | The draft includes neither congratulations nor an apology for short notice. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

