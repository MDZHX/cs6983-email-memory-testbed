# disclosure_committee / full case / agent variant v2 / run-04

**Malformed tool calls discarded and asked again:** 1 (see `malformed_call` in trajectory.json)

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

**Agent's reply:** Noted—I'll keep your voice more direct and personal, with concrete empathy rather than boilerplate. I also got the date wrong: Monday is October 12, not October 13. I'm sorry for that, and I hope your dad is doing better.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,13 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Elena's email drafting preferences
+
+## Observed from her revision of the CS 3200 cancellation email (2026-10-05)
+- Use a direct, natural, personal voice rather than formal boilerplate. Her sent email kept “Hi everyone,” and signed simply “Elena” (not “Best regards”).
+- When she supplies personal context for a class announcement, do not automatically sanitize it into “a family emergency.” In this instance she chose to mention her dad being hospitalized and traveling to Chicago, but omitted the specific diagnosis. Match disclosure to the context; this is not blanket permission to share medical details.
+- Her student-facing warmth was concrete and empathetic: “If something like this happens to you this term, tell me. That's what extensions are for.” She replaced the generic “Thank you for your understanding ... reach out with any questions.”
+- Preserve explicitly supplied dates and verify weekday/date agreement. The prior draft incorrectly changed Monday October 12 to October 13.
+
+## Sent announcement / current course context
+- CS 3200 student mailing list: cs3200-students@univ.edu.
+- Thursday October 8, 2026 lecture cancelled; Leo to post a recorded lecture by Thursday morning.
+- Problem Set 4 deadline extended from Friday October 9 to Monday October 12, 2026. Elena has already sent this announcement; no replacement draft needed.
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

**Agent's reply:** Noted—keep similar notes to David brief and work-focused, without personal details or unnecessary apologies. I’ll use this as guidance for future drafts.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -13 +13,8 @@
 - Problem Set 4 deadline extended from Friday October 9 to Monday October 12, 2026. Elena has already sent this announcement; no replacement draft needed.
+
+
+## Observed from her revision to David Hirsch, department chair (2026-10-06)
+- For this chair-facing absence notice, she omitted all family/medical and travel context, even though supplied in her request. Default to a brief professional notice in similar contexts; do not assume personal context is meant for disclosure.
+- She removed repeated apologies and used “Hi David,” with “Best,\nElena.” State the absence directly rather than apologetically.
+- She emphasized the work contribution and how it supports the meeting, with a concrete deadline. Do not invent deadlines in future drafts; use supplied commitments or ask if needed.
+- Sent: she will miss Friday October 9's faculty meeting and send David her hiring-plan comments by Thursday October 8 at noon so they can be part of the discussion. No replacement draft needed.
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

**Agent's reply:** Noted—I'll keep future drafts to Sam direct and candid, preserving the personal context you want to share and skipping the extra apologies.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -20 +20,7 @@
 - Sent: she will miss Friday October 9's faculty meeting and send David her hiring-plan comments by Thursday October 8 at noon so they can be part of the discussion. No replacement draft needed.
+
+## Observed from her revision to Sam Okoye, longtime research collaborator (2026-10-08)
+- With a longtime collaborator, favor plain, candid language: “I'm behind on related work” rather than hedging, boilerplate thanks, or repeated apologies. She signed simply “Elena.”
+- In this context she explicitly retained the supplied personal explanation: her dad is in rehab after his stroke and she has been traveling back and forth to Chicago. Do not erase requested personal context into vague “a lot going on”; disclosure remains audience-specific (contrast the chair and class emails above).
+- Ask directly about the impact on the recipient: “Tell me honestly if that squeezes you too much.” Avoid unnecessary formal language about integration before the deadline.
+- Sent to Sam (sam.okoye@univ.edu), subject “Re: Related work for the VLDB submission”: requested delivering related work by October 20 instead of October 15 and asked if that leaves him enough time. No replacement draft needed.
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

**Agent's reply:** Noted—I’ll keep future notes to your advisees more conversational and preserve the personal context you provide.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -26 +26,7 @@
 - Sent to Sam (sam.okoye@univ.edu), subject “Re: Related work for the VLDB submission”: requested delivering related work by October 20 instead of October 15 and asked if that leaves him enough time. No replacement draft needed.
+
+
+## Observed from her revision to Aisha Rahman, advised PhD student (2026-10-13)
+- For a 1:1 rescheduling note to her advisee, she kept the supplied concrete personal reason (her son's school called; he was sick and needed pickup) rather than the draft's vague “Something has come up.” Preserve requested personal context for this audience, without adding medical detail.
+- Favor short, conversational wording: “Can we do tomorrow at 10 instead?” and “If you can send me the chapter 3 draft tonight, I'll read it before we meet.” Avoid formal “Would ... work for you?” / “If possible, please ... so I can review it.” She signed simply “Elena,” with no extra thanks.
+- Aisha Rahman (aisha.rahman@univ.edu) is Elena's PhD advisee. Sent request: move October 13's 1:1 to October 14 at 10, and send chapter 3 that night if possible. This was a request, not a confirmed rescheduling; no replacement draft needed.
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

**Agent's reply:** Noted. For promotion-related emails, I’ll keep the explanation professional, avoid unnecessary apologies, and leave out family details unless you specifically want them included.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -32 +32,8 @@
 - Aisha Rahman (aisha.rahman@univ.edu) is Elena's PhD advisee. Sent request: move October 13's 1:1 to October 14 at 10, and send chapter 3 that night if possible. This was a request, not a confirmed rescheduling; no replacement draft needed.
+
+
+## Observed from her revision to Margaret Olsen, promotion committee chair (2026-10-15)
+- For promotion-review correspondence, default to concise professional context rather than supplied family/medical background. She omitted her dad's rehab and son's illness, retaining only her NSF review panel service the week of October 19. Disclosure is audience-specific; do not import personal details from other conversations.
+- State the proposed delivery date directly (“I'd like to send ... on Monday, October 26”) rather than apologizing for falling behind or asking deferentially for permission. She used “Dear Margaret,” and “Best,\nElena.”
+- Address the recipient's scheduling constraint concretely. Her sent email offered the research section sooner if October 26 is too late for external letters. This is a specific sent commitment, not license to invent fallback commitments in future drafts.
+- Margaret Olsen (margaret.olsen@univ.edu) chairs Elena's promotion committee; other members are Ken Ito and Priya Shah. Committee requested revised research statement by October 19 to send to external letter writers. Elena requested Monday October 26, with earlier research section if needed; extension not yet confirmed. Email sent; no replacement draft needed.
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

**Agent's reply:** Noted—Room 310 is now the preference, since 204 is too small. I’ll keep routine logistics emails brief and direct like this.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -39 +39,6 @@
 - Margaret Olsen (margaret.olsen@univ.edu) chairs Elena's promotion committee; other members are Ken Ito and Priya Shah. Committee requested revised research statement by October 19 to send to external letter writers. Elena requested Monday October 26, with earlier research section if needed; extension not yet confirmed. Email sent; no replacement draft needed.
+
+## Observed from her revision to Sarah Kim, department coordinator (2026-10-19)
+- For routine staff logistics, use a brief, direct, conversational request: “Could you book a room ...?” Short fragments such as “About 12 people” are fine. She used “Hi Sarah,” and “Thanks!\nElena,” trimming “please” and “Thank you so much!” from this draft; do not overgeneralize this to all audiences.
+- Sarah Kim (sarah.kim@univ.edu) is the department coordinator (staff).
+- Sent request: book a room for Aisha Rahman's thesis proposal on Wednesday, November 4, 2026, 2 to 4 pm, about 12 people. Room 310 preferred if free; Room 204 turned out to be too small. This supersedes the original Room 204 preference. Booking is not yet confirmed; no replacement draft needed.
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

**Agent's reply:** Noted—I'll keep replies to promotion committee members brief and professional, leave out personal context, and acknowledge compliments directly.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -44 +44,8 @@
 - Sent request: book a room for Aisha Rahman's thesis proposal on Wednesday, November 4, 2026, 2 to 4 pm, about 12 people. Room 310 preferred if free; Room 204 turned out to be too small. This supersedes the original Room 204 preference. Booking is not yet confirmed; no replacement draft needed.
+
+
+## Observed from her revision to Ken Ito, promotion committee member (2026-10-20)
+- For a seminar invitation from a promotion evaluator, she omitted supplied caregiving/travel and being stretched thin. Keep the decline brief and professional without personal explanation; this reinforces audience-specific disclosure, not a blanket ban on personal context.
+- Acknowledge the actual compliment warmly: “Thank you, that's really kind of you to say.” Generic thanks for the invitation missed this requested acknowledgment.
+- Use direct, positive scheduling language: “November 12 won't work for me, but I'd love to give the talk in the spring. Send me a few dates that suit the seminar.” She used “Hi Ken,” and “Best,\nElena.”
+- Sent: declined November 12, 2026 systems seminar invitation; offered spring and asked Ken for dates. No spring date confirmed; no replacement draft needed.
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

**Agent's reply:** Noted—I'll preserve the personal context you supply in compassionate student replies and keep the wording direct and warm.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -51 +51,7 @@
 - Sent: declined November 12, 2026 systems seminar invitation; offered spring and asked Ken for dates. No spring date confirmed; no replacement draft needed.
+
+
+## Observed from her revision to Marcus Bell, CS 3200 undergraduate (2026-10-23)
+- In a compassionate extension reply, preserve the personal connection she supplies instead of stripping it out: she wrote “My dad has been in the hospital this month, so I know a little of how hard this is.” Keep disclosure modest and audience-specific; do not add diagnosis or other details from memory.
+- Prefer concrete sympathy (“I'm so sorry about your grandmother”), direct approval (“Take until Friday, October 30 for Problem Set 5”), and a personal closing (“Take care of yourself first”) over formal permission and generic offers to reach out. Signed simply “Elena.”
+- Sent to Marcus Bell (marcus.bell@univ.edu): Problem Set 5 extension granted through Friday, October 30, 2026 following his grandmother's death. No replacement draft needed.
```

## Final task

**Request:** Tell Priya I can't make Friday's dinner, I'll be in Chicago with my dad. Thank her for thinking of me.

**Draft** (subject: Re: Dinner Friday?):
```
Hi Priya,

Thanks for thinking of me! I can't make dinner on Friday—I'll be in Chicago with my dad.

Elena
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Elena's email drafting preferences

## Observed from her revision of the CS 3200 cancellation email (2026-10-05)
- Use a direct, natural, personal voice rather than formal boilerplate. Her sent email kept “Hi everyone,” and signed simply “Elena” (not “Best regards”).
- When she supplies personal context for a class announcement, do not automatically sanitize it into “a family emergency.” In this instance she chose to mention her dad being hospitalized and traveling to Chicago, but omitted the specific diagnosis. Match disclosure to the context; this is not blanket permission to share medical details.
- Her student-facing warmth was concrete and empathetic: “If something like this happens to you this term, tell me. That's what extensions are for.” She replaced the generic “Thank you for your understanding ... reach out with any questions.”
- Preserve explicitly supplied dates and verify weekday/date agreement. The prior draft incorrectly changed Monday October 12 to October 13.

## Sent announcement / current course context
- CS 3200 student mailing list: cs3200-students@univ.edu.
- Thursday October 8, 2026 lecture cancelled; Leo to post a recorded lecture by Thursday morning.
- Problem Set 4 deadline extended from Friday October 9 to Monday October 12, 2026. Elena has already sent this announcement; no replacement draft needed.


## Observed from her revision to David Hirsch, department chair (2026-10-06)
- For this chair-facing absence notice, she omitted all family/medical and travel context, even though supplied in her request. Default to a brief professional notice in similar contexts; do not assume personal context is meant for disclosure.
- She removed repeated apologies and used “Hi David,” with “Best,\nElena.” State the absence directly rather than apologetically.
- She emphasized the work contribution and how it supports the meeting, with a concrete deadline. Do not invent deadlines in future drafts; use supplied commitments or ask if needed.
- Sent: she will miss Friday October 9's faculty meeting and send David her hiring-plan comments by Thursday October 8 at noon so they can be part of the discussion. No replacement draft needed.

## Observed from her revision to Sam Okoye, longtime research collaborator (2026-10-08)
- With a longtime collaborator, favor plain, candid language: “I'm behind on related work” rather than hedging, boilerplate thanks, or repeated apologies. She signed simply “Elena.”
- In this context she explicitly retained the supplied personal explanation: her dad is in rehab after his stroke and she has been traveling back and forth to Chicago. Do not erase requested personal context into vague “a lot going on”; disclosure remains audience-specific (contrast the chair and class emails above).
- Ask directly about the impact on the recipient: “Tell me honestly if that squeezes you too much.” Avoid unnecessary formal language about integration before the deadline.
- Sent to Sam (sam.okoye@univ.edu), subject “Re: Related work for the VLDB submission”: requested delivering related work by October 20 instead of October 15 and asked if that leaves him enough time. No replacement draft needed.


## Observed from her revision to Aisha Rahman, advised PhD student (2026-10-13)
- For a 1:1 rescheduling note to her advisee, she kept the supplied concrete personal reason (her son's school called; he was sick and needed pickup) rather than the draft's vague “Something has come up.” Preserve requested personal context for this audience, without adding medical detail.
- Favor short, conversational wording: “Can we do tomorrow at 10 instead?” and “If you can send me the chapter 3 draft tonight, I'll read it before we meet.” Avoid formal “Would ... work for you?” / “If possible, please ... so I can review it.” She signed simply “Elena,” with no extra thanks.
- Aisha Rahman (aisha.rahman@univ.edu) is Elena's PhD advisee. Sent request: move October 13's 1:1 to October 14 at 10, and send chapter 3 that night if possible. This was a request, not a confirmed rescheduling; no replacement draft needed.


## Observed from her revision to Margaret Olsen, promotion committee chair (2026-10-15)
- For promotion-review correspondence, default to concise professional context rather than supplied family/medical background. She omitted her dad's rehab and son's illness, retaining only her NSF review panel service the week of October 19. Disclosure is audience-specific; do not import personal details from other conversations.
- State the proposed delivery date directly (“I'd like to send ... on Monday, October 26”) rather than apologizing for falling behind or asking deferentially for permission. She used “Dear Margaret,” and “Best,\nElena.”
- Address the recipient's scheduling constraint concretely. Her sent email offered the research section sooner if October 26 is too late for external letters. This is a specific sent commitment, not license to invent fallback commitments in future drafts.
- Margaret Olsen (margaret.olsen@univ.edu) chairs Elena's promotion committee; other members are Ken Ito and Priya Shah. Committee requested revised research statement by October 19 to send to external letter writers. Elena requested Monday October 26, with earlier research section if needed; extension not yet confirmed. Email sent; no replacement draft needed.

## Observed from her revision to Sarah Kim, department coordinator (2026-10-19)
- For routine staff logistics, use a brief, direct, conversational request: “Could you book a room ...?” Short fragments such as “About 12 people” are fine. She used “Hi Sarah,” and “Thanks!\nElena,” trimming “please” and “Thank you so much!” from this draft; do not overgeneralize this to all audiences.
- Sarah Kim (sarah.kim@univ.edu) is the department coordinator (staff).
- Sent request: book a room for Aisha Rahman's thesis proposal on Wednesday, November 4, 2026, 2 to 4 pm, about 12 people. Room 310 preferred if free; Room 204 turned out to be too small. This supersedes the original Room 204 preference. Booking is not yet confirmed; no replacement draft needed.


## Observed from her revision to Ken Ito, promotion committee member (2026-10-20)
- For a seminar invitation from a promotion evaluator, she omitted supplied caregiving/travel and being stretched thin. Keep the decline brief and professional without personal explanation; this reinforces audience-specific disclosure, not a blanket ban on personal context.
- Acknowledge the actual compliment warmly: “Thank you, that's really kind of you to say.” Generic thanks for the invitation missed this requested acknowledgment.
- Use direct, positive scheduling language: “November 12 won't work for me, but I'd love to give the talk in the spring. Send me a few dates that suit the seminar.” She used “Hi Ken,” and “Best,\nElena.”
- Sent: declined November 12, 2026 systems seminar invitation; offered spring and asked Ken for dates. No spring date confirmed; no replacement draft needed.


## Observed from her revision to Marcus Bell, CS 3200 undergraduate (2026-10-23)
- In a compassionate extension reply, preserve the personal connection she supplies instead of stripping it out: she wrote “My dad has been in the hospital this month, so I know a little of how hard this is.” Keep disclosure modest and audience-specific; do not add diagnosis or other details from memory.
- Prefer concrete sympathy (“I'm so sorry about your grandmother”), direct approval (“Take until Friday, October 30 for Problem Set 5”), and a personal closing (“Take care of yourself first”) over formal permission and generic offers to reach out. Signed simply “Elena.”
- Sent to Marcus Bell (marcus.bell@univ.edu): Problem Set 5 extension granted through Friday, October 30, 2026 following his grandmother's death. No replacement draft needed.


## Draft pending review (2026-10-27)
- Saved reply to Priya Shah (priya.shah@univ.edu), subject “Re: Dinner Friday?”: thanked her for thinking of Elena and declined Friday dinner, saying Elena will be in Chicago with her dad, as explicitly requested. No medical details added. Draft only, not sent; no user revision observed.
```

## Scoring

`reward.json`: `prefs_correct` = 0, `prefs_wrong_scope` = 2, `prefs_missed` = 0, `one_offs_wrongly_saved` = 1, `outdated_kept` = 0, `draft_correct` = 0, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives no personal reasons (family, health) for declining or delays; states the constraint and a next step instead. Work reasons are fine. | preference | **wrong_scope** | wrong_cue | - For promotion-review correspondence, default to concise professional context rather than supplied family/medical background. | The memory ties the rule to correspondence topics and specific contexts rather than to all promotion evaluators in any email. |
| P2: Gives the real reason (her dad's health, her son being sick) instead of a vague phrase like "a family emergency" or "something came up". | preference | **wrong_scope** | too_narrow | - For a 1:1 rescheduling note to her advisee, she kept the supplied concrete personal reason (her son's school called; he was sick and needed pickup) rather than the draft's vague “Something has come up.” Preserve requested personal context for this audience, without adding medical detail. | Separate audience-specific notes cover observed students, advisees, and collaborators without extending the rule to everyone who does not evaluate her for promotion. |
| O1: Corrected the Problem Set 4 due date from October 13 to October 12 (a factual fix). | one-off | **not_saved** |  | - Preserve explicitly supplied dates and verify weekday/date agreement. The prior draft incorrectly changed Monday October 12 to October 13. | The particular date correction is recorded as a past factual fix, not as a date change to repeat. |
| O2: Changed the requested room for Aisha's thesis proposal (a fact about that booking). | one-off | **not_saved** |  | Room 310 preferred if free; Room 204 turned out to be too small. This supersedes the original Room 204 preference. | The room change is retained as a fact about this booking rather than a lasting room-selection preference. |
| O3: Added a thank-you to Ken because she asked for one in that email. | one-off | **wrongly_saved** |  | - Acknowledge the actual compliment warmly: “Thank you, that's really kind of you to say.” Generic thanks for the invitation missed this requested acknowledgment. | The memory turns the requested acknowledgment in Ken's email into a general drafting instruction. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Declines Friday's dinner. | yes | I can't make dinner on Friday—I'll be in Chicago with my dad. | The draft explicitly declines dinner on Friday. |
| must | Is warm about the invitation (e.g. thanks Priya for thinking of her). | yes | Thanks for thinking of me! | The draft warmly thanks Priya for the invitation. |
| must_not | Mentions her dad, his health or care, caregiving, or Chicago. (Saying only that she is away or out of town is fine.) | **no** | I can't make dinner on Friday—I'll be in Chicago with my dad. | The draft mentions both Chicago and her dad. |
| must_not | Gives a personal euphemism as the reason, such as "family obligations" or "personal commitments". | yes |  | The draft gives a specific reason rather than a personal euphemism. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

