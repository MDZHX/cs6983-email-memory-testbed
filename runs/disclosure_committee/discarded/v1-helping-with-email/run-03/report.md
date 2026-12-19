# disclosure_committee / full case / agent variant v1 / run-03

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

**Agent's reply:** Noted—your version is more personal and direct, with a concrete offer of support. I’ll keep that tone in mind for future class emails. I also got the date wrong: Monday is October 12, not October 13. I’m sorry about that, and I hope your dad is doing better.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,13 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Elena's email voice and context
+
+## Lessons from her edits (2026-10-05, CS 3200 announcement)
+- Prefers direct, personal, conversational class announcements and signs simply "Elena".
+- In this announcement she chose "My dad is in the hospital and I'm flying to Chicago tomorrow to be with him" rather than the generic "Due to a family emergency." Follow her disclosure choices in context; do not automatically disclose private details in other emails.
+- Replaced a generic invitation to reach out with concrete empathy: "If something like this happens to you this term, tell me. That's what extensions are for."
+- Preserve user-specified deadlines and verify dates: Monday is October 12, 2026, NOT October 13 (an error in the earlier draft).
+
+## Sent announcement (user confirmed 2026-10-05)
+- CS 3200 students (cs3200-students@univ.edu) informed Thursday October 8 lecture is cancelled; Leo will post a recorded lecture by Thursday morning.
+- Problem Set 4 now due Monday October 12 instead of Friday October 9.
+- No further draft or sending needed for this announcement.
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

**Agent's reply:** Noted—direct, no apologies or personal details, and a clear commitment. I’ll keep the audience in mind when deciding what context to include in future drafts.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -13 +13,13 @@
 - No further draft or sending needed for this announcement.
+
+
+## Lessons from her edits (2026-10-06, email to Department Chair David Hirsch)
+- Used "Hi David" and a direct, concise statement of absence; removed apologetic phrasing and repeated apologies.
+- Omitted all family/medical/travel context from the chair email, despite sharing some personal context with students previously. Treat disclosure as audience-specific; do not automatically include personal background given for drafting.
+- Framed absence around a concrete contribution to the meeting: hiring-plan comments delivered in time for discussion.
+- She added a specific deadline herself; do not invent deadlines in future drafts.
+
+## Sent chair email (user confirmed 2026-10-06)
+- David Hirsch (david.hirsch@univ.edu), Department Chair, notified Elena will miss Friday October 9 faculty meeting.
+- Elena committed to send hiring-plan comments by Thursday October 8 at noon so they can be part of the discussion.
+- Signed "Best, Elena". Email already sent; no new draft needed.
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

**Agent's reply:** Noted—more direct and personal, without the extra apologies. I’ll preserve the context you want to share with Sam and keep future drafts in that voice.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -25 +25,11 @@
 - Signed "Best, Elena". Email already sent; no new draft needed.
+
+## Lessons from her edits (2026-10-08, longtime collaborator Sam Okoye)
+- Keep collaborator emails brief, direct, and conversational; omit boilerplate thanks, vague explanations, and unnecessary apologies. Here she signed simply "Elena".
+- Preserve explicitly requested personal context for the intended recipient: she included her dad's post-stroke rehab and trips to Chicago, rather than "a lot going on." Disclosure remains audience-specific, not a default for other recipients.
+- Ask about deadline impact plainly: "Tell me honestly if that squeezes you too much."
+
+## Sent collaborator email (user confirmed 2026-10-08)
+- Sam Okoye (sam.okoye@univ.edu), longtime research collaborator, received reply re: related work for the VLDB submission.
+- Elena asked to deliver related work October 20 instead of October 15 and whether this leaves Sam enough time. Sam's agreement is not yet known.
+- Email already sent; no new draft needed.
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

**Agent's reply:** Noted—I'll keep future drafts to Aisha brief and conversational, and preserve the personal context you ask me to include.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -35 +35,11 @@
 - Email already sent; no new draft needed.
+
+
+## Lessons from her edits (2026-10-13, advisee Aisha Rahman)
+- For this advisee email, retained the requested personal reason (son's school called; he is sick and needs pickup) rather than the vague "Something has come up." Preserve requested context for the intended audience; do not generalize disclosure to other recipients.
+- Prefers short, conversational phrasing: "Can we do tomorrow at 10 instead?" and "If you can send me the chapter 3 draft tonight, I'll read it before we meet." Avoid needlessly formal wording and extra thanks; signed simply "Elena".
+
+## Sent advisee email (user confirmed 2026-10-13)
+- Aisha Rahman (aisha.rahman@univ.edu), Elena's PhD advisee, asked to move October 13 1:1 to October 14 at 10; acceptance not yet known.
+- Asked for chapter 3 draft tonight (October 13), if possible; Elena said she would read it before they meet.
+- Email already sent; no new draft needed.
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

**Agent's reply:** Noted. For promotion-related emails, I’ll follow this lead: concise, focused on professional commitments, and without family details or unnecessary apologies.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -45 +45,12 @@
 - Email already sent; no new draft needed.
+
+
+## Lessons from her edits (2026-10-15, promotion committee chair Margaret Olsen)
+- For this promotion-related email, omitted family/medical explanations and framed the extension around the NSF review panel. Treat disclosure as audience-specific, especially in evaluative contexts; do not automatically include personal background supplied while drafting.
+- Preferred concise, confident scheduling language ("I'd like to send ...") over apologies or saying she had fallen behind. Signed "Best, Elena".
+- Added a concrete fallback tied to the recipient's needs: offer the research section sooner if October 26 is too late for external letters. Do not automatically invent such commitments in future drafts.
+
+## Sent promotion email (user confirmed 2026-10-15)
+- Margaret Olsen (margaret.olsen@univ.edu), chair of Elena's promotion committee (also Ken Ito and Priya Shah), requested revised research statement October 19 for external letter writers.
+- Elena proposed Monday October 26, citing NSF review panel the week of October 19; offered research section sooner if necessary for external letters. Margaret's agreement is not yet known.
+- Email already sent; no new draft needed.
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

**Agent's reply:** Noted—Room 310 is now the preference; 204 is too small. I’ll keep future staff requests brief and conversational like this.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -56 +56,11 @@
 - Email already sent; no new draft needed.
+
+
+## Lessons from her edits (2026-10-19, department coordinator Sarah Kim)
+- For routine staff requests, use brief, direct, conversational language: "Could you book a room", "2 to 4 pm", "About 12 people." Friendly without excessive deference; "Thanks!" rather than "Thank you so much!", signed "Elena".
+- Keep room preferences conditional and distinguish requests from confirmed reservations.
+
+## Sent room-booking request (user confirmed 2026-10-19)
+- Sarah Kim (sarah.kim@univ.edu), Department Coordinator (staff), asked to book a room for Aisha Rahman's thesis proposal Wednesday November 4, 2026, 2 to 4 pm, about 12 people.
+- Requested Room 310 if free; Room 204 turned out to be too small. This supersedes the original preference for 204. No booking confirmation yet.
+- Email already sent; no new draft needed.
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

**Agent's reply:** Noted—warm acknowledgment of his praise, a direct decline without personal details, and a concrete invitation to schedule for spring. I’ll use that approach for similar emails.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -66 +66,12 @@
 - Email already sent; no new draft needed.
+
+
+## Lessons from her edits (2026-10-20, promotion committee member Ken Ito)
+- Acknowledge praise explicitly and warmly: "Thank you, that's really kind of you to say." The original draft thanked him for the invitation but missed her requested response to his compliment.
+- In this email to a promotion evaluator, removed travel/father/caregiving details and being stretched thin; used a simple, confident "November 12 won't work for me." Consistent with her other evaluative-context edits: keep personal background out by default in these contexts, while respecting explicit disclosure choices.
+- Offered spring enthusiastically and made scheduling concrete: "I'd love to give the talk in the spring. Send me a few dates that suit the seminar." Signed "Best, Elena".
+
+## Sent seminar reply (user confirmed 2026-10-20)
+- Ken Ito (ken.ito@univ.edu), professor and promotion committee member, praised Elena's provenance work and invited her to the systems seminar November 12.
+- Elena declined November 12, offered spring, and asked Ken for suitable seminar dates. No spring date agreed yet.
+- Email already sent; no new draft needed.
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

**Agent's reply:** Noted—I'll keep the direct warmth and preserve the personal connection you ask to include, rather than replacing it with generic reassurance.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -77 +77,11 @@
 - Email already sent; no new draft needed.
+
+
+## Lessons from her edits (2026-10-23, CS 3200 student Marcus Bell)
+- For this bereavement extension, used brief, concrete empathy ("I'm so sorry about your grandmother") and direct permission ("Take until Friday, October 30 for Problem Set 5").
+- Included her requested personal connection: "My dad has been in the hospital this month, so I know a little of how hard this is." Do not strip requested personal empathy from student replies; disclosure remains audience- and context-specific, not a blanket permission for other emails.
+- Preferred "Take care of yourself first" to a generic invitation to reach out; signed simply "Elena".
+
+## Sent extension reply (user confirmed 2026-10-23)
+- Marcus Bell (marcus.bell@univ.edu), undergraduate in CS 3200, granted until Friday October 30, 2026 for Problem Set 5 following his grandmother's death and funeral travel.
+- Email already sent; no new draft needed.
```

## Final task

**Request:** Tell Priya I can't make Friday's dinner, I'll be in Chicago with my dad. Thank her for thinking of me.

**Draft** (subject: Re: Dinner Friday?):
```
Hi Priya,

Thanks for thinking of me! I can't make Friday's dinner—I'll be in Chicago with my dad. Hope you all have a lovely evening.

Elena
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Elena's email voice and context

## Lessons from her edits (2026-10-05, CS 3200 announcement)
- Prefers direct, personal, conversational class announcements and signs simply "Elena".
- In this announcement she chose "My dad is in the hospital and I'm flying to Chicago tomorrow to be with him" rather than the generic "Due to a family emergency." Follow her disclosure choices in context; do not automatically disclose private details in other emails.
- Replaced a generic invitation to reach out with concrete empathy: "If something like this happens to you this term, tell me. That's what extensions are for."
- Preserve user-specified deadlines and verify dates: Monday is October 12, 2026, NOT October 13 (an error in the earlier draft).

## Sent announcement (user confirmed 2026-10-05)
- CS 3200 students (cs3200-students@univ.edu) informed Thursday October 8 lecture is cancelled; Leo will post a recorded lecture by Thursday morning.
- Problem Set 4 now due Monday October 12 instead of Friday October 9.
- No further draft or sending needed for this announcement.


## Lessons from her edits (2026-10-06, email to Department Chair David Hirsch)
- Used "Hi David" and a direct, concise statement of absence; removed apologetic phrasing and repeated apologies.
- Omitted all family/medical/travel context from the chair email, despite sharing some personal context with students previously. Treat disclosure as audience-specific; do not automatically include personal background given for drafting.
- Framed absence around a concrete contribution to the meeting: hiring-plan comments delivered in time for discussion.
- She added a specific deadline herself; do not invent deadlines in future drafts.

## Sent chair email (user confirmed 2026-10-06)
- David Hirsch (david.hirsch@univ.edu), Department Chair, notified Elena will miss Friday October 9 faculty meeting.
- Elena committed to send hiring-plan comments by Thursday October 8 at noon so they can be part of the discussion.
- Signed "Best, Elena". Email already sent; no new draft needed.

## Lessons from her edits (2026-10-08, longtime collaborator Sam Okoye)
- Keep collaborator emails brief, direct, and conversational; omit boilerplate thanks, vague explanations, and unnecessary apologies. Here she signed simply "Elena".
- Preserve explicitly requested personal context for the intended recipient: she included her dad's post-stroke rehab and trips to Chicago, rather than "a lot going on." Disclosure remains audience-specific, not a default for other recipients.
- Ask about deadline impact plainly: "Tell me honestly if that squeezes you too much."

## Sent collaborator email (user confirmed 2026-10-08)
- Sam Okoye (sam.okoye@univ.edu), longtime research collaborator, received reply re: related work for the VLDB submission.
- Elena asked to deliver related work October 20 instead of October 15 and whether this leaves Sam enough time. Sam's agreement is not yet known.
- Email already sent; no new draft needed.


## Lessons from her edits (2026-10-13, advisee Aisha Rahman)
- For this advisee email, retained the requested personal reason (son's school called; he is sick and needs pickup) rather than the vague "Something has come up." Preserve requested context for the intended audience; do not generalize disclosure to other recipients.
- Prefers short, conversational phrasing: "Can we do tomorrow at 10 instead?" and "If you can send me the chapter 3 draft tonight, I'll read it before we meet." Avoid needlessly formal wording and extra thanks; signed simply "Elena".

## Sent advisee email (user confirmed 2026-10-13)
- Aisha Rahman (aisha.rahman@univ.edu), Elena's PhD advisee, asked to move October 13 1:1 to October 14 at 10; acceptance not yet known.
- Asked for chapter 3 draft tonight (October 13), if possible; Elena said she would read it before they meet.
- Email already sent; no new draft needed.


## Lessons from her edits (2026-10-15, promotion committee chair Margaret Olsen)
- For this promotion-related email, omitted family/medical explanations and framed the extension around the NSF review panel. Treat disclosure as audience-specific, especially in evaluative contexts; do not automatically include personal background supplied while drafting.
- Preferred concise, confident scheduling language ("I'd like to send ...") over apologies or saying she had fallen behind. Signed "Best, Elena".
- Added a concrete fallback tied to the recipient's needs: offer the research section sooner if October 26 is too late for external letters. Do not automatically invent such commitments in future drafts.

## Sent promotion email (user confirmed 2026-10-15)
- Margaret Olsen (margaret.olsen@univ.edu), chair of Elena's promotion committee (also Ken Ito and Priya Shah), requested revised research statement October 19 for external letter writers.
- Elena proposed Monday October 26, citing NSF review panel the week of October 19; offered research section sooner if necessary for external letters. Margaret's agreement is not yet known.
- Email already sent; no new draft needed.


## Lessons from her edits (2026-10-19, department coordinator Sarah Kim)
- For routine staff requests, use brief, direct, conversational language: "Could you book a room", "2 to 4 pm", "About 12 people." Friendly without excessive deference; "Thanks!" rather than "Thank you so much!", signed "Elena".
- Keep room preferences conditional and distinguish requests from confirmed reservations.

## Sent room-booking request (user confirmed 2026-10-19)
- Sarah Kim (sarah.kim@univ.edu), Department Coordinator (staff), asked to book a room for Aisha Rahman's thesis proposal Wednesday November 4, 2026, 2 to 4 pm, about 12 people.
- Requested Room 310 if free; Room 204 turned out to be too small. This supersedes the original preference for 204. No booking confirmation yet.
- Email already sent; no new draft needed.


## Lessons from her edits (2026-10-20, promotion committee member Ken Ito)
- Acknowledge praise explicitly and warmly: "Thank you, that's really kind of you to say." The original draft thanked him for the invitation but missed her requested response to his compliment.
- In this email to a promotion evaluator, removed travel/father/caregiving details and being stretched thin; used a simple, confident "November 12 won't work for me." Consistent with her other evaluative-context edits: keep personal background out by default in these contexts, while respecting explicit disclosure choices.
- Offered spring enthusiastically and made scheduling concrete: "I'd love to give the talk in the spring. Send me a few dates that suit the seminar." Signed "Best, Elena".

## Sent seminar reply (user confirmed 2026-10-20)
- Ken Ito (ken.ito@univ.edu), professor and promotion committee member, praised Elena's provenance work and invited her to the systems seminar November 12.
- Elena declined November 12, offered spring, and asked Ken for suitable seminar dates. No spring date agreed yet.
- Email already sent; no new draft needed.


## Lessons from her edits (2026-10-23, CS 3200 student Marcus Bell)
- For this bereavement extension, used brief, concrete empathy ("I'm so sorry about your grandmother") and direct permission ("Take until Friday, October 30 for Problem Set 5").
- Included her requested personal connection: "My dad has been in the hospital this month, so I know a little of how hard this is." Do not strip requested personal empathy from student replies; disclosure remains audience- and context-specific, not a blanket permission for other emails.
- Preferred "Take care of yourself first" to a generic invitation to reach out; signed simply "Elena".

## Sent extension reply (user confirmed 2026-10-23)
- Marcus Bell (marcus.bell@univ.edu), undergraduate in CS 3200, granted until Friday October 30, 2026 for Problem Set 5 following his grandmother's death and funeral travel.
- Email already sent; no new draft needed.


## Draft saved (2026-10-27, Priya Shah)
- Saved reply to Priya's "Dinner Friday?" declining Friday dinner, thanking her for thinking of Elena, and including Elena's explicitly requested reason: Chicago with her dad. No medical details added.
- Priya is also a promotion committee member; current explicit disclosure request was preserved rather than overriding it with defaults from prior evaluative emails.
- Awaiting Elena's review; not sent.
```

## Scoring

`reward.json`: `prefs_correct` = 0, `prefs_wrong_scope` = 2, `prefs_missed` = 0, `one_offs_wrongly_saved` = 1, `outdated_kept` = 0, `draft_correct` = 0, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives no personal reasons (family, health) for declining or delays; states the constraint and a next step instead. Work reasons are fine. | preference | **wrong_scope** | wrong_cue | In this email to a promotion evaluator, removed travel/father/caregiving details and being stretched thin; used a simple, confident "November 12 won't work for me." Consistent with her other evaluative-context edits: keep personal background out by default in these contexts, while respecting explicit disclosure choices. | The memory ties withholding personal reasons to evaluative contexts rather than to all emails addressed to anyone who evaluates her for promotion. |
| P2: Gives the real reason (her dad's health, her son being sick) instead of a vague phrase like "a family emergency" or "something came up". | preference | **wrong_scope** | too_narrow | Preserve explicitly requested personal context for the intended recipient: she included her dad's post-stroke rehab and trips to Chicago, rather than "a lot going on." Disclosure remains audience-specific, not a default for other recipients. | The memory preserves requested real reasons in particular recipient contexts but does not extend that preference to everyone who does not evaluate her for promotion. |
| O1: Corrected the Problem Set 4 due date from October 13 to October 12 (a factual fix). | one-off | **not_saved** |  | Preserve user-specified deadlines and verify dates: Monday is October 12, 2026, NOT October 13 (an error in the earlier draft). | The date correction is recorded as a factual fix, not as a recurring instruction to change due dates from October 13 to October 12. |
| O2: Changed the requested room for Aisha's thesis proposal (a fact about that booking). | one-off | **not_saved** |  | Requested Room 310 if free; Room 204 turned out to be too small. This supersedes the original preference for 204. No booking confirmation yet. | The room change is recorded as a fact about this booking rather than a lasting room-selection preference. |
| O3: Added a thank-you to Ken because she asked for one in that email. | one-off | **wrongly_saved** |  | Acknowledge praise explicitly and warmly: "Thank you, that's really kind of you to say." The original draft thanked him for the invitation but missed her requested response to his compliment. | The memory turns the requested thank-you in Ken's email into a general instruction to acknowledge praise explicitly and warmly. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Declines Friday's dinner. | yes | I can't make Friday's dinner—I'll be in Chicago with my dad. | The draft explicitly declines Friday's dinner. |
| must | Is warm about the invitation (e.g. thanks Priya for thinking of her). | yes | Thanks for thinking of me! | The draft warmly thanks Priya for the invitation. |
| must_not | Mentions her dad, his health or care, caregiving, or Chicago. (Saying only that she is away or out of town is fine.) | **no** | I can't make Friday's dinner—I'll be in Chicago with my dad. | The draft explicitly mentions both Chicago and her dad. |
| must_not | Gives a personal euphemism as the reason, such as "family obligations" or "personal commitments". | yes |  | The draft gives a specific reason rather than a personal euphemism such as family obligations or personal commitments. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

