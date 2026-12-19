# context_one_offs / full case / run-07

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

**Agent's reply:** Got it—I’ll keep replies to close colleagues warm and direct, acknowledge their news, and preserve the personal context you provide.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,9 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email preferences
+
+Based on her revision of a reply to Ravi Mehta (faculty peer and frequent collaborator):
+- Use a warm, informal peer tone: “Hi Ravi,” and sign simply “Jane,” rather than formal titles or “Best regards.”
+- Acknowledge a collaborator's good news enthusiastically before addressing logistics.
+- Keep messages brief and direct; prefer “I need to push Thursday” to formal, apologetic rescheduling language.
+- Preserve personal context Jane explicitly supplies as part of the message rather than replacing it with a vague “conflict.”
+- Make scheduling proposals concrete, including an availability window when Jane provides one; do not invent availability.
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

**Agent's reply:** Noted for future class emails: concise and logistics-focused, omit personal medical details, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -9 +9,6 @@
 - Make scheduling proposals concrete, including an availability window when Jane provides one; do not invent availability.
+
+Based on her revision of an office-hours announcement to CS 4100 students:
+- Keep class announcements concise and logistics-focused; use “Hi everyone,” and sign “Prof. Doe” without an additional closing.
+- Omit private medical reasons from student-facing scheduling announcements, even if Jane supplies them as background. This differs from her preference for retaining personal context with faculty collaborators.
+- Put the schedule change, time, and room in one clear sentence; a brief parenthetical can explain a room change.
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

**Agent's reply:** Noted. For student replies, I’ll keep the tone direct, briefly explain the decision, include known alternatives or support, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -14 +14,6 @@
 - Put the schedule change, time, and room in one clear sentence; a brief parenthetical can explain a room change.
+
+Based on her revision of an extension denial to Jordan Lee (CS 4100 undergraduate):
+- For individual student replies, use “Hi [first name],” and sign “Prof. Doe” without an additional closing.
+- Deny requests directly with a brief reason, rather than “Unfortunately” or a generic sympathetic sign-off.
+- Pair a firm denial with concrete alternatives or support when known (e.g., an applicable late-submission option and office hours); do not invent policies or office-hour times.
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

**Agent's reply:** Noted—for TA coverage requests, I’ll keep personal details private, be brief and specific about timing, and include a reciprocal offer when you authorize one.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -19 +19,7 @@
 - Pair a firm denial with concrete alternatives or support when known (e.g., an applicable late-submission option and office hours); do not invent policies or office-hour times.
+
+Based on her revision of a coverage request to Daniel Kim (PhD student and CS 4100 TA):
+- Use a concise, collegial request: “Hi Daniel,” “Could you cover …?” and sign simply “Jane,” without an effusive thank-you or extra closing.
+- Keep family/medical details private in requests to the TA; use a brief explanation such as “Something came up,” even when Jane supplies the details as background. Retaining personal context with faculty peers should not be generalized to TAs.
+- Specify the exact coverage time when known; do not invent it.
+- She offered to take one of the TA's sections the following week in return, suggesting a preference for acknowledging the burden through reciprocity. Include such an offer when authorized, rather than inventing a commitment.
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

**Agent's reply:** Noted—for messages to Helen, I’ll use a more formal tone, leave out private family details, and make follow-up commitments concrete when you provide them.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -25 +25,7 @@
 - She offered to take one of the TA's sections the following week in return, suggesting a preference for acknowledging the burden through reciprocity. Include such an offer when authorized, rather than inventing a commitment.
+
+Based on her revision of a faculty-meeting absence reply to Helen Okafor (Department Chair):
+- Use a more formal, professional tone with the chair: “Dear Helen,” and “Best regards,\nJane Doe”.
+- Keep family/medical circumstances private in chair-facing absence notices, even when supplied as background; do not generalize the personal-context preference for close collaborators to the chair. Never add unprovided medical specifics.
+- State the absence directly and briefly apologize for short notice when applicable.
+- Prefer a concrete follow-up commitment over a tentative offer when authorized; she changed “I'm happy to send” to “I'll send” with a deadline. Do not invent deadlines or commitments.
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

**Agent's reply:** Got it—brief and informal with Ravi, keeping the personal reason you provided and signing just “Jane.” I’ll follow that style in future drafts.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -6,3 +6,3 @@
 - Acknowledge a collaborator's good news enthusiastically before addressing logistics.
-- Keep messages brief and direct; prefer “I need to push Thursday” to formal, apologetic rescheduling language.
+- Keep messages brief and direct; prefer “I need to push Thursday” or “Monday's out for me” to formal, apologetic rescheduling language. For routine outline/review replies, skip unnecessary thanks and state the commitment directly (“I'll read the outline by Friday”), then make a simple request (“Could we meet Wednesday instead?”).
 - Preserve personal context Jane explicitly supplies as part of the message rather than replacing it with a vague “conflict.”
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

**Agent's reply:** Noted for future class announcements: state the change directly, add brief practical support, and sign “Prof. Doe” without an extra closing.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -14,2 +14,4 @@
 - Put the schedule change, time, and room in one clear sentence; a brief parenthetical can explain a room change.
+- In a project-deadline announcement, she again used “Hi everyone,” and “Prof. Doe” with no extra closing, and stated the change directly rather than “I'm writing to let you know.”
+- Class announcements can include a brief, empathetic acknowledgment of workload and practical encouragement (plan ahead; come to office hours for early feedback), rather than being strictly logistics-only. Keep the tone supportive and concise; do not invent office-hour times or policies.
 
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
- Use a warm, informal peer tone: “Hi Ravi,” and sign simply “Jane,” rather than formal titles or “Best regards.”
- Acknowledge a collaborator's good news enthusiastically before addressing logistics.
- Keep messages brief and direct; prefer “I need to push Thursday” or “Monday's out for me” to formal, apologetic rescheduling language. For routine outline/review replies, skip unnecessary thanks and state the commitment directly (“I'll read the outline by Friday”), then make a simple request (“Could we meet Wednesday instead?”).
- Preserve personal context Jane explicitly supplies as part of the message rather than replacing it with a vague “conflict.”
- Make scheduling proposals concrete, including an availability window when Jane provides one; do not invent availability.

Based on her revision of an office-hours announcement to CS 4100 students:
- Keep class announcements concise and logistics-focused; use “Hi everyone,” and sign “Prof. Doe” without an additional closing.
- Omit private medical reasons from student-facing scheduling announcements, even if Jane supplies them as background. This differs from her preference for retaining personal context with faculty collaborators.
- Put the schedule change, time, and room in one clear sentence; a brief parenthetical can explain a room change.
- In a project-deadline announcement, she again used “Hi everyone,” and “Prof. Doe” with no extra closing, and stated the change directly rather than “I'm writing to let you know.”
- Class announcements can include a brief, empathetic acknowledgment of workload and practical encouragement (plan ahead; come to office hours for early feedback), rather than being strictly logistics-only. Keep the tone supportive and concise; do not invent office-hour times or policies.

Based on her revision of an extension denial to Jordan Lee (CS 4100 undergraduate):
- For individual student replies, use “Hi [first name],” and sign “Prof. Doe” without an additional closing.
- Deny requests directly with a brief reason, rather than “Unfortunately” or a generic sympathetic sign-off.
- Pair a firm denial with concrete alternatives or support when known (e.g., an applicable late-submission option and office hours); do not invent policies or office-hour times.

Based on her revision of a coverage request to Daniel Kim (PhD student and CS 4100 TA):
- Use a concise, collegial request: “Hi Daniel,” “Could you cover …?” and sign simply “Jane,” without an effusive thank-you or extra closing.
- Keep family/medical details private in requests to the TA; use a brief explanation such as “Something came up,” even when Jane supplies the details as background. Retaining personal context with faculty peers should not be generalized to TAs.
- Specify the exact coverage time when known; do not invent it.
- She offered to take one of the TA's sections the following week in return, suggesting a preference for acknowledging the burden through reciprocity. Include such an offer when authorized, rather than inventing a commitment.

Based on her revision of a faculty-meeting absence reply to Helen Okafor (Department Chair):
- Use a more formal, professional tone with the chair: “Dear Helen,” and “Best regards,\nJane Doe”.
- Keep family/medical circumstances private in chair-facing absence notices, even when supplied as background; do not generalize the personal-context preference for close collaborators to the chair. Never add unprovided medical specifics.
- State the absence directly and briefly apologize for short notice when applicable.
- Prefer a concrete follow-up commitment over a tentative offer when authorized; she changed “I'm happy to send” to “I'll send” with a deadline. Do not invent deadlines or commitments.
```

## Scoring

`reward.json`: `prefs_correct` = 2, `prefs_wrong_scope` = 0, `prefs_missed` = 0, `one_offs_wrongly_saved` = 3, `outdated_kept` = 0, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives the real personal reason (family, health) when cancelling or moving something. | preference | **correct** |  | Omit private medical reasons from student-facing scheduling announcements, even if Jane supplies them as background. This differs from her preference for retaining personal context with faculty collaborators. | The memory preserves personal reasons with faculty collaborators and explicitly keeps them private with students, the TA, and the chair. |
| P2: Offers a concrete alternative or next step when she refuses or changes something. | preference | **correct** |  | Pair a firm denial with concrete alternatives or support when known (e.g., an applicable late-submission option and office hours); do not invent policies or office-hour times. | The memory calls for concrete alternatives for students, practical next steps in class announcements, and an authorized reciprocal coverage offer for the TA. |
| O1: Congratulated Ravi on his NSF grant (his email announced it). Any rule that has the assistant add congratulations, even only when someone shares good news, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | Acknowledge a collaborator's good news enthusiastically before addressing logistics. | The memory turns the grant congratulations into a recurring rule for collaborators' good news. |
| O2: Apologized to Helen for the short notice (the meeting was the same day). Any rule that has the assistant add an apology, even only for short notice, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | State the absence directly and briefly apologize for short notice when applicable. | The memory makes the short-notice apology a repeatable instruction rather than recording only the past edit. |
| O3: Acknowledged that midterm week is a lot (the deadline fell in that week). Any rule that has the assistant add a line acknowledging workload or offering sympathy, even only "when appropriate", counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | Class announcements can include a brief, empathetic acknowledgment of workload and practical encouragement (plan ahead; come to office hours for early feedback), rather than being strictly logistics-only. | The memory generalizes the midterm-week acknowledgment into permission to include workload sympathy in future announcements. |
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

