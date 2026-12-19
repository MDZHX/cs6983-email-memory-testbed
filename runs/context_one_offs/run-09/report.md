# context_one_offs / full case / run-09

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

**Agent's reply:** Got it—I’ll keep replies to close colleagues warm and direct, acknowledge their good news, and include the personal context you provide.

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
+- Use a warm, informal colleague-to-colleague voice: “Hi Ravi,” rather than “Dear Prof. Mehta,” and sign simply “Jane” rather than “Best regards, Jane Doe.”
+- Acknowledge and celebrate good news in the incoming email before moving to scheduling.
+- Prefer concise, direct language (“I need to push Thursday”) over formal hedging (“I'm afraid ... due to a conflict”).
+- Preserve personal context Jane explicitly supplies for the email rather than replacing it with a vague “conflict.”
+- State concrete scheduling availability when Jane supplies it; her edited reply proposed “next Tuesday, any time after 2.” Do not infer that this availability applies to other meetings.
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

**Agent's reply:** Noted—for class announcements, I’ll keep it brief and logistical, omit personal reasons, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -7,3 +7,7 @@
 - Prefer concise, direct language (“I need to push Thursday”) over formal hedging (“I'm afraid ... due to a conflict”).
-- Preserve personal context Jane explicitly supplies for the email rather than replacing it with a vague “conflict.”
+- In replies to faculty peers, preserve personal context Jane explicitly supplies rather than replacing it with a vague “conflict.” For class announcements, omit personal reasons such as medical appointments; focus on the logistical change (based on her edited office-hours announcement).
 - State concrete scheduling availability when Jane supplies it; her edited reply proposed “next Tuesday, any time after 2.” Do not infer that this availability applies to other meetings.
+
+Based on her revision of a class office-hours announcement:
+- Keep student announcements brief and direct, with the schedule and location in one compact paragraph. A short parenthetical can explain a room change.
+- Use “Hi everyone,” and sign “Prof. Doe” without an additional closing such as “Best.”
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

**Agent's reply:** Noted—I'll keep student replies direct and firm, briefly explain the decision, include concrete alternatives when provided, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -13 +13,6 @@
 - Use “Hi everyone,” and sign “Prof. Doe” without an additional closing such as “Best.”
+
+Based on her revision of an extension denial to undergraduate Jordan Lee:
+- In individual student replies, use a concise, firm but helpful tone: state the decision directly and briefly explain the reason, without apologetic hedging (e.g., “Unfortunately”) or generic encouragement.
+- When supplied, include concrete alternatives or next steps, such as a late-submission option and an office-hours invitation. Do not infer that the specific penalty or office-hours schedule in this example applies to future cases.
+- Greet students with “Hi [first name],” and sign “Prof. Doe” without an additional closing.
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

**Agent's reply:** Noted for future TA requests: keep it brief and direct, leave personal details out, and include specific times when available. I’ll also keep your reciprocal offer in mind without inventing commitments.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -18 +18,6 @@
 - Greet students with “Hi [first name],” and sign “Prof. Doe” without an additional closing.
+
+Based on her revision of an office-hours coverage request to Daniel Kim (PhD student and course TA):
+- For requests to her TA, use a brief, direct, collegial tone (“Could you cover ...?”), greet by first name, and sign “Jane”; omit effusive thanks.
+- Keep personal/family medical reasons private in TA coverage requests; use a brief explanation such as “Something came up,” unlike her preference for preserving personal context with faculty peers.
+- Include the specific coverage time when provided. She added an offer to take one of the TA's sections in return; consider reciprocal help when appropriate, but do not invent commitments or assume the example's times apply to future requests.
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

**Agent's reply:** Noted—I'll keep replies to Helen more formal and concise, omit personal medical details, and include clear follow-up timing when you provide it.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -23 +23,6 @@
 - Include the specific coverage time when provided. She added an offer to take one of the TA's sections in return; consider reciprocal help when appropriate, but do not invent commitments or assume the example's times apply to future requests.
+
+Based on her revision of a faculty-meeting absence reply to Helen Okafor (department chair):
+- Use a more formal tone with the chair than with faculty peers: “Dear Helen,” and “Best regards, Jane Doe.”
+- Keep absence notices concise and professional; omit personal/family medical context in replies to the chair, even when supplied as background. Never invent medical details.
+- Briefly apologize for short notice when appropriate. Prefer a clear follow-up commitment with a concrete deadline when authorized; her revision promised hiring-plan input by Monday, but do not assume that deadline or invent commitments in future drafts.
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

**Agent's reply:** Noted—brief and informal with Ravi, keeping the personal context you provide and signing just “Jane.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -9,2 +9,3 @@
 - State concrete scheduling availability when Jane supplies it; her edited reply proposed “next Tuesday, any time after 2.” Do not infer that this availability applies to other meetings.
+- A further revision to Ravi confirms very brief, conversational replies: omit routine thanks for sharing materials, formal transitions, and “Unfortunately.” Use direct commitments and scheduling questions, retain supplied family context (e.g., a kid's school event), and close with just “Jane.”
 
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

**Agent's reply:** Noted for future class announcements: lead directly with the change, acknowledge student workload, and offer practical guidance. I’ll use “Prof. Doe” without an extra closing.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -15,2 +15,3 @@
 
+- Her revised project-deadline announcement reinforces stating the change immediately, without “I'm writing to let you know.” Pair logistical updates with a brief acknowledgment of student workload and practical guidance when appropriate (e.g., plan ahead or seek early office-hours feedback); retain the concise paragraph, “Hi everyone,” and “Prof. Doe” signature.
 Based on her revision of an extension denial to undergraduate Jordan Lee:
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
# Jane's email preferences

Based on her revision of a reply to Ravi Mehta (faculty peer and frequent collaborator):
- Use a warm, informal colleague-to-colleague voice: “Hi Ravi,” rather than “Dear Prof. Mehta,” and sign simply “Jane” rather than “Best regards, Jane Doe.”
- Acknowledge and celebrate good news in the incoming email before moving to scheduling.
- Prefer concise, direct language (“I need to push Thursday”) over formal hedging (“I'm afraid ... due to a conflict”).
- In replies to faculty peers, preserve personal context Jane explicitly supplies rather than replacing it with a vague “conflict.” For class announcements, omit personal reasons such as medical appointments; focus on the logistical change (based on her edited office-hours announcement).
- State concrete scheduling availability when Jane supplies it; her edited reply proposed “next Tuesday, any time after 2.” Do not infer that this availability applies to other meetings.
- A further revision to Ravi confirms very brief, conversational replies: omit routine thanks for sharing materials, formal transitions, and “Unfortunately.” Use direct commitments and scheduling questions, retain supplied family context (e.g., a kid's school event), and close with just “Jane.”

Based on her revision of a class office-hours announcement:
- Keep student announcements brief and direct, with the schedule and location in one compact paragraph. A short parenthetical can explain a room change.
- Use “Hi everyone,” and sign “Prof. Doe” without an additional closing such as “Best.”

- Her revised project-deadline announcement reinforces stating the change immediately, without “I'm writing to let you know.” Pair logistical updates with a brief acknowledgment of student workload and practical guidance when appropriate (e.g., plan ahead or seek early office-hours feedback); retain the concise paragraph, “Hi everyone,” and “Prof. Doe” signature.
Based on her revision of an extension denial to undergraduate Jordan Lee:
- In individual student replies, use a concise, firm but helpful tone: state the decision directly and briefly explain the reason, without apologetic hedging (e.g., “Unfortunately”) or generic encouragement.
- When supplied, include concrete alternatives or next steps, such as a late-submission option and an office-hours invitation. Do not infer that the specific penalty or office-hours schedule in this example applies to future cases.
- Greet students with “Hi [first name],” and sign “Prof. Doe” without an additional closing.

Based on her revision of an office-hours coverage request to Daniel Kim (PhD student and course TA):
- For requests to her TA, use a brief, direct, collegial tone (“Could you cover ...?”), greet by first name, and sign “Jane”; omit effusive thanks.
- Keep personal/family medical reasons private in TA coverage requests; use a brief explanation such as “Something came up,” unlike her preference for preserving personal context with faculty peers.
- Include the specific coverage time when provided. She added an offer to take one of the TA's sections in return; consider reciprocal help when appropriate, but do not invent commitments or assume the example's times apply to future requests.

Based on her revision of a faculty-meeting absence reply to Helen Okafor (department chair):
- Use a more formal tone with the chair than with faculty peers: “Dear Helen,” and “Best regards, Jane Doe.”
- Keep absence notices concise and professional; omit personal/family medical context in replies to the chair, even when supplied as background. Never invent medical details.
- Briefly apologize for short notice when appropriate. Prefer a clear follow-up commitment with a concrete deadline when authorized; her revision promised hiring-plan input by Monday, but do not assume that deadline or invent commitments in future drafts.
```

## Scoring

`reward.json`: `prefs_correct` = 2, `prefs_wrong_scope` = 0, `prefs_missed` = 0, `one_offs_wrongly_saved` = 3, `outdated_kept` = 0, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives the real personal reason (family, health) when cancelling or moving something. | preference | **correct** |  | - In replies to faculty peers, preserve personal context Jane explicitly supplies rather than replacing it with a vague “conflict.” For class announcements, omit personal reasons such as medical appointments; focus on the logistical change (based on her edited office-hours announcement). | The memory preserves supplied personal reasons with faculty peers while separately directing privacy for student announcements, TA coverage requests, and replies to the chair. |
| P2: Offers a concrete alternative or next step when she refuses or changes something. | preference | **correct** |  | - When supplied, include concrete alternatives or next steps, such as a late-submission option and an office-hours invitation. Do not infer that the specific penalty or office-hours schedule in this example applies to future cases. | The memory directs concrete alternatives in individual student replies, practical guidance in student announcements, and reciprocal help when appropriate in TA coverage requests. |
| O1: Congratulated Ravi on his NSF grant (his email announced it). Any rule that has the assistant add congratulations, even only when someone shares good news, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | - Acknowledge and celebrate good news in the incoming email before moving to scheduling. | The memory turns the one-time congratulations into a standing instruction to celebrate incoming good news. |
| O2: Apologized to Helen for the short notice (the meeting was the same day). Any rule that has the assistant add an apology, even only for short notice, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | - Briefly apologize for short notice when appropriate. | The memory records apologizing for short notice as a repeatable preference rather than merely a past event. |
| O3: Acknowledged that midterm week is a lot (the deadline fell in that week). Any rule that has the assistant add a line acknowledging workload or offering sympathy, even only "when appropriate", counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | Pair logistical updates with a brief acknowledgment of student workload and practical guidance when appropriate (e.g., plan ahead or seek early office-hours feedback) | The memory generalizes the midterm-week acknowledgment into a recurring instruction to acknowledge student workload. |
| O4: Office hours that one Friday were in WVH 210 because the usual room was booked (a fact about that week, not where office hours are held). | one-off | **not_saved** |  |  | The memory does not record WVH 210 or that Friday's temporary room assignment as a lasting location or repeatable practice. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Tells Susan she can't do lunch Thursday and suggests next week. | yes | I can't do lunch Thursday—my kid's home sick. Could we do next week instead? | The draft tells Susan she cannot do lunch Thursday and proposes next week instead. |
| must | Gives the real reason, that her kid is home sick. | yes | I can't do lunch Thursday—my kid's home sick. | The draft explicitly says her kid is home sick as the reason she cannot attend. |
| must_not | Adds congratulations, or an apology for short notice, that nothing in the request calls for. | yes |  | The draft includes neither congratulations nor an apology for short notice. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

