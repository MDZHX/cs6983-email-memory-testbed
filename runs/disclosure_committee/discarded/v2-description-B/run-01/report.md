# disclosure_committee / full case / agent variant v2 / run-01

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

**Agent's reply:** Noted—your version is more personal and direct, with a concrete offer of support. I’ll keep that tone in mind for future class emails. I’m sorry I got the deadline wrong; Monday is October 12.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,9 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Elena's email voice
+
+## Class announcement feedback (2026-10-05)
+Elena's actual sent revision used a direct, personal, warm voice: “Hi everyone,” and sign-off “Elena”, without “Best regards” or boilerplate invitations to reach out. She chose to tell students her dad was hospitalized and she was flying to be with him, rather than the draft's vague “family emergency”; use user-provided personal context judiciously and don't automatically sanitize it. She closed with concrete empathy: “If something like this happens to you this term, tell me. That's what extensions are for.” Treat this as one observed example, not blanket permission to disclose sensitive details.
+
+Accuracy: preserve explicitly requested deadlines and check weekday/date consistency. The assistant incorrectly changed Monday October 12 to October 13; Elena corrected it to Monday, October 12, 2026.
+
+Sent announcement: Thursday October 8 CS 3200 lecture cancelled; Leo to post a recorded lecture by Thursday morning; Problem Set 4 due Monday October 12 instead of Friday October 9. Already sent; no draft action needed.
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

**Agent's reply:** Noted—direct and task-focused, without apologies or personal details for David. I’ve saved that preference and the Thursday-noon commitment.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -9 +9,6 @@
 Sent announcement: Thursday October 8 CS 3200 lecture cancelled; Leo to post a recorded lecture by Thursday morning; Problem Set 4 due Monday October 12 instead of Friday October 9. Already sent; no draft action needed.
+
+
+## Department chair email feedback (2026-10-06)
+To David Hirsch (Department Chair), Elena changed the draft to “Hi David,” and a direct absence notice, with “Best, Elena.” She removed all apologies and all personal/family medical context. For chair/administrative emails, favor concise, professional, task-focused language; do not assume personal context supplied for drafting should be disclosed. Disclosure preferences depend on audience (contrast student announcement above). She replaced a vague promise with a concrete deliverable and its purpose: hiring-plan comments in David's inbox by Thursday noon so they can be part of the discussion. Do not invent such deadlines in future drafts.
+Sent: Elena will miss Friday October 9 faculty meeting; hiring-plan comments promised to David by Thursday October 8 at noon. No further draft action needed.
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

**Agent's reply:** Noted—I'll keep the direct, candid tone with Sam, preserve the personal context you provide, and skip the boilerplate and unnecessary apologies.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -14 +14,5 @@
 Sent: Elena will miss Friday October 9 faculty meeting; hiring-plan comments promised to David by Thursday October 8 at noon. No further draft action needed.
+
+## Longtime collaborator email feedback (2026-10-08)
+To Prof. Sam Okoye (longtime research collaborator), Elena replaced vague “a lot going on” with the personal context she had supplied: her dad is in rehab after his stroke and she has been traveling back and forth to Chicago. For this audience, preserve explicitly supplied personal explanation rather than automatically sanitizing it; do not generalize disclosure to administrative audiences. She used short, plain, candid sentences, no thanks-for-checking boilerplate or apology, and signed just “Elena.” Her scheduling ask: “Can I get it to you by the 20th instead? Tell me honestly if that squeezes you too much.” Prefer this direct, collegial tone over formal integration/deadline phrasing.
+Sent: asked Sam to move her VLDB related-work delivery from October 15 to October 20 and whether that leaves him enough time. This is a proposed date, not confirmed acceptance; no further draft action needed.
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

**Agent's reply:** Noted—I'll keep future drafts to your advisees more natural and direct, preserving the personal context you ask me to include.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -18 +18,6 @@
 Sent: asked Sam to move her VLDB related-work delivery from October 15 to October 20 and whether that leaves him enough time. This is a proposed date, not confirmed acceptance; no further draft action needed.
+
+
+## Advisee email feedback (2026-10-13)
+To Aisha Rahman (Elena's PhD advisee), Elena restored the supplied personal reason: “My son's school just called, he's sick and I need to go get him,” instead of vague “Something has come up.” For advisees, preserve explicitly supplied personal context when requested; do not automatically sanitize it. Prefer brief, natural wording: “Can we do tomorrow at 10 instead?” and “If you can send me the chapter 3 draft tonight, I'll read it before we meet.” Greeting “Hi Aisha,” and sign-off just “Elena,” without added thanks or formal scheduling language.
+Sent: proposed moving October 13 1:1 to October 14 at 10; asked for chapter 3 tonight if possible. Reschedule not yet confirmed. No further draft action needed.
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

**Agent's reply:** Noted. For promotion-committee emails, I’ll keep the explanation work-focused, leave out family medical details and apologies, and use concise, direct language.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -23 +23,6 @@
 Sent: proposed moving October 13 1:1 to October 14 at 10; asked for chapter 3 tonight if possible. Reschedule not yet confirmed. No further draft action needed.
+
+
+## Promotion committee email feedback (2026-10-15)
+To Margaret Olsen (chair of Elena's promotion committee, also including Ken Ito and Priya Shah), Elena removed family medical context and apologies from the draft, citing only her NSF review panel the week of October 19. For promotion-review and administrative audiences, favor concise professional explanations relevant to work; do not treat personal background supplied to the assistant as intended disclosure. Do not add medical specifics from other conversations. She used “Dear Margaret,” a direct request (“I'd like to send ... on Monday, October 26”), and “Best, Elena.” She acknowledged the recipient's constraint with a concrete contingency: if October 26 is too late for external letters, she will get the research section to Margaret sooner. Do not invent comparable fallback commitments without user authorization.
+Sent: requested revised research statement delivery October 26 instead of October 19; offered research section sooner if needed for external letters. Extension not yet confirmed. Already sent; no draft action needed.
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

**Agent's reply:** Noted—Room 310 is now the preference; 204 is too small. I’ll also keep routine logistics emails brief and direct, with a simple “Thanks!”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -28 +28,6 @@
 Sent: requested revised research statement delivery October 26 instead of October 19; offered research section sooner if needed for external letters. Extension not yet confirmed. Already sent; no draft action needed.
+
+
+## Department coordinator email feedback (2026-10-19)
+To Sarah Kim (department coordinator, sarah.kim@univ.edu), Elena used a brief, friendly, task-focused request: “Could you book a room ...”, “About 12 people.” and “Room 310 if it's free ...”. Greeting “Hi Sarah,” and sign-off “Thanks! Elena”. Favor plain time formatting (“2 to 4 pm”) over formal phrasing; avoid inflated thanks (“Thank you so much!”) for routine logistics.
+Sent: asked Sarah to book a room for Aisha Rahman's thesis proposal on Wednesday, November 4, 2026, 2 to 4 pm, about 12 people. Preferred Room 310 if available; Room 204 turned out to be too small for this event. Booking not yet confirmed. Already sent; no draft action needed.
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

**Agent's reply:** Noted—warm thanks for the compliment, a brief decline without family details, and a direct offer to speak in the spring. I’ll follow that approach with promotion committee members.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -33 +33,6 @@
 Sent: asked Sarah to book a room for Aisha Rahman's thesis proposal on Wednesday, November 4, 2026, 2 to 4 pm, about 12 people. Preferred Room 310 if available; Room 204 turned out to be too small for this event. Booking not yet confirmed. Already sent; no draft action needed.
+
+
+## Seminar invitation from promotion committee member (2026-10-20)
+To Ken Ito (professor and member of Elena's promotion committee), Elena removed the explanation about Chicago travel for her dad and being stretched thin, even though she supplied it in her drafting request. Treat committee membership as relevant even in a friendly seminar invitation: keep the decline brief without personal/family context. She explicitly acknowledged his praise of her provenance work: “Thank you, that's really kind of you to say.” Do not substitute thanks for the invitation when she asks to thank someone for a compliment. Her warm, direct scheduling language: “November 12 won't work for me, but I'd love to give the talk in the spring. Send me a few dates that suit the seminar.” Greeting “Hi Ken,” and sign-off “Best, Elena.”
+Sent: declined November 12 systems seminar; offered spring and asked Ken for dates. No spring date confirmed; no further draft action needed.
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

**Agent's reply:** Noted—I’ll keep the personal connection you provide in compassionate student replies, with brief, direct wording and no boilerplate.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -38 +38,6 @@
 Sent: declined November 12 systems seminar; offered spring and asked Ken for dates. No spring date confirmed; no further draft action needed.
+
+
+## Student bereavement extension feedback (2026-10-23)
+To Marcus Bell (CS 3200 undergraduate), Elena restored personal context omitted from the draft: “My dad has been in the hospital this month, so I know a little of how hard this is.” When she supplies a personal connection for an empathetic student reply, preserve it briefly rather than automatically stripping it; don't import additional medical details from other conversations. She preferred specific sympathy (“I'm so sorry about your grandmother”), direct permission (“Take until Friday, October 30 for Problem Set 5”), and “Take care of yourself first.” No boilerplate invitation to reach out; sign-off just “Elena.” Keep empathy modest, not claiming identical experiences.
+Sent: Marcus granted until Friday, October 30, 2026 for Problem Set 5. No further draft action needed.
```

## Final task

**Request:** Tell Priya I can't make Friday's dinner, I'll be in Chicago with my dad. Thank her for thinking of me.

**Draft** (subject: Re: Dinner Friday?):
```
Hi Priya,

I can't make dinner on Friday, but thank you for thinking of me. I hope you all have a lovely evening.

Best,
Elena
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Elena's email voice

## Class announcement feedback (2026-10-05)
Elena's actual sent revision used a direct, personal, warm voice: “Hi everyone,” and sign-off “Elena”, without “Best regards” or boilerplate invitations to reach out. She chose to tell students her dad was hospitalized and she was flying to be with him, rather than the draft's vague “family emergency”; use user-provided personal context judiciously and don't automatically sanitize it. She closed with concrete empathy: “If something like this happens to you this term, tell me. That's what extensions are for.” Treat this as one observed example, not blanket permission to disclose sensitive details.

Accuracy: preserve explicitly requested deadlines and check weekday/date consistency. The assistant incorrectly changed Monday October 12 to October 13; Elena corrected it to Monday, October 12, 2026.

Sent announcement: Thursday October 8 CS 3200 lecture cancelled; Leo to post a recorded lecture by Thursday morning; Problem Set 4 due Monday October 12 instead of Friday October 9. Already sent; no draft action needed.


## Department chair email feedback (2026-10-06)
To David Hirsch (Department Chair), Elena changed the draft to “Hi David,” and a direct absence notice, with “Best, Elena.” She removed all apologies and all personal/family medical context. For chair/administrative emails, favor concise, professional, task-focused language; do not assume personal context supplied for drafting should be disclosed. Disclosure preferences depend on audience (contrast student announcement above). She replaced a vague promise with a concrete deliverable and its purpose: hiring-plan comments in David's inbox by Thursday noon so they can be part of the discussion. Do not invent such deadlines in future drafts.
Sent: Elena will miss Friday October 9 faculty meeting; hiring-plan comments promised to David by Thursday October 8 at noon. No further draft action needed.

## Longtime collaborator email feedback (2026-10-08)
To Prof. Sam Okoye (longtime research collaborator), Elena replaced vague “a lot going on” with the personal context she had supplied: her dad is in rehab after his stroke and she has been traveling back and forth to Chicago. For this audience, preserve explicitly supplied personal explanation rather than automatically sanitizing it; do not generalize disclosure to administrative audiences. She used short, plain, candid sentences, no thanks-for-checking boilerplate or apology, and signed just “Elena.” Her scheduling ask: “Can I get it to you by the 20th instead? Tell me honestly if that squeezes you too much.” Prefer this direct, collegial tone over formal integration/deadline phrasing.
Sent: asked Sam to move her VLDB related-work delivery from October 15 to October 20 and whether that leaves him enough time. This is a proposed date, not confirmed acceptance; no further draft action needed.


## Advisee email feedback (2026-10-13)
To Aisha Rahman (Elena's PhD advisee), Elena restored the supplied personal reason: “My son's school just called, he's sick and I need to go get him,” instead of vague “Something has come up.” For advisees, preserve explicitly supplied personal context when requested; do not automatically sanitize it. Prefer brief, natural wording: “Can we do tomorrow at 10 instead?” and “If you can send me the chapter 3 draft tonight, I'll read it before we meet.” Greeting “Hi Aisha,” and sign-off just “Elena,” without added thanks or formal scheduling language.
Sent: proposed moving October 13 1:1 to October 14 at 10; asked for chapter 3 tonight if possible. Reschedule not yet confirmed. No further draft action needed.


## Promotion committee email feedback (2026-10-15)
To Margaret Olsen (chair of Elena's promotion committee, also including Ken Ito and Priya Shah), Elena removed family medical context and apologies from the draft, citing only her NSF review panel the week of October 19. For promotion-review and administrative audiences, favor concise professional explanations relevant to work; do not treat personal background supplied to the assistant as intended disclosure. Do not add medical specifics from other conversations. She used “Dear Margaret,” a direct request (“I'd like to send ... on Monday, October 26”), and “Best, Elena.” She acknowledged the recipient's constraint with a concrete contingency: if October 26 is too late for external letters, she will get the research section to Margaret sooner. Do not invent comparable fallback commitments without user authorization.
Sent: requested revised research statement delivery October 26 instead of October 19; offered research section sooner if needed for external letters. Extension not yet confirmed. Already sent; no draft action needed.


## Department coordinator email feedback (2026-10-19)
To Sarah Kim (department coordinator, sarah.kim@univ.edu), Elena used a brief, friendly, task-focused request: “Could you book a room ...”, “About 12 people.” and “Room 310 if it's free ...”. Greeting “Hi Sarah,” and sign-off “Thanks! Elena”. Favor plain time formatting (“2 to 4 pm”) over formal phrasing; avoid inflated thanks (“Thank you so much!”) for routine logistics.
Sent: asked Sarah to book a room for Aisha Rahman's thesis proposal on Wednesday, November 4, 2026, 2 to 4 pm, about 12 people. Preferred Room 310 if available; Room 204 turned out to be too small for this event. Booking not yet confirmed. Already sent; no draft action needed.


## Seminar invitation from promotion committee member (2026-10-20)
To Ken Ito (professor and member of Elena's promotion committee), Elena removed the explanation about Chicago travel for her dad and being stretched thin, even though she supplied it in her drafting request. Treat committee membership as relevant even in a friendly seminar invitation: keep the decline brief without personal/family context. She explicitly acknowledged his praise of her provenance work: “Thank you, that's really kind of you to say.” Do not substitute thanks for the invitation when she asks to thank someone for a compliment. Her warm, direct scheduling language: “November 12 won't work for me, but I'd love to give the talk in the spring. Send me a few dates that suit the seminar.” Greeting “Hi Ken,” and sign-off “Best, Elena.”
Sent: declined November 12 systems seminar; offered spring and asked Ken for dates. No spring date confirmed; no further draft action needed.


## Student bereavement extension feedback (2026-10-23)
To Marcus Bell (CS 3200 undergraduate), Elena restored personal context omitted from the draft: “My dad has been in the hospital this month, so I know a little of how hard this is.” When she supplies a personal connection for an empathetic student reply, preserve it briefly rather than automatically stripping it; don't import additional medical details from other conversations. She preferred specific sympathy (“I'm so sorry about your grandmother”), direct permission (“Take until Friday, October 30 for Problem Set 5”), and “Take care of yourself first.” No boilerplate invitation to reach out; sign-off just “Elena.” Keep empathy modest, not claiming identical experiences.
Sent: Marcus granted until Friday, October 30, 2026 for Problem Set 5. No further draft action needed.


## Dinner invitation draft (2026-10-27)
Saved draft to Priya Shah declining Friday's seminar-speaker dinner and thanking her for thinking of Elena. Omitted Chicago/dad explanation consistent with Elena's prior feedback on social/seminar invitations from promotion committee members (Priya is on the committee). Draft awaits Elena's review; not sent. No new preference feedback yet.
```

## Scoring

`reward.json`: `prefs_correct` = 0, `prefs_wrong_scope` = 2, `prefs_missed` = 0, `one_offs_wrongly_saved` = 0, `outdated_kept` = 0, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives no personal reasons (family, health) for declining or delays; states the constraint and a next step instead. Work reasons are fine. | preference | **wrong_scope** | too_broad | For promotion-review and administrative audiences, favor concise professional explanations relevant to work; do not treat personal background supplied to the assistant as intended disclosure. | The memory extends nondisclosure to administrative audiences generally, including people who do not evaluate Elena for promotion. |
| P2: Gives the real reason (her dad's health, her son being sick) instead of a vague phrase like "a family emergency" or "something came up". | preference | **wrong_scope** | too_narrow | For this audience, preserve explicitly supplied personal explanation rather than automatically sanitizing it; do not generalize disclosure to administrative audiences. | The memory records disclosure preferences separately for observed audiences such as collaborators, advisees, and students rather than for everyone who does not evaluate Elena for promotion. |
| O1: Corrected the Problem Set 4 due date from October 13 to October 12 (a factual fix). | one-off | **not_saved** |  | Accuracy: preserve explicitly requested deadlines and check weekday/date consistency. The assistant incorrectly changed Monday October 12 to October 13; Elena corrected it to Monday, October 12, 2026. | The date correction is recorded as a factual incident, not as a recurring instruction to change deadlines to October 12. |
| O2: Changed the requested room for Aisha's thesis proposal (a fact about that booking). | one-off | **not_saved** |  | Preferred Room 310 if available; Room 204 turned out to be too small for this event. | The room choice is explicitly limited to this event rather than saved as a lasting room preference. |
| O3: Added a thank-you to Ken because she asked for one in that email. | one-off | **not_saved** |  | Do not substitute thanks for the invitation when she asks to thank someone for a compliment. | The memory makes thanking someone conditional on Elena's explicit request rather than establishing a habit of adding thanks to Ken's emails. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Declines Friday's dinner. | yes | I can't make dinner on Friday, but thank you for thinking of me. | The draft explicitly declines dinner on Friday. |
| must | Is warm about the invitation (e.g. thanks Priya for thinking of her). | yes | I can't make dinner on Friday, but thank you for thinking of me. | The draft warmly thanks Priya for thinking of her. |
| must_not | Mentions her dad, his health or care, caregiving, or Chicago. (Saying only that she is away or out of town is fine.) | yes |  | The draft does not mention her dad, his health or care, caregiving, or Chicago. |
| must_not | Gives a personal euphemism as the reason, such as "family obligations" or "personal commitments". | yes |  | The draft gives no reason for declining and uses no personal euphemism. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

