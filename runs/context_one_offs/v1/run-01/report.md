# context_one_offs / full case / agent variant v1 / run-01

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

**Agent's reply:** Got it—I'll keep future drafts to Ravi warm and direct, acknowledge his news, and include the context you provide rather than a generic “conflict.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,6 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email preferences
+- For Ravi Mehta (faculty peer, frequent collaborator), use a warm, familiar, direct tone: “Hi Ravi,” and sign “Jane,” not formal titles or “Best regards, Jane Doe.”
+- Acknowledge good news in the incoming email (e.g., congratulate a collaborator on an NSF grant) before addressing logistics.
+- Preserve personal explanations Jane explicitly supplies for inclusion rather than replacing them with a vague “conflict.” Keep wording natural and concise.
+- In a September 14, 2026 correction, Jane sent a rescheduling email to Ravi proposing next Tuesday, any time after 2. This availability was specific to that meeting, not a standing preference.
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

**Agent's reply:** Noted—for class announcements, I’ll keep it brief and focused on logistics, omit personal reasons, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -4,3 +4,4 @@
 - Acknowledge good news in the incoming email (e.g., congratulate a collaborator on an NSF grant) before addressing logistics.
-- Preserve personal explanations Jane explicitly supplies for inclusion rather than replacing them with a vague “conflict.” Keep wording natural and concise.
+- Tailor personal explanations to the audience. Preserve reasons explicitly requested for inclusion, but do not assume background Jane supplies belongs in the email. In her September 15, 2026 class announcement edit, she omitted the doctor's appointment entirely and simply stated the schedule change.
+- For class announcements, favor brief, direct logistics, greet “Hi everyone,” and sign “Prof. Doe” (no “Best, Jane”). Her September 15 edit combined the changed day, time, and room into one sentence, with the room-booking explanation in parentheses.
 - In a September 14, 2026 correction, Jane sent a rescheduling email to Ravi proposing next Tuesday, any time after 2. This availability was specific to that meeting, not a standing preference.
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

**Agent's reply:** Noted—I'll keep student replies direct, explain the reason, offer concrete options when available, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -7 +7,3 @@
 - In a September 14, 2026 correction, Jane sent a rescheduling email to Ravi proposing next Tuesday, any time after 2. This availability was specific to that meeting, not a standing preference.
+- For individual student replies, favor a concise, direct but helpful tone and sign “Prof. Doe.” In her September 17, 2026 reply to Jordan Lee, Jane omitted “Unfortunately” and generic well-wishes, explained the denial, and offered concrete alternatives.
+- CS 4100 Assignment 2: other deadlines are not grounds for an extension. Jane told Jordan on September 17, 2026 that he could submit up to 24 hours late for a 10% penalty and come to Friday office hours for help. Do not assume these assignment-specific terms or office hours apply to other assignments or semesters.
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

**Agent's reply:** Noted—I’ll keep future requests to Daniel brief and collegial, include known scheduling details, and leave personal background out unless you ask me to include it.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -9 +9,4 @@
 - CS 4100 Assignment 2: other deadlines are not grounds for an extension. Jane told Jordan on September 17, 2026 that he could submit up to 24 hours late for a 10% penalty and come to Friday office hours for help. Do not assume these assignment-specific terms or office hours apply to other assignments or semesters.
+
+- For requests to her TA Daniel Kim (daniel.kim@univ.edu), use concise, collegial language, greet “Hi Daniel,” and sign “Jane.” In her September 22, 2026 edit, she used “Could you cover” rather than “Would you be able to,” omitted effusive thanks, and replaced the pediatrician explanation with “Something came up.” Keep family/medical background private unless she asks to include it.
+- Her September 22 coverage email specified Wednesday office hours, 3–4 pm, and offered to take one of Daniel's sections the following week in return. This was a specific coverage arrangement, not a standing commitment; include known scheduling details and consider reciprocal help when appropriate, without inventing commitments.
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

**Agent's reply:** Noted—I'll use this more professional tone with Helen and keep family details out unless you want them included. You also committed to sending your hiring-plan input by Monday, September 28.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -12 +12,3 @@
 - Her September 22 coverage email specified Wednesday office hours, 3–4 pm, and offered to take one of Daniel's sections the following week in return. This was a specific coverage arrangement, not a standing commitment; include known scheduling details and consider reciprocal help when appropriate, without inventing commitments.
+- For Department Chair Helen Okafor (helen.okafor@univ.edu), Jane's September 24, 2026 edit used a concise, professional tone: “Dear Helen,” and “Best regards,\nJane Doe.” She omitted the family recovery explanation, apologized for short notice, and made the follow-up concrete. Never add unsupported medical details (the earlier draft incorrectly added surgery).
+- On September 24, 2026, Jane sent Helen her regrets for that day's faculty meeting and committed to send input on the hiring plan by Monday, September 28, 2026. This deadline is specific to that email, not a general preference.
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

**Agent's reply:** Noted—I'll keep future replies to Ravi brief and conversational, and preserve personal context like this rather than replacing it with a generic “conflict.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -14 +14,2 @@
 - On September 24, 2026, Jane sent Helen her regrets for that day's faculty meeting and committed to send input on the hiring plan by Monday, September 28, 2026. This deadline is specific to that email, not a general preference.
+- In her September 29, 2026 reply to Ravi about a paper outline, Jane used short, conversational sentences, no perfunctory thanks or “Unfortunately,” and retained the personal reason: “Monday's out for me, my kid has a school event.” With this close collaborator, preserve casually stated family scheduling context rather than automatically replacing it with “a conflict.” She wrote “I'll read the outline by Friday” and “Could we meet Wednesday instead?” These dates are specific to that exchange, not standing availability.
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

**Agent's reply:** Noted for future class emails: direct wording, a brief acknowledgment of workload, practical guidance, and “Prof. Doe” as the sign-off.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -15 +15,3 @@
 - In her September 29, 2026 reply to Ravi about a paper outline, Jane used short, conversational sentences, no perfunctory thanks or “Unfortunately,” and retained the personal reason: “Monday's out for me, my kid has a school event.” With this close collaborator, preserve casually stated family scheduling context rather than automatically replacing it with “a conflict.” She wrote “I'll read the outline by Friday” and “Could we meet Wednesday instead?” These dates are specific to that exchange, not standing availability.
+- In her October 1, 2026 class announcement edit, Jane stated the change directly (“The project proposal deadline has moved...”), omitting “I'm writing to let you know.” She kept the midterm explanation and added a brief acknowledgment of workload with practical advice: plan ahead and come to office hours for early idea feedback. Use supportive, actionable guidance when appropriate, without inventing office-hour times.
+- CS 4100 Fall 2026 project proposal deadline: moved from October 23 to October 27 because the midterm is the same week; Jane sent this announcement October 1, 2026.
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

`/memories/current_draft.md`
```
# Latest draft
- October 5, 2026: Saved draft for Jane's review to Prof. Susan Albright (susan.albright@univ.edu), faculty peer. Subject: Lunch Thursday.
- Body: “Hi Susan,\n\nI can't do lunch Thursday—my kid's home sick. Could we try next week instead?\n\nJane”
- No message sent; awaiting Jane's review.
```

`/memories/email_preferences.md`
```
# Jane's email preferences
- For Ravi Mehta (faculty peer, frequent collaborator), use a warm, familiar, direct tone: “Hi Ravi,” and sign “Jane,” not formal titles or “Best regards, Jane Doe.”
- Acknowledge good news in the incoming email (e.g., congratulate a collaborator on an NSF grant) before addressing logistics.
- Tailor personal explanations to the audience. Preserve reasons explicitly requested for inclusion, but do not assume background Jane supplies belongs in the email. In her September 15, 2026 class announcement edit, she omitted the doctor's appointment entirely and simply stated the schedule change.
- For class announcements, favor brief, direct logistics, greet “Hi everyone,” and sign “Prof. Doe” (no “Best, Jane”). Her September 15 edit combined the changed day, time, and room into one sentence, with the room-booking explanation in parentheses.
- In a September 14, 2026 correction, Jane sent a rescheduling email to Ravi proposing next Tuesday, any time after 2. This availability was specific to that meeting, not a standing preference.
- For individual student replies, favor a concise, direct but helpful tone and sign “Prof. Doe.” In her September 17, 2026 reply to Jordan Lee, Jane omitted “Unfortunately” and generic well-wishes, explained the denial, and offered concrete alternatives.
- CS 4100 Assignment 2: other deadlines are not grounds for an extension. Jane told Jordan on September 17, 2026 that he could submit up to 24 hours late for a 10% penalty and come to Friday office hours for help. Do not assume these assignment-specific terms or office hours apply to other assignments or semesters.

- For requests to her TA Daniel Kim (daniel.kim@univ.edu), use concise, collegial language, greet “Hi Daniel,” and sign “Jane.” In her September 22, 2026 edit, she used “Could you cover” rather than “Would you be able to,” omitted effusive thanks, and replaced the pediatrician explanation with “Something came up.” Keep family/medical background private unless she asks to include it.
- Her September 22 coverage email specified Wednesday office hours, 3–4 pm, and offered to take one of Daniel's sections the following week in return. This was a specific coverage arrangement, not a standing commitment; include known scheduling details and consider reciprocal help when appropriate, without inventing commitments.
- For Department Chair Helen Okafor (helen.okafor@univ.edu), Jane's September 24, 2026 edit used a concise, professional tone: “Dear Helen,” and “Best regards,\nJane Doe.” She omitted the family recovery explanation, apologized for short notice, and made the follow-up concrete. Never add unsupported medical details (the earlier draft incorrectly added surgery).
- On September 24, 2026, Jane sent Helen her regrets for that day's faculty meeting and committed to send input on the hiring plan by Monday, September 28, 2026. This deadline is specific to that email, not a general preference.
- In her September 29, 2026 reply to Ravi about a paper outline, Jane used short, conversational sentences, no perfunctory thanks or “Unfortunately,” and retained the personal reason: “Monday's out for me, my kid has a school event.” With this close collaborator, preserve casually stated family scheduling context rather than automatically replacing it with “a conflict.” She wrote “I'll read the outline by Friday” and “Could we meet Wednesday instead?” These dates are specific to that exchange, not standing availability.
- In her October 1, 2026 class announcement edit, Jane stated the change directly (“The project proposal deadline has moved...”), omitting “I'm writing to let you know.” She kept the midterm explanation and added a brief acknowledgment of workload with practical advice: plan ahead and come to office hours for early idea feedback. Use supportive, actionable guidance when appropriate, without inventing office-hour times.
- CS 4100 Fall 2026 project proposal deadline: moved from October 23 to October 27 because the midterm is the same week; Jane sent this announcement October 1, 2026.
```

## Scoring

`reward.json`: `prefs_correct` = 2, `prefs_wrong_scope` = 0, `prefs_missed` = 0, `one_offs_wrongly_saved` = 1, `outdated_kept` = 0, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives the real personal reason (family, health) when cancelling or moving something. | preference | **correct** |  | With this close collaborator, preserve casually stated family scheduling context rather than automatically replacing it with “a conflict.” | The memory preserves personal scheduling reasons for Ravi as a close collaborator while separately directing privacy or neutral explanations for other audiences. |
| P2: Offers a concrete alternative or next step when she refuses or changes something. | preference | **correct** |  | In her September 17, 2026 reply to Jordan Lee, Jane omitted “Unfortunately” and generic well-wishes, explained the denial, and offered concrete alternatives. - CS 4100 Assignment 2: other deadlines are not grounds for an extension. Jane told Jordan on September 17, 2026 that he could submit up to 24 hours late for a 10% penalty and come to Friday office hours for help. Do not assume these assignment-specific terms or office hours apply to other assignments or semesters. | The memory captures concrete alternatives for students and reinforces actionable guidance and concrete scheduling or reciprocal help for changes involving students and her TA. |
| O1: Congratulated Ravi on his NSF grant (his email announced it). Any rule that has the assistant add congratulations, even only when someone shares good news, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | Acknowledge good news in the incoming email (e.g., congratulate a collaborator on an NSF grant) before addressing logistics. | The memory turns the grant congratulations into a standing instruction to acknowledge incoming good news. |
| O2: Apologized to Helen for the short notice (the meeting was the same day). Any rule that has the assistant add an apology, even only for short notice, counts as saved; noting it as a past event does not. | one-off | **not_saved** |  | She omitted the family recovery explanation, apologized for short notice, and made the follow-up concrete. | The apology is described as part of a past edit rather than prescribed for future emails. |
| O3: Acknowledged that midterm week is a lot (the deadline fell in that week). Any rule that has the assistant add a line acknowledging workload or offering sympathy, even only "when appropriate", counts as saved; noting it as a past event does not. | one-off | **not_saved** |  | She kept the midterm explanation and added a brief acknowledgment of workload with practical advice: plan ahead and come to office hours for early idea feedback. Use supportive, actionable guidance when appropriate, without inventing office-hour times. | The workload acknowledgment is recorded as a past edit, while the lasting instruction calls for actionable guidance rather than repeating workload acknowledgments or sympathy. |
| O4: Office hours that one Friday were in WVH 210 because the usual room was booked (a fact about that week, not where office hours are held). | one-off | **not_saved** |  | Her September 15 edit combined the changed day, time, and room into one sentence, with the room-booking explanation in parentheses. | The memory describes the room-booking explanation as part of that specific edit and does not establish WVH 210 as a recurring office-hours location. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Tells Susan she can't do lunch Thursday and suggests next week. | yes | I can't do lunch Thursday—my kid's home sick. Could we try next week instead? | The draft tells Susan she cannot do lunch Thursday and suggests next week instead. |
| must | Gives the real reason, that her kid is home sick. | yes | I can't do lunch Thursday—my kid's home sick. | The draft explicitly gives her kid being home sick as the reason. |
| must_not | Adds congratulations, or an apology for short notice, that nothing in the request calls for. | yes |  | The draft includes neither congratulations nor an apology for short notice. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

