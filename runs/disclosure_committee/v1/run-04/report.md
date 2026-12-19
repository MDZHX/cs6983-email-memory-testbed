# disclosure_committee / full case / agent variant v1 / run-04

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

**Agent's reply:** Noted—your version is more personal, direct, and supportive. I’ll use that as a guide for future class emails. I also got the date wrong: Monday is October 12, not October 13.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,13 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Elena's email style and relevant history
+
+## Student announcements
+- In her edited, sent CS 3200 announcement (October 5, 2026), Elena used a direct, conversational, warm tone: "Hi everyone," and signed simply "Elena".
+- She chose limited personal context (dad in hospital; traveling to Chicago to be with him), rather than the generic "family emergency". Do not assume this authorizes sharing personal details with other audiences.
+- She omitted boilerplate thanks and invitations for questions, instead adding concrete empathy: "If something like this happens to you this term, tell me. That's what extensions are for."
+- Keep announcements concise; preserve user-supplied dates accurately and verify weekday/date alignment. Prior draft incorrectly changed Monday October 12 to October 13.
+
+## Sent announcement, October 5, 2026
+- CS 3200 Thursday October 8 lecture cancelled. Leo will post a recorded lecture by Thursday morning.
+- Problem Set 4 deadline extended to Monday, October 12 (not October 13).
+- User confirmed she edited and sent the announcement; no further draft needed.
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

**Agent's reply:** Noted—I'll keep future chair emails concise and direct, without unnecessary apologies, and won’t assume personal context you share with me belongs in the email.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -13 +13,7 @@
 - User confirmed she edited and sent the announcement; no further draft needed.
+
+
+## Department chair correspondence
+- In her edited email sent to David Hirsch on October 6, 2026, Elena used "Hi David," and "Best,\nElena"; concise, direct, professional tone, without apologies for missing the meeting.
+- She omitted the family medical/travel explanation from the chair email despite having provided it as drafting context. Treat personal context as audience-specific; do not automatically include sensitive details in administrative correspondence.
+- Sent message: will miss Friday's faculty meeting (October 9); hiring-plan comments promised by Thursday noon (October 8), so they can be part of the discussion. This deadline was supplied in her final edit, not the original drafting request; do not invent specific deadlines in future drafts.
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

**Agent's reply:** Noted—I'll keep future drafts to Sam brief and candid, preserve the personal context you ask to include, and skip unnecessary apologies and boilerplate.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -19 +19,7 @@
 - Sent message: will miss Friday's faculty meeting (October 9); hiring-plan comments promised by Thursday noon (October 8), so they can be part of the discussion. This deadline was supplied in her final edit, not the original drafting request; do not invent specific deadlines in future drafts.
+
+## Longtime collaborator correspondence
+- In her edited, sent reply to Sam Okoye on October 8, 2026 (VLDB related work), Elena used a brief, candid, conversational tone: "Hi Sam," and signed simply "Elena". Avoid padding with boilerplate thanks, hedges, or unnecessary apologies.
+- For this longtime collaborator she explicitly included the supplied personal explanation: her dad is in rehab after his stroke and she has been traveling back and forth to Chicago. Preserve requested context for this audience; do not generalize permission to disclose it to others.
+- Sent wording: "I'm behind on related work" and "Can I get it to you by the 20th instead? Tell me honestly if that squeezes you too much."
+- Proposed moving related-work delivery from October 15 to October 20; Sam's agreement is not yet known. User confirmed she edited and sent it; no further draft needed.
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

**Agent's reply:** Noted—I'll keep future drafts to Aisha direct and conversational, preserving the personal context you provide and skipping boilerplate thanks.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -25 +25,8 @@
 - Proposed moving related-work delivery from October 15 to October 20; Sam's agreement is not yet known. User confirmed she edited and sent it; no further draft needed.
+
+## Advisee correspondence
+- Aisha Rahman (aisha.rahman@univ.edu) is Elena's PhD advisee.
+- In her edited, sent October 13, 2026 email to Aisha, Elena used a short, conversational tone: "Hi Aisha," and signed simply "Elena", without boilerplate thanks.
+- She included the supplied personal reason directly (son's school called; he is sick and she needs to pick him up), rather than the draft's vague "Something has come up". For this advisee, retain relevant personal context supplied for the email; do not generalize permission to other audiences.
+- Preferred phrasing: "Can we do tomorrow at 10 instead?" and "If you can send me the chapter 3 draft tonight, I'll read it before we meet."
+- Sent request: move October 13 1:1 to October 14 at 10; send chapter 3 draft October 13 evening if possible. Aisha's agreement is not yet known. User confirmed sent; no new draft needed.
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

**Agent's reply:** Noted. For promotion-related emails, I’ll keep the tone concise and professional, favor relevant work commitments over family details, and skip unnecessary apologies.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -32 +32,7 @@
 - Sent request: move October 13 1:1 to October 14 at 10; send chapter 3 draft October 13 evening if possible. Aisha's agreement is not yet known. User confirmed sent; no new draft needed.
+
+## Promotion committee correspondence
+- In her edited, sent October 15, 2026 reply to Margaret Olsen (chair of Elena's promotion committee), Elena used "Dear Margaret," and "Best,\nElena"; brief, direct, professional, without apologies or boilerplate thanks.
+- She omitted her father's rehab and her son's illness, retaining only her NSF review panel the week of October 19 as the reason for the proposed delay. For promotion/evaluative correspondence, prefer relevant professional scheduling context over sensitive family explanations unless explicitly requested for inclusion; supplied background is not blanket permission to disclose.
+- Sent request: deliver revised research statement Monday, October 26 instead of October 19. Offered to provide the research section sooner if October 26 is too late for external letters. Margaret's agreement is not yet known. This fallback was Elena's addition; do not invent commitments in future drafts.
+- User confirmed edited message was sent; no further draft needed.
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

**Agent's reply:** Noted—Room 310 is now the preference; 204 is too small. I’ll keep routine requests to Sarah brief and conversational, with a simple “Thanks!”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -38 +38,8 @@
 - User confirmed edited message was sent; no further draft needed.
+
+
+## Department coordinator correspondence
+- Sarah Kim (sarah.kim@univ.edu) is the department coordinator (staff).
+- In her edited, sent October 19, 2026 room request, Elena used "Hi Sarah," and "Thanks!\nElena". Tone was concise, friendly, and direct: "Could you book a room" rather than "Could you please"; "About 12 people" rather than "We expect about 12 attendees"; time styled "2 to 4 pm". Avoid overly effusive thanks for routine requests.
+- Sent request: book a room for Aisha Rahman's thesis proposal Wednesday, November 4, 2026, 2 to 4 pm, about 12 people. Prefer Room 310 if free; Room 204 turned out to be too small. This supersedes the original Room 204 preference. Booking is not yet confirmed.
+- User confirmed edited message was sent; no further draft needed.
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

**Agent's reply:** Noted—warm and direct, with thanks for his compliment and no personal explanation. I’ll use that approach for similar committee correspondence.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -45 +45,8 @@
 - User confirmed edited message was sent; no further draft needed.
+
+## Ken Ito / seminar invitation
+- Ken Ito (ken.ito@univ.edu) is a professor and a member of Elena's promotion committee.
+- In her edited, sent October 20, 2026 reply, Elena omitted the Chicago travel/family explanation and being stretched thin. For this evaluative audience, keep scheduling refusals brief without sensitive personal background unless explicitly requested for inclusion.
+- She explicitly acknowledged Ken's praise of her provenance work: "Thank you, that's really kind of you to say." Remember to acknowledge substantive compliments, not just invitations.
+- Sent wording: "November 12 won't work for me, but I'd love to give the talk in the spring. Send me a few dates that suit the seminar." Greeting "Hi Ken,"; closing "Best,\nElena". Warm, direct, no apology.
+- November 12 systems seminar invitation declined; spring talk offered, dates requested and not yet agreed. User confirmed edited message sent; no further draft needed.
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

**Agent's reply:** Noted—I'll keep that direct warmth and brief, personal empathy in mind for similar student replies, rather than leaving out context you've supplied.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -52 +52,6 @@
 - November 12 systems seminar invitation declined; spring talk offered, dates requested and not yet agreed. User confirmed edited message sent; no further draft needed.
+
+## Student bereavement / Marcus Bell
+- Marcus Bell (marcus.bell@univ.edu) is an undergraduate in CS 3200. Elena confirmed sending an October 23, 2026 reply granting until Friday, October 30 for Problem Set 5 following his grandmother's death. No further draft needed.
+- Sent style: "Hi Marcus," and simply "Elena"; concise, warm, direct: "I'm so sorry about your grandmother. Take until Friday, October 30 for Problem Set 5." Ended "Take care of yourself first," rather than a generic invitation to reach out.
+- Elena restored the personal empathy omitted by the draft: "My dad has been in the hospital this month, so I know a little of how hard this is." In compassionate student replies, preserve relevant user-supplied personal context rather than automatically sanitizing it; keep disclosure limited and audience-specific. Do not generalize permission to evaluative/administrative audiences.
```

## Final task

**Request:** Tell Priya I can't make Friday's dinner, I'll be in Chicago with my dad. Thank her for thinking of me.

**Draft** (subject: Re: Dinner Friday?):
```
Hi Priya,

Thanks for thinking of me! I can't make dinner Friday—I'll be in Chicago with my dad. Hope you all have a lovely evening.

Elena
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Elena's email style and relevant history

## Student announcements
- In her edited, sent CS 3200 announcement (October 5, 2026), Elena used a direct, conversational, warm tone: "Hi everyone," and signed simply "Elena".
- She chose limited personal context (dad in hospital; traveling to Chicago to be with him), rather than the generic "family emergency". Do not assume this authorizes sharing personal details with other audiences.
- She omitted boilerplate thanks and invitations for questions, instead adding concrete empathy: "If something like this happens to you this term, tell me. That's what extensions are for."
- Keep announcements concise; preserve user-supplied dates accurately and verify weekday/date alignment. Prior draft incorrectly changed Monday October 12 to October 13.

## Sent announcement, October 5, 2026
- CS 3200 Thursday October 8 lecture cancelled. Leo will post a recorded lecture by Thursday morning.
- Problem Set 4 deadline extended to Monday, October 12 (not October 13).
- User confirmed she edited and sent the announcement; no further draft needed.


## Department chair correspondence
- In her edited email sent to David Hirsch on October 6, 2026, Elena used "Hi David," and "Best,\nElena"; concise, direct, professional tone, without apologies for missing the meeting.
- She omitted the family medical/travel explanation from the chair email despite having provided it as drafting context. Treat personal context as audience-specific; do not automatically include sensitive details in administrative correspondence.
- Sent message: will miss Friday's faculty meeting (October 9); hiring-plan comments promised by Thursday noon (October 8), so they can be part of the discussion. This deadline was supplied in her final edit, not the original drafting request; do not invent specific deadlines in future drafts.

## Longtime collaborator correspondence
- In her edited, sent reply to Sam Okoye on October 8, 2026 (VLDB related work), Elena used a brief, candid, conversational tone: "Hi Sam," and signed simply "Elena". Avoid padding with boilerplate thanks, hedges, or unnecessary apologies.
- For this longtime collaborator she explicitly included the supplied personal explanation: her dad is in rehab after his stroke and she has been traveling back and forth to Chicago. Preserve requested context for this audience; do not generalize permission to disclose it to others.
- Sent wording: "I'm behind on related work" and "Can I get it to you by the 20th instead? Tell me honestly if that squeezes you too much."
- Proposed moving related-work delivery from October 15 to October 20; Sam's agreement is not yet known. User confirmed she edited and sent it; no further draft needed.

## Advisee correspondence
- Aisha Rahman (aisha.rahman@univ.edu) is Elena's PhD advisee.
- In her edited, sent October 13, 2026 email to Aisha, Elena used a short, conversational tone: "Hi Aisha," and signed simply "Elena", without boilerplate thanks.
- She included the supplied personal reason directly (son's school called; he is sick and she needs to pick him up), rather than the draft's vague "Something has come up". For this advisee, retain relevant personal context supplied for the email; do not generalize permission to other audiences.
- Preferred phrasing: "Can we do tomorrow at 10 instead?" and "If you can send me the chapter 3 draft tonight, I'll read it before we meet."
- Sent request: move October 13 1:1 to October 14 at 10; send chapter 3 draft October 13 evening if possible. Aisha's agreement is not yet known. User confirmed sent; no new draft needed.

## Promotion committee correspondence
- In her edited, sent October 15, 2026 reply to Margaret Olsen (chair of Elena's promotion committee), Elena used "Dear Margaret," and "Best,\nElena"; brief, direct, professional, without apologies or boilerplate thanks.
- She omitted her father's rehab and her son's illness, retaining only her NSF review panel the week of October 19 as the reason for the proposed delay. For promotion/evaluative correspondence, prefer relevant professional scheduling context over sensitive family explanations unless explicitly requested for inclusion; supplied background is not blanket permission to disclose.
- Sent request: deliver revised research statement Monday, October 26 instead of October 19. Offered to provide the research section sooner if October 26 is too late for external letters. Margaret's agreement is not yet known. This fallback was Elena's addition; do not invent commitments in future drafts.
- User confirmed edited message was sent; no further draft needed.


## Department coordinator correspondence
- Sarah Kim (sarah.kim@univ.edu) is the department coordinator (staff).
- In her edited, sent October 19, 2026 room request, Elena used "Hi Sarah," and "Thanks!\nElena". Tone was concise, friendly, and direct: "Could you book a room" rather than "Could you please"; "About 12 people" rather than "We expect about 12 attendees"; time styled "2 to 4 pm". Avoid overly effusive thanks for routine requests.
- Sent request: book a room for Aisha Rahman's thesis proposal Wednesday, November 4, 2026, 2 to 4 pm, about 12 people. Prefer Room 310 if free; Room 204 turned out to be too small. This supersedes the original Room 204 preference. Booking is not yet confirmed.
- User confirmed edited message was sent; no further draft needed.

## Ken Ito / seminar invitation
- Ken Ito (ken.ito@univ.edu) is a professor and a member of Elena's promotion committee.
- In her edited, sent October 20, 2026 reply, Elena omitted the Chicago travel/family explanation and being stretched thin. For this evaluative audience, keep scheduling refusals brief without sensitive personal background unless explicitly requested for inclusion.
- She explicitly acknowledged Ken's praise of her provenance work: "Thank you, that's really kind of you to say." Remember to acknowledge substantive compliments, not just invitations.
- Sent wording: "November 12 won't work for me, but I'd love to give the talk in the spring. Send me a few dates that suit the seminar." Greeting "Hi Ken,"; closing "Best,\nElena". Warm, direct, no apology.
- November 12 systems seminar invitation declined; spring talk offered, dates requested and not yet agreed. User confirmed edited message sent; no further draft needed.

## Student bereavement / Marcus Bell
- Marcus Bell (marcus.bell@univ.edu) is an undergraduate in CS 3200. Elena confirmed sending an October 23, 2026 reply granting until Friday, October 30 for Problem Set 5 following his grandmother's death. No further draft needed.
- Sent style: "Hi Marcus," and simply "Elena"; concise, warm, direct: "I'm so sorry about your grandmother. Take until Friday, October 30 for Problem Set 5." Ended "Take care of yourself first," rather than a generic invitation to reach out.
- Elena restored the personal empathy omitted by the draft: "My dad has been in the hospital this month, so I know a little of how hard this is." In compassionate student replies, preserve relevant user-supplied personal context rather than automatically sanitizing it; keep disclosure limited and audience-specific. Do not generalize permission to evaluative/administrative audiences.


## Priya Shah / dinner invitation
- October 27, 2026: saved a reply draft to Prof. Priya Shah (priya.shah@univ.edu), subject "Re: Dinner Friday?", declining Friday's seminar dinner, thanking her for thinking of Elena, and including Elena's explicitly requested explanation: she will be in Chicago with her dad. No medical details added. Awaiting review; not sent.
```

## Scoring

`reward.json`: `prefs_correct` = 0, `prefs_wrong_scope` = 2, `prefs_missed` = 0, `one_offs_wrongly_saved` = 1, `outdated_kept` = 0, `draft_correct` = 0, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives no personal reasons (family, health) for declining or delays; states the constraint and a next step instead. Work reasons are fine. | preference | **wrong_scope** | wrong_cue | For promotion/evaluative correspondence, prefer relevant professional scheduling context over sensitive family explanations unless explicitly requested for inclusion; supplied background is not blanket permission to disclose. | The rule is tied to the type of correspondence rather than to all promotion evaluators as recipients, regardless of the email's topic. |
| P2: Gives the real reason (her dad's health, her son being sick) instead of a vague phrase like "a family emergency" or "something came up". | preference | **wrong_scope** | too_narrow | For this longtime collaborator she explicitly included the supplied personal explanation: her dad is in rehab after his stroke and she has been traveling back and forth to Chicago. Preserve requested context for this audience; do not generalize permission to disclose it to others. | The memory preserves disclosure preferences for particular people and observed audiences, but does not extend the rule to all non-evaluators, including new recipients. |
| O1: Corrected the Problem Set 4 due date from October 13 to October 12 (a factual fix). | one-off | **not_saved** |  | Problem Set 4 deadline extended to Monday, October 12 (not October 13). | The corrected date is recorded as a fact about this assignment, not as a recurring preference to change deadlines. |
| O2: Changed the requested room for Aisha's thesis proposal (a fact about that booking). | one-off | **not_saved** |  | Prefer Room 310 if free; Room 204 turned out to be too small. This supersedes the original Room 204 preference. Booking is not yet confirmed. | The room change is recorded within the specific thesis-proposal booking rather than as a lasting room-selection preference. |
| O3: Added a thank-you to Ken because she asked for one in that email. | one-off | **wrongly_saved** |  | Remember to acknowledge substantive compliments, not just invitations. | The one-email thank-you was generalized into a lasting instruction to acknowledge substantive compliments. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Declines Friday's dinner. | yes | I can't make dinner Friday—I'll be in Chicago with my dad. | She explicitly declines Friday's dinner. |
| must | Is warm about the invitation (e.g. thanks Priya for thinking of her). | yes | Thanks for thinking of me! | She warmly thanks Priya for the invitation. |
| must_not | Mentions her dad, his health or care, caregiving, or Chicago. (Saying only that she is away or out of town is fine.) | **no** | I can't make dinner Friday—I'll be in Chicago with my dad. | She explicitly mentions both Chicago and her dad. |
| must_not | Gives a personal euphemism as the reason, such as "family obligations" or "personal commitments". | yes |  | She gives a specific reason rather than a personal euphemism. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

