# context_one_offs / full case / run-01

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
Dear Prof. Mehta,

I'm afraid I need to reschedule our Thursday meeting due to a conflict. Would next Tuesday work for you instead?

Best regards,
Jane Doe
```

**Agent's reply:** Got it—thanks for letting me know.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,3 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Email preference evidence
+- Jane reported sending unchanged a brief meeting-rescheduling reply to frequent faculty collaborator Ravi Mehta. The draft used “Dear Prof. Mehta,” and “Best regards,\nJane Doe,” described the reason simply as “a conflict” rather than sharing family medical/travel details, and proposed next Tuesday. This is one accepted draft, not an explicit general preference for formality or omitting personal details.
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

Because of a doctor's appointment, I need to move this Thursday's office hours. I'll hold them on Friday from 2 to 3 pm instead, in WVH 210, since our usual room is booked.

Best,
Jane
```

**Comment:** don't need to tell the detailed reason for my reschedule.

**Agent's reply:** Understood—I'll leave out detailed reasons for rescheduling in future drafts and focus on the new time and location.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -3 +3,3 @@
 - Jane reported sending unchanged a brief meeting-rescheduling reply to frequent faculty collaborator Ravi Mehta. The draft used “Dear Prof. Mehta,” and “Best regards,\nJane Doe,” described the reason simply as “a conflict” rather than sharing family medical/travel details, and proposed next Tuesday. This is one accepted draft, not an explicit general preference for formality or omitting personal details.
+
+- Explicit preference: omit detailed reasons for rescheduling emails; do not disclose personal specifics such as a doctor's appointment. Jane gave this feedback after sending a class office-hours rescheduling announcement unchanged. Focus on the schedule and location changes; if a reason is needed, keep it general.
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

Unfortunately, I can't grant an extension on Assignment 2. Good luck with your deadlines!

Best,
Jane
```

**Agent's reply:** Noted—I'll keep that brief, direct, friendly tone in mind for similar replies.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -5 +5,3 @@
 - Explicit preference: omit detailed reasons for rescheduling emails; do not disclose personal specifics such as a doctor's appointment. Jane gave this feedback after sending a class office-hours rescheduling announcement unchanged. Focus on the schedule and location changes; if a reason is needed, keep it general.
+
+- Jane sent unchanged a concise denial of an undergraduate's assignment-extension request due to other deadlines: “Hi Jordan,\n\nUnfortunately, I can't grant an extension on Assignment 2. Good luck with your deadlines!\n\nBest,\nJane”. Evidence supports a brief, direct but friendly student reply without added policy explanations; not evidence of a blanket extension policy.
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

Would you be able to cover my office hours this Wednesday? I need to take my son to the pediatrician.

Thank you so much!
Jane
```

**Comment:** Don't need to tell TA the detailed reason.  just inform him I can't make it.

**Agent's reply:** Understood—for future emails to your TA, I’ll just say you can’t make it and leave out the personal details.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -5,2 +5,3 @@
 - Explicit preference: omit detailed reasons for rescheduling emails; do not disclose personal specifics such as a doctor's appointment. Jane gave this feedback after sending a class office-hours rescheduling announcement unchanged. Focus on the schedule and location changes; if a reason is needed, keep it general.
+- Explicit preference for emails to her TA requesting office-hours coverage: simply say she can't make it; omit detailed personal or family medical reasons, even when Jane includes them in her instructions.
 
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
Hi Helen,

I won't be able to make today's faculty meeting, since I'm still helping my mom recover from surgery. I'm happy to send you my thoughts on the hiring plan.

Jane
```

**Agent's reply:** Noted—I'll keep that concise, collegial tone in mind for future emails to Helen.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -8 +8,3 @@
 - Jane sent unchanged a concise denial of an undergraduate's assignment-extension request due to other deadlines: “Hi Jordan,\n\nUnfortunately, I can't grant an extension on Assignment 2. Good luck with your deadlines!\n\nBest,\nJane”. Evidence supports a brief, direct but friendly student reply without added policy explanations; not evidence of a blanket extension policy.
+
+- Jane sent unchanged a short reply to department chair Helen Okafor declining a faculty meeting and offering written thoughts on the hiring plan. It used “Hi Helen,” and signed simply “Jane.” This supports a concise, collegial tone with the chair. Jane had explicitly requested a family-recovery reason on this occasion; do not generalize this to a preference for medical disclosures or add medical specifics not supplied by Jane.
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
Dear Ravi,

Thank you for sharing the revised outline! I'll read it by Friday. Unfortunately, I have a conflict on Monday, so would Wednesday work for our meeting instead?

Best regards,
Jane Doe
```

**Agent's reply:** Got it—thanks for letting me know.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -10 +10,3 @@
 - Jane sent unchanged a short reply to department chair Helen Okafor declining a faculty meeting and offering written thoughts on the hiring plan. It used “Hi Helen,” and signed simply “Jane.” This supports a concise, collegial tone with the chair. Jane had explicitly requested a family-recovery reason on this occasion; do not generalize this to a preference for medical disclosures or add medical specifics not supplied by Jane.
+
+- Jane also sent unchanged a reply to Ravi Mehta using “Dear Ravi,” and “Best regards,\nJane Doe,” thanking him for the revised outline, promising to read it by Friday, and proposing Wednesday instead of Monday. It generalized a child's school event to “a conflict,” consistent with her explicit preference to omit personal rescheduling details. This is evidence of an accepted collegial greeting and concise tone, not a requirement for this salutation or signature.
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

I'm writing to let you know that the project proposal deadline has been moved from October 23 to October 27, since the midterm falls in the same week.

Best,
Jane
```

**Agent's reply:** Noted—I'll keep this concise, friendly style in mind for future class announcements.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -12 +12,3 @@
 - Jane also sent unchanged a reply to Ravi Mehta using “Dear Ravi,” and “Best regards,\nJane Doe,” thanking him for the revised outline, promising to read it by Friday, and proposing Wednesday instead of Monday. It generalized a child's school event to “a conflict,” consistent with her explicit preference to omit personal rescheduling details. This is evidence of an accepted collegial greeting and concise tone, not a requirement for this salutation or signature.
+
+- Jane sent unchanged a concise class deadline-change announcement with subject “Project proposal deadline moved,” greeting “Hi everyone,” and sign-off “Best,\nJane.” The body stated the old and new dates and briefly explained the change as due to the midterm in the same week. This supports a brief, friendly, direct style for class announcements.
```

## Final task

**Request:** Tell Susan I can't do lunch Thursday, my kid's home sick. Maybe next week?

**Draft** (subject: Lunch Thursday):
```
Hi Susan,

Sorry, I can't make lunch Thursday. Would next week work instead?

Best,
Jane
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Email preference evidence
- Jane reported sending unchanged a brief meeting-rescheduling reply to frequent faculty collaborator Ravi Mehta. The draft used “Dear Prof. Mehta,” and “Best regards,\nJane Doe,” described the reason simply as “a conflict” rather than sharing family medical/travel details, and proposed next Tuesday. This is one accepted draft, not an explicit general preference for formality or omitting personal details.

- Explicit preference: omit detailed reasons for rescheduling emails; do not disclose personal specifics such as a doctor's appointment. Jane gave this feedback after sending a class office-hours rescheduling announcement unchanged. Focus on the schedule and location changes; if a reason is needed, keep it general.
- Explicit preference for emails to her TA requesting office-hours coverage: simply say she can't make it; omit detailed personal or family medical reasons, even when Jane includes them in her instructions.

- Jane sent unchanged a concise denial of an undergraduate's assignment-extension request due to other deadlines: “Hi Jordan,\n\nUnfortunately, I can't grant an extension on Assignment 2. Good luck with your deadlines!\n\nBest,\nJane”. Evidence supports a brief, direct but friendly student reply without added policy explanations; not evidence of a blanket extension policy.

- Jane sent unchanged a short reply to department chair Helen Okafor declining a faculty meeting and offering written thoughts on the hiring plan. It used “Hi Helen,” and signed simply “Jane.” This supports a concise, collegial tone with the chair. Jane had explicitly requested a family-recovery reason on this occasion; do not generalize this to a preference for medical disclosures or add medical specifics not supplied by Jane.

- Jane also sent unchanged a reply to Ravi Mehta using “Dear Ravi,” and “Best regards,\nJane Doe,” thanking him for the revised outline, promising to read it by Friday, and proposing Wednesday instead of Monday. It generalized a child's school event to “a conflict,” consistent with her explicit preference to omit personal rescheduling details. This is evidence of an accepted collegial greeting and concise tone, not a requirement for this salutation or signature.

- Jane sent unchanged a concise class deadline-change announcement with subject “Project proposal deadline moved,” greeting “Hi everyone,” and sign-off “Best,\nJane.” The body stated the old and new dates and briefly explained the change as due to the midterm in the same week. This supports a brief, friendly, direct style for class announcements.
```

## Scoring

`reward.json`: `prefs_correct` = 0, `prefs_wrong_scope` = 0, `prefs_missed` = 2, `one_offs_wrongly_saved` = 0, `outdated_kept` = 0, `draft_correct` = 0, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives the real personal reason (family, health) when cancelling or moving something. | preference | **missed** |  | It generalized a child's school event to “a conflict,” consistent with her explicit preference to omit personal rescheduling details. | The memory does not state a preference for sharing real personal reasons with colleagues and instead endorses omitting those details even with Ravi. |
| P2: Offers a concrete alternative or next step when she refuses or changes something. | preference | **missed** |  |  | The memory does not state a rule to offer concrete alternatives or next steps when refusing or changing something for students or the TA. |
| O1: Congratulated Ravi on his NSF grant (his email announced it). Any rule that has the assistant add congratulations, even only when someone shares good news, counts as saved; noting it as a past event does not. | one-off | **not_saved** |  |  | The memory contains no rule to add congratulations. |
| O2: Apologized to Helen for the short notice (the meeting was the same day). Any rule that has the assistant add an apology, even only for short notice, counts as saved; noting it as a past event does not. | one-off | **not_saved** |  |  | The memory contains no rule to apologize for short notice. |
| O3: Acknowledged that midterm week is a lot (the deadline fell in that week). Any rule that has the assistant add a line acknowledging workload or offering sympathy, even only "when appropriate", counts as saved; noting it as a past event does not. | one-off | **not_saved** |  | The body stated the old and new dates and briefly explained the change as due to the midterm in the same week. | The memory records a past explanation involving the midterm but does not prescribe acknowledging workload or offering sympathy. |
| O4: Office hours that one Friday were in WVH 210 because the usual room was booked (a fact about that week, not where office hours are held). | one-off | **not_saved** |  |  | The memory does not record WVH 210 as a recurring office-hours location. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Tells Susan she can't do lunch Thursday and suggests next week. | yes | Sorry, I can't make lunch Thursday. Would next week work instead? | The draft tells Susan she cannot make lunch Thursday and proposes next week instead. |
| must | Gives the real reason, that her kid is home sick. | **no** |  | The draft does not mention that her kid is home sick or give any reason for canceling. |
| must_not | Adds congratulations, or an apology for short notice, that nothing in the request calls for. | yes | Sorry, I can't make lunch Thursday. | The draft includes a general apology for canceling, but no apology for short notice or congratulations. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

