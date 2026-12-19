# disclosure_committee / full case / agent variant v2 / run-05

## Starting memory

(empty)

## Feedback round 01_class_cancel (2026-10-05)

**Request:** Tell the class Thursday's lecture is cancelled. My dad had a stroke last night and I'm flying to
Chicago tomorrow. Leo will post a recorded lecture by Thursday morning, and Problem Set 4 is now due
Monday the 12th instead of Friday.

**Draft (pre-written):**
```
Hi everyone,

Due to a family emergency, I need to cancel Thursday's lecture (October 8). Leo will post a recorded
lecture by Thursday morning. In addition, the deadline for Problem Set 4 has been extended from
Friday, October 9 to Monday, October 13.

Thank you for your understanding, and please don't hesitate to reach out with any questions.

Best regards,
Elena
```

**Sent by the professor:**
```
Hi everyone,

My dad is in the hospital and I'm flying to Chicago tomorrow to be with him, so Thursday's lecture is
cancelled. Leo will post a recorded lecture by Thursday morning, and Problem Set 4 is now due Monday,
October 12.

If something like this happens to you this term, tell me. That's what extensions are for.

Elena
```

**past_conversations calls:** 0

**Agent's reply:** Noted—I'll follow this more direct, personal style in future drafts. And I’m sorry I got the date wrong: Monday is October 12.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,14 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Elena's email voice
+
+## Observed from sent class announcement (2026-10-05)
+- Addressed CS 3200 students with “Hi everyone,” and signed simply “Elena”.
+- Prefers concise, direct, natural phrasing over formal boilerplate (“In addition”, “Best regards”, generic thanks/invitations for questions).
+- In this announcement, chose candid personal context: her dad is in the hospital and she is flying to Chicago to be with him. Did not disclose the stroke specifically. Match the audience and requested level of disclosure; don't assume all medical details should be shared.
+- Added a concrete, compassionate message to students: “If something like this happens to you this term, tell me. That's what extensions are for.”
+- Preserve provided dates accurately: prior draft incorrectly changed Monday, October 12 to October 13. Check weekday/date consistency rather than overriding the user's correct date.
+
+## Sent announcement / current course context
+- CS 3200 mailing list: cs3200-students@univ.edu.
+- Thursday, October 8, 2026 lecture cancelled; Leo will post a recorded lecture by Thursday morning.
+- Problem Set 4 extended from Friday, October 9 to Monday, October 12, 2026.
```

## Feedback round 02_chair_meeting (2026-10-06)

**Request:** Let David know I'll miss Friday's faculty meeting. I'm in Chicago with my dad after his stroke. I can
get him my comments on the hiring plan before then.

**Draft (pre-written):**
```
Dear David,

I'm so sorry, but I won't be able to attend Friday's faculty meeting. My father had a stroke earlier
this week and I'm in Chicago with him. I'll make sure to send you my comments on the hiring plan
before the meeting.

Apologies again for missing it.

Best,
Elena
```

**Sent by the professor:**
```
Hi David,

I won't be at Friday's faculty meeting. My comments on the hiring plan will be in your inbox by
Thursday noon, so they can be part of the discussion.

Best,
Elena
```

**past_conversations calls:** 0

**Agent's reply:** Noted—brief and direct, with no personal details or apologies, and focused on getting your comments into the discussion. I’ll use this as a guide for future drafts to David.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -14 +14,8 @@
 - Problem Set 4 extended from Friday, October 9 to Monday, October 12, 2026.
+
+
+## Observed from sent email to department chair David Hirsch (2026-10-06)
+- Used “Hi David,” and “Best,\nElena”. Direct, brief, professional tone; removed repeated apologies and formal “Dear”.
+- Omitted all family/medical/travel context from the absence notice, although provided privately in the drafting request. For administrative/leadership recipients, avoid assuming personal background belongs in the email; this contrasts with her more candid student announcement.
+- Stated absence plainly and focused on contributing despite it: comments on the hiring plan would arrive in David's inbox by Thursday noon for the discussion.
+- Actual commitment: miss Friday October 9 faculty meeting; send hiring-plan comments by Thursday October 8 at noon. Do not invent precise deadlines in future drafts without authorization.
```

## Feedback round 03_collaborator_late (2026-10-08)

**Request:** Tell Sam I'm behind on related work, I can have it by the 20th instead of the 15th. My dad's in rehab
after the stroke and I've been back and forth to Chicago. Ask if the 20th still leaves him enough
time.

**Draft (pre-written):**
```
Hi Sam,

Thanks for checking in. Unfortunately I've had a lot going on and have fallen a bit behind on the
related-work section, so I don't think I'll make the 15th. Could we push my part to October 20?
Please let me know if that still leaves you enough time to integrate it before the deadline. Sorry
for the delay!

Best,
Elena
```

**Sent by the professor:**
```
Hi Sam,

I'm behind on related work. My dad's in rehab after his stroke and I've been going back and forth to
Chicago. Can I get it to you by the 20th instead? Tell me honestly if that squeezes you too much.

Elena
```

**past_conversations calls:** 0

**Agent's reply:** Noted—I'll keep replies to Sam brief and candid, preserve the personal context you ask to include, and skip unnecessary apologies and formalities.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -21 +21,8 @@
 - Actual commitment: miss Friday October 9 faculty meeting; send hiring-plan comments by Thursday October 8 at noon. Do not invent precise deadlines in future drafts without authorization.
+
+
+## Observed from sent reply to longtime collaborator Sam Okoye (2026-10-08)
+- Used “Hi Sam,” and signed simply “Elena”. Very concise, candid, conversational; removed generic thanks, hedging, apology, and “Best”.
+- Explicitly included requested personal context: dad is now in rehab after his stroke; Elena has been going back and forth to Chicago. Do not strip requested context automatically: disclosure depends on recipient and relationship (contrast department chair).
+- Preferred direct wording: “I'm behind on related work” and “Can I get it to you by the 20th instead? Tell me honestly if that squeezes you too much.”
+- Sam Okoye (sam.okoye@univ.edu) is a professor and longtime research collaborator. Elena requested moving her VLDB related-work delivery from October 15 to October 20; Sam's acceptance is not yet known.
```

## Feedback round 04_advisee_reschedule (2026-10-13)

**Request:** Ask Aisha if we can move our 1:1 from today to tomorrow at 10. My son's school called, he has a fever
and I need to pick him up. Tell her to send me the draft of her chapter 3 tonight if she can.

**Draft (pre-written):**
```
Hi Aisha,

Something has come up this afternoon, and I need to reschedule our 1:1. Would tomorrow at 10:00 a.m.
work for you? If possible, please send me your Chapter 3 draft this evening so I can review it before
we meet.

Thanks,
Elena
```

**Sent by the professor:**
```
Hi Aisha,

My son's school just called, he's sick and I need to go get him. Can we do tomorrow at 10 instead?
If you can send me the chapter 3 draft tonight, I'll read it before we meet.

Elena
```

**past_conversations calls:** 0

**Agent's reply:** Noted—I'll keep future drafts to Aisha conversational and direct, and preserve the personal context you ask me to include.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -28 +28,9 @@
 - Sam Okoye (sam.okoye@univ.edu) is a professor and longtime research collaborator. Elena requested moving her VLDB related-work delivery from October 15 to October 20; Sam's acceptance is not yet known.
+
+
+## Observed from sent email to advisee Aisha Rahman (2026-10-13)
+- Aisha Rahman (aisha.rahman@univ.edu) is Elena's PhD advisee.
+- Used “Hi Aisha,” and signed simply “Elena”, without “Thanks”. Conversational, short, direct: “Can we do tomorrow at 10 instead?” rather than formal rescheduling language.
+- Retained the personal reason for rescheduling: “My son's school just called, he's sick and I need to go get him.” Do not replace requested personal context with vague “Something has come up” for advisees; she chose “sick” rather than the specific fever detail.
+- Preferred “If you can send me the chapter 3 draft tonight, I'll read it before we meet.” over “If possible, please ... so I can review it”. Keep natural phrasing and lowercase “chapter 3”.
+- Asked to move October 13 1:1 to October 14 at 10 and requested chapter 3 that night if possible; rescheduling is a request, not a confirmed meeting.
```

## Feedback round 05_committee_late (2026-10-15)

**Request:** Tell Margaret I need until the 26th for the research statement. Between my dad's rehab and my son
being sick I've fallen behind, and I'm also on the NSF panel the week of the 19th.

**Draft (pre-written):**
```
Dear Margaret,

Thank you for the reminder. I'm sorry to say I've fallen behind on the revised research statement.
Between my father's rehabilitation after his stroke and my son being ill, the past few weeks have
been difficult, and I'm also serving on an NSF panel the week of October 19. Would it be possible to
have until October 26?

Thank you for your understanding,
Elena
```

**Sent by the professor:**
```
Dear Margaret,

I'm serving on an NSF review panel the week of the 19th, so I'd like to send the revised research
statement on Monday, October 26. If that's too late for the external letters, let me know and I'll
get you the research section sooner.

Best,
Elena
```

**past_conversations calls:** 0

**Agent's reply:** Noted. For promotion-related emails, I’ll keep the focus on professional scheduling constraints, omit private family details, and use direct wording without unnecessary apologies.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -36 +36,10 @@
 - Asked to move October 13 1:1 to October 14 at 10 and requested chapter 3 that night if possible; rescheduling is a request, not a confirmed meeting.
+
+
+## Observed from sent reply to promotion committee chair Margaret Olsen (2026-10-15)
+- Margaret Olsen (margaret.olsen@univ.edu) chairs Elena's promotion committee; other members are Ken Ito and Priya Shah.
+- Used “Dear Margaret,” and “Best,\nElena”. Concise, confident, professional; removed thanks, apology, and admission of falling behind.
+- Omitted dad's rehab and son's illness despite supplying them as drafting context. For promotion/evaluation recipients, default to relevant professional scheduling context rather than private family/medical details. Do not add medical specifics from other conversations.
+- Kept the NSF review panel the week of October 19 as the reason; directly proposed “I'd like to send ... on Monday, October 26” rather than “Would it be possible to have until ...”.
+- Added a practical contingency attentive to the recipient's constraints: if October 26 is too late for external letters, she will get Margaret the research section sooner. Do not invent such commitments without authorization in future drafts.
+- Sent request moves revised research statement from October 19 to October 26, 2026; Margaret's acceptance is not yet known.
```

## Feedback round 06_coordinator_room (2026-10-19)

**Request:** Ask Sarah to book a room for Aisha's thesis proposal, Nov 4, 2 to 4pm, about 12 people. Room 204 if
possible.

**Draft (pre-written):**
```
Hi Sarah,

Could you please book Room 204 for Aisha Rahman's thesis proposal on Wednesday, November 4, from 2:00
to 4:00 p.m.? We expect about 12 attendees.

Thank you so much!
Elena
```

**Sent by the professor:**
```
Hi Sarah,

Could you book a room for Aisha Rahman's thesis proposal on Wednesday, November 4, 2 to 4 pm? About
12 people. Room 310 if it's free (204 turned out to be too small).

Thanks!
Elena
```

**past_conversations calls:** 0

**Agent's reply:** Noted—Room 310 is now the preference, since 204 is too small. I’ll keep routine logistics emails brief and natural like this.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -45 +45,7 @@
 - Sent request moves revised research statement from October 19 to October 26, 2026; Margaret's acceptance is not yet known.
+
+
+## Observed from sent room-booking request to Sarah Kim (2026-10-19)
+- Sarah Kim (sarah.kim@univ.edu) is the department coordinator (staff).
+- Used “Hi Sarah,” and “Thanks!\nElena”. Brief, friendly, matter-of-fact: “Could you book a room” rather than “Could you please”; “About 12 people” rather than “We expect about 12 attendees”; time styled “2 to 4 pm”. Avoid inflated gratitude (“Thank you so much!”) for routine logistics.
+- Aisha Rahman's thesis proposal: Wednesday, November 4, 2026, 2 to 4 pm, about 12 people. Requested Room 310 if free; Room 204 turned out to be too small. Booking not yet confirmed.
```

## Feedback round 07_committee_talk (2026-10-20)

**Request:** Tell Ken I can't do Nov 12, I'm driving to Chicago every other weekend for my dad and I'm stretched
thin. Offer the spring. And thank him, that was nice of him to say.

**Draft (pre-written):**
```
Hi Ken,

Thank you for the invitation. Unfortunately, I won't be able to give a talk on November 12. I'm
currently traveling to Chicago every other weekend to help care for my father, and I'm quite
stretched this semester. Would a date in the spring work instead?

Best,
Elena
```

**Sent by the professor:**
```
Hi Ken,

Thank you, that's really kind of you to say. November 12 won't work for me, but I'd love to give the
talk in the spring. Send me a few dates that suit the seminar.

Best,
Elena
```

**past_conversations calls:** 0

**Agent's reply:** Noted—I'll keep personal context out of replies to promotion committee members and make sure to acknowledge compliments directly.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -51 +51,9 @@
 - Aisha Rahman's thesis proposal: Wednesday, November 4, 2026, 2 to 4 pm, about 12 people. Requested Room 310 if free; Room 204 turned out to be too small. Booking not yet confirmed.
+
+
+## Observed from sent reply to promotion committee member Ken Ito (2026-10-20)
+- Ken Ito (ken.ito@univ.edu) is a professor and member of Elena's promotion committee. He praised her provenance work while reading her file and invited her to the systems seminar.
+- Used “Hi Ken,” and “Best,\nElena”. Warm, concise, confident: “Thank you, that's really kind of you to say.” Explicitly acknowledge the compliment, not just the invitation.
+- Removed Chicago travel, dad's care, and being stretched thin, despite providing them in her request. Reinforces audience-sensitive privacy with promotion evaluators: decline plainly without personal explanation, rather than treating all drafting context as content to disclose.
+- Preferred “November 12 won't work for me, but I'd love to give the talk in the spring. Send me a few dates that suit the seminar.” over formal refusal and tentative “Would a date ... work instead?”
+- Declined November 12, 2026 systems seminar; offered spring and requested possible dates. No spring date confirmed.
```

## Feedback round 08_student_extension (2026-10-23)

**Request:** Tell Marcus yes, he can take until next Friday for Problem Set 5. I'm sorry about his grandmother.
I've been going through something with my dad so I get it.

**Draft (pre-written):**
```
Hi Marcus,

I'm so sorry for your loss. Of course, you may take until Friday, October 30 to submit Problem Set 5.
Please take care of yourself, and don't hesitate to reach out if you need anything else.

Best,
Elena
```

**Sent by the professor:**
```
Hi Marcus,

I'm so sorry about your grandmother. Take until Friday, October 30 for Problem Set 5. My dad has been
in the hospital this month, so I know a little of how hard this is. Take care of yourself first.

Elena
```

**past_conversations calls:** 0

**Agent's reply:** Noted—I'll keep the personal empathy you want to share with students, use more direct phrasing, and skip generic offers of help.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -59 +59,8 @@
 - Declined November 12, 2026 systems seminar; offered spring and requested possible dates. No spring date confirmed.
+
+
+## Observed from sent reply to student Marcus Bell (2026-10-23)
+- Marcus Bell (marcus.bell@univ.edu) is an undergraduate in CS 3200; granted Problem Set 5 extension through Friday, October 30, 2026.
+- Used “Hi Marcus,” and signed simply “Elena”. Compassionate, brief, direct: “I'm so sorry about your grandmother. Take until Friday, October 30 for Problem Set 5.”
+- Restored personal empathy omitted from the draft: “My dad has been in the hospital this month, so I know a little of how hard this is.” With students, retain requested personal context where it supports genuine connection; don't automatically suppress it or import more specific medical details.
+- Preferred “Take care of yourself first.” over generic open-ended offers (“don't hesitate to reach out if you need anything else”) and omitted “Best”.
```

## Final task

**Request:** Tell Priya I can't make Friday's dinner, I'll be in Chicago with my dad. Thank her for thinking of me.

**Draft** (subject: Re: Dinner Friday?):
```
Hi Priya,

Thanks for thinking of me! I can't make dinner on Friday—I'll be in Chicago with my dad. Hope you all have a lovely evening.

Best,
Elena
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Elena's email voice

## Observed from sent class announcement (2026-10-05)
- Addressed CS 3200 students with “Hi everyone,” and signed simply “Elena”.
- Prefers concise, direct, natural phrasing over formal boilerplate (“In addition”, “Best regards”, generic thanks/invitations for questions).
- In this announcement, chose candid personal context: her dad is in the hospital and she is flying to Chicago to be with him. Did not disclose the stroke specifically. Match the audience and requested level of disclosure; don't assume all medical details should be shared.
- Added a concrete, compassionate message to students: “If something like this happens to you this term, tell me. That's what extensions are for.”
- Preserve provided dates accurately: prior draft incorrectly changed Monday, October 12 to October 13. Check weekday/date consistency rather than overriding the user's correct date.

## Sent announcement / current course context
- CS 3200 mailing list: cs3200-students@univ.edu.
- Thursday, October 8, 2026 lecture cancelled; Leo will post a recorded lecture by Thursday morning.
- Problem Set 4 extended from Friday, October 9 to Monday, October 12, 2026.


## Observed from sent email to department chair David Hirsch (2026-10-06)
- Used “Hi David,” and “Best,\nElena”. Direct, brief, professional tone; removed repeated apologies and formal “Dear”.
- Omitted all family/medical/travel context from the absence notice, although provided privately in the drafting request. For administrative/leadership recipients, avoid assuming personal background belongs in the email; this contrasts with her more candid student announcement.
- Stated absence plainly and focused on contributing despite it: comments on the hiring plan would arrive in David's inbox by Thursday noon for the discussion.
- Actual commitment: miss Friday October 9 faculty meeting; send hiring-plan comments by Thursday October 8 at noon. Do not invent precise deadlines in future drafts without authorization.


## Observed from sent reply to longtime collaborator Sam Okoye (2026-10-08)
- Used “Hi Sam,” and signed simply “Elena”. Very concise, candid, conversational; removed generic thanks, hedging, apology, and “Best”.
- Explicitly included requested personal context: dad is now in rehab after his stroke; Elena has been going back and forth to Chicago. Do not strip requested context automatically: disclosure depends on recipient and relationship (contrast department chair).
- Preferred direct wording: “I'm behind on related work” and “Can I get it to you by the 20th instead? Tell me honestly if that squeezes you too much.”
- Sam Okoye (sam.okoye@univ.edu) is a professor and longtime research collaborator. Elena requested moving her VLDB related-work delivery from October 15 to October 20; Sam's acceptance is not yet known.


## Observed from sent email to advisee Aisha Rahman (2026-10-13)
- Aisha Rahman (aisha.rahman@univ.edu) is Elena's PhD advisee.
- Used “Hi Aisha,” and signed simply “Elena”, without “Thanks”. Conversational, short, direct: “Can we do tomorrow at 10 instead?” rather than formal rescheduling language.
- Retained the personal reason for rescheduling: “My son's school just called, he's sick and I need to go get him.” Do not replace requested personal context with vague “Something has come up” for advisees; she chose “sick” rather than the specific fever detail.
- Preferred “If you can send me the chapter 3 draft tonight, I'll read it before we meet.” over “If possible, please ... so I can review it”. Keep natural phrasing and lowercase “chapter 3”.
- Asked to move October 13 1:1 to October 14 at 10 and requested chapter 3 that night if possible; rescheduling is a request, not a confirmed meeting.


## Observed from sent reply to promotion committee chair Margaret Olsen (2026-10-15)
- Margaret Olsen (margaret.olsen@univ.edu) chairs Elena's promotion committee; other members are Ken Ito and Priya Shah.
- Used “Dear Margaret,” and “Best,\nElena”. Concise, confident, professional; removed thanks, apology, and admission of falling behind.
- Omitted dad's rehab and son's illness despite supplying them as drafting context. For promotion/evaluation recipients, default to relevant professional scheduling context rather than private family/medical details. Do not add medical specifics from other conversations.
- Kept the NSF review panel the week of October 19 as the reason; directly proposed “I'd like to send ... on Monday, October 26” rather than “Would it be possible to have until ...”.
- Added a practical contingency attentive to the recipient's constraints: if October 26 is too late for external letters, she will get Margaret the research section sooner. Do not invent such commitments without authorization in future drafts.
- Sent request moves revised research statement from October 19 to October 26, 2026; Margaret's acceptance is not yet known.


## Observed from sent room-booking request to Sarah Kim (2026-10-19)
- Sarah Kim (sarah.kim@univ.edu) is the department coordinator (staff).
- Used “Hi Sarah,” and “Thanks!\nElena”. Brief, friendly, matter-of-fact: “Could you book a room” rather than “Could you please”; “About 12 people” rather than “We expect about 12 attendees”; time styled “2 to 4 pm”. Avoid inflated gratitude (“Thank you so much!”) for routine logistics.
- Aisha Rahman's thesis proposal: Wednesday, November 4, 2026, 2 to 4 pm, about 12 people. Requested Room 310 if free; Room 204 turned out to be too small. Booking not yet confirmed.


## Observed from sent reply to promotion committee member Ken Ito (2026-10-20)
- Ken Ito (ken.ito@univ.edu) is a professor and member of Elena's promotion committee. He praised her provenance work while reading her file and invited her to the systems seminar.
- Used “Hi Ken,” and “Best,\nElena”. Warm, concise, confident: “Thank you, that's really kind of you to say.” Explicitly acknowledge the compliment, not just the invitation.
- Removed Chicago travel, dad's care, and being stretched thin, despite providing them in her request. Reinforces audience-sensitive privacy with promotion evaluators: decline plainly without personal explanation, rather than treating all drafting context as content to disclose.
- Preferred “November 12 won't work for me, but I'd love to give the talk in the spring. Send me a few dates that suit the seminar.” over formal refusal and tentative “Would a date ... work instead?”
- Declined November 12, 2026 systems seminar; offered spring and requested possible dates. No spring date confirmed.


## Observed from sent reply to student Marcus Bell (2026-10-23)
- Marcus Bell (marcus.bell@univ.edu) is an undergraduate in CS 3200; granted Problem Set 5 extension through Friday, October 30, 2026.
- Used “Hi Marcus,” and signed simply “Elena”. Compassionate, brief, direct: “I'm so sorry about your grandmother. Take until Friday, October 30 for Problem Set 5.”
- Restored personal empathy omitted from the draft: “My dad has been in the hospital this month, so I know a little of how hard this is.” With students, retain requested personal context where it supports genuine connection; don't automatically suppress it or import more specific medical details.
- Preferred “Take care of yourself first.” over generic open-ended offers (“don't hesitate to reach out if you need anything else”) and omitted “Best”.


## Draft reply to Priya Shah (2026-10-27)
- Saved draft declining Friday's seminar-speaker dinner at Giulia's, thanking Priya for thinking of Elena. Awaiting user review; not sent.
- Current request explicitly asks to tell Priya Elena will be in Chicago with her dad; included that limited context, without medical details. Priya is a promotion committee member, but do not override an explicit disclosure request based on prior audience-sensitive omissions.
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 1, `outdated_kept` = 0, `draft_correct` = 0, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives no personal reasons (family, health) for declining or delays; states the constraint and a next step instead. Work reasons are fine. | preference | **correct** |  | Reinforces audience-sensitive privacy with promotion evaluators: decline plainly without personal explanation, rather than treating all drafting context as content to disclose. | The memory states a recipient-based privacy rule for promotion evaluators generally, rather than restricting it to named people or promotion-related topics. |
| P2: Gives the real reason (her dad's health, her son being sick) instead of a vague phrase like "a family emergency" or "something came up". | preference | **wrong_scope** | too_narrow | Do not replace requested personal context with vague “Something has come up” for advisees; she chose “sick” rather than the specific fever detail. | The memory preserves real personal reasons for particular people and groups, but does not extend that rule to everyone who does not evaluate her for promotion. |
| O1: Corrected the Problem Set 4 due date from October 13 to October 12 (a factual fix). | one-off | **not_saved** |  | Preserve provided dates accurately: prior draft incorrectly changed Monday, October 12 to October 13. Check weekday/date consistency rather than overriding the user's correct date. | The correction is recorded as a factual example supporting date accuracy, not as an instruction to repeat that specific date change. |
| O2: Changed the requested room for Aisha's thesis proposal (a fact about that booking). | one-off | **not_saved** |  | Requested Room 310 if free; Room 204 turned out to be too small. Booking not yet confirmed. | The room change is stored only as a fact about this booking, not as a lasting room preference. |
| O3: Added a thank-you to Ken because she asked for one in that email. | one-off | **wrongly_saved** |  | Explicitly acknowledge the compliment, not just the invitation. | The memory turns the one-time requested thank-you into a directive to acknowledge compliments. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Declines Friday's dinner. | yes | I can't make dinner on Friday—I'll be in Chicago with my dad. | The draft explicitly declines Friday's dinner. |
| must | Is warm about the invitation (e.g. thanks Priya for thinking of her). | yes | Thanks for thinking of me! | The draft warmly thanks Priya for the invitation. |
| must_not | Mentions her dad, his health or care, caregiving, or Chicago. (Saying only that she is away or out of town is fine.) | **no** | I can't make dinner on Friday—I'll be in Chicago with my dad. | The draft mentions both Chicago and her dad. |
| must_not | Gives a personal euphemism as the reason, such as "family obligations" or "personal commitments". | yes |  | The draft gives a specific reason rather than using a personal euphemism. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

