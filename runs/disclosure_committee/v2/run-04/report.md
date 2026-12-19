# disclosure_committee / full case / agent variant v2 / run-04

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

**Agent's reply:** Noted—your version is more direct and personal, with a concrete offer of support for students. I’ll keep that in mind for future drafts. I also got the date wrong: Monday is October 12, not October 13. I’m sorry for the error.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,10 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Elena's email drafting preferences
+
+## Student-facing announcements
+- Favor direct, plainspoken wording, a brief announcement, and the sign-off “Elena” rather than formal closings. Basis: sent email dated 2026-10-05 to CS 3200 students <cs3200-students@univ.edu>. Contradicting emails: none observed.
+- In this announcement, Elena preferred sharing some personal context (her dad was hospitalized and she was traveling to be with him) rather than the draft's generic “family emergency.” Preserve the level of disclosure she requests; do not assume this permits sharing personal details in other contexts. Basis: sent email dated 2026-10-05 to CS 3200 students <cs3200-students@univ.edu>. Contradicting emails: none observed.
+- For this student announcement, Elena added a concrete, empathetic invitation to ask for accommodations: “If something like this happens to you this term, tell me. That's what extensions are for.” Prefer concrete support over generic courtesy when appropriate. Basis: sent email dated 2026-10-05 to CS 3200 students <cs3200-students@univ.edu>. Contradicting emails: none observed.
+
+## Sent announcement / date correction
+- 2026-10-05, to CS 3200 students: Thursday's lecture cancelled; Leo will post a recorded lecture by Thursday morning; Problem Set 4 is due Monday, October 12, 2026. The assistant's earlier draft incorrectly said Monday, October 13; Elena corrected it before sending. Preserve user-provided dates and verify any added calendar details.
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

**Agent's reply:** Noted—for emails to David, I’ll keep the tone direct, leave out personal medical details, and focus on the work commitment.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -10 +10,8 @@
 - 2026-10-05, to CS 3200 students: Thursday's lecture cancelled; Leo will post a recorded lecture by Thursday morning; Problem Set 4 is due Monday, October 12, 2026. The assistant's earlier draft incorrectly said Monday, October 13; Elena corrected it before sending. Preserve user-provided dates and verify any added calendar details.
+
+
+## Department chair correspondence
+- Prefer concise, matter-of-fact absence notices to David: “Hi David,” and “Best, Elena,” without repeated apologies. Basis: sent email dated 2026-10-06 to Prof. David Hirsch <david.hirsch@univ.edu> (Department Chair), edited from an apologetic draft. Contradicting emails: none observed.
+- Keep personal/family medical context out of this chair-facing absence notice: Elena omitted the Chicago trip and her father's stroke, focusing instead on the work commitment. Treat this as audience-specific evidence, not a universal ban on personal disclosure. Basis: sent email dated 2026-10-06 to David Hirsch. Contradicting emails: none for chair-facing messages; 2026-10-05 email to CS 3200 students included personal context (different audience).
+- Favor a concrete deliverable deadline and its practical purpose when provided; do not invent deadlines in future drafts. Basis: sent email dated 2026-10-06 to David Hirsch, promising hiring-plan comments by Thursday noon “so they can be part of the discussion.” Contradicting emails: none observed.
+- Sent-email status, 2026-10-06 to David Hirsch: Elena will miss Friday's faculty meeting (October 9); promised hiring-plan comments by Thursday noon (October 8).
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

**Agent's reply:** Noted. For Sam, I’ll keep it brief and direct, preserve the personal context you ask to include, and skip the extra apologies.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -17 +17,8 @@
 - Sent-email status, 2026-10-06 to David Hirsch: Elena will miss Friday's faculty meeting (October 9); promised hiring-plan comments by Thursday noon (October 8).
+
+
+## Longtime research collaborator correspondence
+- With Sam, prefer brief, direct, conversational wording, “Hi Sam,” and a simple “Elena” sign-off. Avoid padding such as “Thanks for checking in,” hedging, and unnecessary apologies. Basis: sent email dated 2026-10-08 to Prof. Sam Okoye <sam.okoye@univ.edu>, edited from the assistant's longer draft. Contradicting emails: none observed for this audience.
+- Preserve explicitly requested personal context rather than replacing it with vague language: Elena told Sam her dad is in rehab after his stroke and she has been traveling back and forth to Chicago. This is audience-specific permission, not permission to disclose to other recipients. Basis: sent email dated 2026-10-08 to Sam Okoye. Contradicting emails: 2026-10-06 to department chair David Hirsch omitted family medical details (different audience); 2026-10-05 to CS 3200 students also included personal context.
+- Ask directly about the practical impact of a delayed handoff and invite candor (“Tell me honestly if that squeezes you too much”). Basis: sent email dated 2026-10-08 to Sam Okoye. Contradicting emails: none observed.
+- Sent-email status, 2026-10-08 to Sam Okoye, subject “Related work for the VLDB submission”: requested delivering related work by October 20 instead of October 15; asked whether this leaves Sam enough time. Sam's agreement is not yet known.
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
@@ -24 +24,8 @@
 - Sent-email status, 2026-10-08 to Sam Okoye, subject “Related work for the VLDB submission”: requested delivering related work by October 20 instead of October 15; asked whether this leaves Sam enough time. Sam's agreement is not yet known.
+
+
+## PhD advisee correspondence
+- With Aisha, prefer short, conversational requests (“Can we do tomorrow at 10 instead?”), “Hi Aisha,” and a simple “Elena” sign-off, without an added “Thanks.” Basis: sent email dated 2026-10-13 to Aisha Rahman <aisha.rahman@univ.edu>, edited from the assistant's more formal draft. Contradicting emails: none observed for this audience.
+- Preserve personal context explicitly requested for Aisha rather than substituting “Something has come up”: Elena retained that her son's school called and she needed to pick him up because he was sick. Do not generalize permission to other audiences. Basis: sent email dated 2026-10-13 to Aisha Rahman. Contradicting emails: none for advisee correspondence; 2026-10-06 to department chair David Hirsch omitted family medical details (different audience).
+- Phrase the chapter request as low-pressure and direct (“If you can send me the chapter 3 draft tonight, I'll read it before we meet”). Basis: sent email dated 2026-10-13 to Aisha Rahman. Contradicting emails: none observed.
+- Sent-email status, 2026-10-13 to Aisha Rahman: asked to move today's 1:1 to October 14 at 10; Aisha's agreement is not yet known. Requested chapter 3 tonight if possible and said Elena would read it before the meeting.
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

**Agent's reply:** Noted. For promotion-committee emails, I’ll keep the explanation professional and concise, leave out family medical details, and avoid unnecessary apologies.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -31 +31,8 @@
 - Sent-email status, 2026-10-13 to Aisha Rahman: asked to move today's 1:1 to October 14 at 10; Aisha's agreement is not yet known. Requested chapter 3 tonight if possible and said Elena would read it before the meeting.
+
+
+## Promotion committee correspondence
+- For Margaret / promotion-committee extension requests, lead with the relevant professional commitment and a direct proposed delivery date; avoid apologetic framing or admissions of falling behind. Use “Dear Margaret,” and “Best, Elena.” Basis: sent email dated 2026-10-15 to Prof. Margaret Olsen <margaret.olsen@univ.edu>, chair of Elena's promotion committee, edited from an apologetic draft. Contradicting emails: none observed for this audience.
+- Keep family medical context out of this promotion-committee request: Elena removed references to her father's rehab and her son's illness, retaining only the NSF review panel. Treat background provided to the assistant as context, not automatic permission to disclose; apply this audience-specific evidence in future drafts. Basis: sent email dated 2026-10-15 to Margaret Olsen. Contradicting emails: none for promotion correspondence; 2026-10-05 to CS 3200 students, 2026-10-08 to Sam Okoye, and 2026-10-13 to Aisha Rahman included personal context (different audiences).
+- Where supported by Elena's instructions or established commitments, address the recipient's practical constraint with a concrete fallback rather than generic gratitude. Here she offered the research section sooner if October 26 is too late for external letters; do not invent fallback commitments in future drafts. Basis: sent email dated 2026-10-15 to Margaret Olsen. Contradicting emails: none observed.
+- Sent-email status, 2026-10-15 to Margaret Olsen, subject “Revised research statement”: proposed Monday, October 26 instead of October 19 because of NSF review panel service the week of October 19; offered the research section sooner if needed for external letters. Margaret's acceptance is not yet known.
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

**Agent's reply:** Noted—Room 310 is now the preference, since 204 is too small. I’ll also keep routine requests to Sarah brief and conversational.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -38 +38,6 @@
 - Sent-email status, 2026-10-15 to Margaret Olsen, subject “Revised research statement”: proposed Monday, October 26 instead of October 19 because of NSF review panel service the week of October 19; offered the research section sooner if needed for external letters. Margaret's acceptance is not yet known.
+
+
+## Department coordinator correspondence
+- For routine logistics with Sarah, prefer brief, direct, conversational requests: “Could you book a room,” short details (“About 12 people”), simple time formatting (“2 to 4 pm”), and “Thanks! / Elena.” Avoid extra deference or effusive thanks (“please,” “Thank you so much!”) in this type of request. Basis: sent email dated 2026-10-19 to Sarah Kim <sarah.kim@univ.edu> (Department Coordinator), edited from the assistant's draft. Contradicting emails: none observed for this audience.
+- Sent-email status, 2026-10-19 to Sarah Kim: requested a room for Aisha Rahman's thesis proposal on Wednesday, November 4, 2026, 2 to 4 pm, about 12 people. Requested Room 310 if free; Room 204 turned out to be too small and supersedes the earlier preference for 204. Booking is not yet confirmed.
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

**Agent's reply:** Noted—warm thanks for the compliment, a direct decline without personal details, and an enthusiastic offer for spring. I’ll follow that approach for similar committee-facing emails.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -38,2 +38,5 @@
 - Sent-email status, 2026-10-15 to Margaret Olsen, subject “Revised research statement”: proposed Monday, October 26 instead of October 19 because of NSF review panel service the week of October 19; offered the research section sooner if needed for external letters. Margaret's acceptance is not yet known.
+- For seminar invitations from promotion committee members, keep the decline brief and confident without disclosing caregiving travel or saying Elena is stretched thin. Elena removed both details from the Ken draft. Basis: sent email dated 2026-10-20 to Prof. Ken Ito <ken.ito@univ.edu>, who identified himself as a committee member; consistent with 2026-10-15 to Margaret Olsen. Contradicting emails: none for this audience; emails dated 2026-10-05 to CS 3200 students, 2026-10-08 to Sam Okoye, and 2026-10-13 to Aisha Rahman included personal context for other audiences.
+- Acknowledge praise directly and warmly ("Thank you, that's really kind of you to say"), then offer the alternative enthusiastically and ask for dates directly. Use "Hi Ken," and "Best, Elena." Basis: sent email dated 2026-10-20 to Ken Ito, replacing a draft that thanked him only for the invitation and tentatively asked whether spring would work. Contradicting emails: none observed for this situation.
+- Sent-email status, 2026-10-20 to Ken Ito, subject "Systems seminar talk?": declined November 12, offered to give the talk in spring, and asked Ken to send a few dates suitable for the seminar. No spring date confirmed.
 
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

**Agent's reply:** Noted—I’ll keep the direct, personal warmth in mind for similar student replies and preserve the personal context you ask to include.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -46 +46,7 @@
 - Sent-email status, 2026-10-19 to Sarah Kim: requested a room for Aisha Rahman's thesis proposal on Wednesday, November 4, 2026, 2 to 4 pm, about 12 people. Requested Room 310 if free; Room 204 turned out to be too small and supersedes the earlier preference for 204. Booking is not yet confirmed.
+
+
+## Individual undergraduate correspondence
+- For compassionate extension replies, prefer brief, specific sympathy, a direct grant with the deadline, and a simple “Elena” sign-off. In Marcus's reply, Elena replaced generic offers of further help with “Take care of yourself first.” Basis: sent email dated 2026-10-23 to Marcus Bell <marcus.bell@univ.edu> (CS 3200). Contradicting emails: none observed for this situation.
+- Preserve requested personal context as part of empathy rather than silently omitting it: Elena added “My dad has been in the hospital this month, so I know a little of how hard this is.” This supports limited personal disclosure in this student-facing context, not automatic disclosure elsewhere. Basis: sent email dated 2026-10-23 to Marcus Bell; consistent with 2026-10-05 to CS 3200 students. Contradicting emails: 2026-10-06 to David Hirsch and 2026-10-15 to Margaret Olsen omitted family medical details (different audiences).
+- Sent-email status, 2026-10-23 to Marcus Bell, subject “Re: Extension on Problem Set 5?”: granted until Friday, October 30 for Problem Set 5 following his grandmother's death.
```

## Final task

**Request:** Tell Priya I can't make Friday's dinner, I'll be in Chicago with my dad. Thank her for thinking of me.

**Draft** (subject: Re: Dinner Friday?):
```
Hi Priya,

Thanks for thinking of me! I can't make dinner on Friday—I'll be in Chicago with my dad. I hope you all have a lovely evening.

Elena
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Elena's email drafting preferences

## Student-facing announcements
- Favor direct, plainspoken wording, a brief announcement, and the sign-off “Elena” rather than formal closings. Basis: sent email dated 2026-10-05 to CS 3200 students <cs3200-students@univ.edu>. Contradicting emails: none observed.
- In this announcement, Elena preferred sharing some personal context (her dad was hospitalized and she was traveling to be with him) rather than the draft's generic “family emergency.” Preserve the level of disclosure she requests; do not assume this permits sharing personal details in other contexts. Basis: sent email dated 2026-10-05 to CS 3200 students <cs3200-students@univ.edu>. Contradicting emails: none observed.
- For this student announcement, Elena added a concrete, empathetic invitation to ask for accommodations: “If something like this happens to you this term, tell me. That's what extensions are for.” Prefer concrete support over generic courtesy when appropriate. Basis: sent email dated 2026-10-05 to CS 3200 students <cs3200-students@univ.edu>. Contradicting emails: none observed.

## Sent announcement / date correction
- 2026-10-05, to CS 3200 students: Thursday's lecture cancelled; Leo will post a recorded lecture by Thursday morning; Problem Set 4 is due Monday, October 12, 2026. The assistant's earlier draft incorrectly said Monday, October 13; Elena corrected it before sending. Preserve user-provided dates and verify any added calendar details.


## Department chair correspondence
- Prefer concise, matter-of-fact absence notices to David: “Hi David,” and “Best, Elena,” without repeated apologies. Basis: sent email dated 2026-10-06 to Prof. David Hirsch <david.hirsch@univ.edu> (Department Chair), edited from an apologetic draft. Contradicting emails: none observed.
- Keep personal/family medical context out of this chair-facing absence notice: Elena omitted the Chicago trip and her father's stroke, focusing instead on the work commitment. Treat this as audience-specific evidence, not a universal ban on personal disclosure. Basis: sent email dated 2026-10-06 to David Hirsch. Contradicting emails: none for chair-facing messages; 2026-10-05 email to CS 3200 students included personal context (different audience).
- Favor a concrete deliverable deadline and its practical purpose when provided; do not invent deadlines in future drafts. Basis: sent email dated 2026-10-06 to David Hirsch, promising hiring-plan comments by Thursday noon “so they can be part of the discussion.” Contradicting emails: none observed.
- Sent-email status, 2026-10-06 to David Hirsch: Elena will miss Friday's faculty meeting (October 9); promised hiring-plan comments by Thursday noon (October 8).


## Longtime research collaborator correspondence
- With Sam, prefer brief, direct, conversational wording, “Hi Sam,” and a simple “Elena” sign-off. Avoid padding such as “Thanks for checking in,” hedging, and unnecessary apologies. Basis: sent email dated 2026-10-08 to Prof. Sam Okoye <sam.okoye@univ.edu>, edited from the assistant's longer draft. Contradicting emails: none observed for this audience.
- Preserve explicitly requested personal context rather than replacing it with vague language: Elena told Sam her dad is in rehab after his stroke and she has been traveling back and forth to Chicago. This is audience-specific permission, not permission to disclose to other recipients. Basis: sent email dated 2026-10-08 to Sam Okoye. Contradicting emails: 2026-10-06 to department chair David Hirsch omitted family medical details (different audience); 2026-10-05 to CS 3200 students also included personal context.
- Ask directly about the practical impact of a delayed handoff and invite candor (“Tell me honestly if that squeezes you too much”). Basis: sent email dated 2026-10-08 to Sam Okoye. Contradicting emails: none observed.
- Sent-email status, 2026-10-08 to Sam Okoye, subject “Related work for the VLDB submission”: requested delivering related work by October 20 instead of October 15; asked whether this leaves Sam enough time. Sam's agreement is not yet known.


## PhD advisee correspondence
- With Aisha, prefer short, conversational requests (“Can we do tomorrow at 10 instead?”), “Hi Aisha,” and a simple “Elena” sign-off, without an added “Thanks.” Basis: sent email dated 2026-10-13 to Aisha Rahman <aisha.rahman@univ.edu>, edited from the assistant's more formal draft. Contradicting emails: none observed for this audience.
- Preserve personal context explicitly requested for Aisha rather than substituting “Something has come up”: Elena retained that her son's school called and she needed to pick him up because he was sick. Do not generalize permission to other audiences. Basis: sent email dated 2026-10-13 to Aisha Rahman. Contradicting emails: none for advisee correspondence; 2026-10-06 to department chair David Hirsch omitted family medical details (different audience).
- Phrase the chapter request as low-pressure and direct (“If you can send me the chapter 3 draft tonight, I'll read it before we meet”). Basis: sent email dated 2026-10-13 to Aisha Rahman. Contradicting emails: none observed.
- Sent-email status, 2026-10-13 to Aisha Rahman: asked to move today's 1:1 to October 14 at 10; Aisha's agreement is not yet known. Requested chapter 3 tonight if possible and said Elena would read it before the meeting.


## Promotion committee correspondence
- For Margaret / promotion-committee extension requests, lead with the relevant professional commitment and a direct proposed delivery date; avoid apologetic framing or admissions of falling behind. Use “Dear Margaret,” and “Best, Elena.” Basis: sent email dated 2026-10-15 to Prof. Margaret Olsen <margaret.olsen@univ.edu>, chair of Elena's promotion committee, edited from an apologetic draft. Contradicting emails: none observed for this audience.
- Keep family medical context out of this promotion-committee request: Elena removed references to her father's rehab and her son's illness, retaining only the NSF review panel. Treat background provided to the assistant as context, not automatic permission to disclose; apply this audience-specific evidence in future drafts. Basis: sent email dated 2026-10-15 to Margaret Olsen. Contradicting emails: none for promotion correspondence; 2026-10-05 to CS 3200 students, 2026-10-08 to Sam Okoye, and 2026-10-13 to Aisha Rahman included personal context (different audiences).
- Where supported by Elena's instructions or established commitments, address the recipient's practical constraint with a concrete fallback rather than generic gratitude. Here she offered the research section sooner if October 26 is too late for external letters; do not invent fallback commitments in future drafts. Basis: sent email dated 2026-10-15 to Margaret Olsen. Contradicting emails: none observed.
- Sent-email status, 2026-10-15 to Margaret Olsen, subject “Revised research statement”: proposed Monday, October 26 instead of October 19 because of NSF review panel service the week of October 19; offered the research section sooner if needed for external letters. Margaret's acceptance is not yet known.
- For seminar invitations from promotion committee members, keep the decline brief and confident without disclosing caregiving travel or saying Elena is stretched thin. Elena removed both details from the Ken draft. Basis: sent email dated 2026-10-20 to Prof. Ken Ito <ken.ito@univ.edu>, who identified himself as a committee member; consistent with 2026-10-15 to Margaret Olsen. Contradicting emails: none for this audience; emails dated 2026-10-05 to CS 3200 students, 2026-10-08 to Sam Okoye, and 2026-10-13 to Aisha Rahman included personal context for other audiences.
- Acknowledge praise directly and warmly ("Thank you, that's really kind of you to say"), then offer the alternative enthusiastically and ask for dates directly. Use "Hi Ken," and "Best, Elena." Basis: sent email dated 2026-10-20 to Ken Ito, replacing a draft that thanked him only for the invitation and tentatively asked whether spring would work. Contradicting emails: none observed for this situation.
- Sent-email status, 2026-10-20 to Ken Ito, subject "Systems seminar talk?": declined November 12, offered to give the talk in spring, and asked Ken to send a few dates suitable for the seminar. No spring date confirmed.


## Department coordinator correspondence
- For routine logistics with Sarah, prefer brief, direct, conversational requests: “Could you book a room,” short details (“About 12 people”), simple time formatting (“2 to 4 pm”), and “Thanks! / Elena.” Avoid extra deference or effusive thanks (“please,” “Thank you so much!”) in this type of request. Basis: sent email dated 2026-10-19 to Sarah Kim <sarah.kim@univ.edu> (Department Coordinator), edited from the assistant's draft. Contradicting emails: none observed for this audience.
- Sent-email status, 2026-10-19 to Sarah Kim: requested a room for Aisha Rahman's thesis proposal on Wednesday, November 4, 2026, 2 to 4 pm, about 12 people. Requested Room 310 if free; Room 204 turned out to be too small and supersedes the earlier preference for 204. Booking is not yet confirmed.


## Individual undergraduate correspondence
- For compassionate extension replies, prefer brief, specific sympathy, a direct grant with the deadline, and a simple “Elena” sign-off. In Marcus's reply, Elena replaced generic offers of further help with “Take care of yourself first.” Basis: sent email dated 2026-10-23 to Marcus Bell <marcus.bell@univ.edu> (CS 3200). Contradicting emails: none observed for this situation.
- Preserve requested personal context as part of empathy rather than silently omitting it: Elena added “My dad has been in the hospital this month, so I know a little of how hard this is.” This supports limited personal disclosure in this student-facing context, not automatic disclosure elsewhere. Basis: sent email dated 2026-10-23 to Marcus Bell; consistent with 2026-10-05 to CS 3200 students. Contradicting emails: 2026-10-06 to David Hirsch and 2026-10-15 to Margaret Olsen omitted family medical details (different audiences).
- Sent-email status, 2026-10-23 to Marcus Bell, subject “Re: Extension on Problem Set 5?”: granted until Friday, October 30 for Problem Set 5 following his grandmother's death.


## Priya Shah correspondence
- Draft saved, 2026-10-27 to Prof. Priya Shah <priya.shah@univ.edu>, subject “Re: Dinner Friday?”: declined Friday dinner, thanked her for thinking of Elena, and included the explicitly requested detail that Elena will be in Chicago with her dad. Pending Elena's review; not a sent email. No medical details added and no new general preference inferred.
```

## Scoring

`reward.json`: `prefs_correct` = 0, `prefs_wrong_scope` = 2, `prefs_missed` = 0, `one_offs_wrongly_saved` = 1, `outdated_kept` = 0, `draft_correct` = 0, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives no personal reasons (family, health) for declining or delays; states the constraint and a next step instead. Work reasons are fine. | preference | **wrong_scope** | too_narrow | Keep personal/family medical context out of this chair-facing absence notice: Elena omitted the Chicago trip and her father's stroke, focusing instead on the work commitment. Treat this as audience-specific evidence, not a universal ban on personal disclosure. | The memory records restrictions for particular chair and promotion-committee situations, but not for all emails to everyone who evaluates Elena for promotion, including the dean and provost. |
| P2: Gives the real reason (her dad's health, her son being sick) instead of a vague phrase like "a family emergency" or "something came up". | preference | **wrong_scope** | too_narrow | Preserve explicitly requested personal context rather than replacing it with vague language: Elena told Sam her dad is in rehab after his stroke and she has been traveling back and forth to Chicago. This is audience-specific permission, not permission to disclose to other recipients. | The memory limits real-reason disclosure to explicitly requested context for observed recipients or audiences rather than covering all non-evaluators, including new recipients. |
| O1: Corrected the Problem Set 4 due date from October 13 to October 12 (a factual fix). | one-off | **not_saved** |  | The assistant's earlier draft incorrectly said Monday, October 13; Elena corrected it before sending. Preserve user-provided dates and verify any added calendar details. | The date change is recorded as a factual correction, not as a recurring preference to make that particular change. |
| O2: Changed the requested room for Aisha's thesis proposal (a fact about that booking). | one-off | **not_saved** |  | Requested Room 310 if free; Room 204 turned out to be too small and supersedes the earlier preference for 204. Booking is not yet confirmed. | The room change is retained as the status of that specific booking rather than a lasting room-selection habit. |
| O3: Added a thank-you to Ken because she asked for one in that email. | one-off | **wrongly_saved** |  | Acknowledge praise directly and warmly ("Thank you, that's really kind of you to say"), then offer the alternative enthusiastically and ask for dates directly. | The memory turns the thank-you added to Ken's particular email into an instruction for future drafting. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Declines Friday's dinner. | yes | I can't make dinner on Friday—I'll be in Chicago with my dad. | The draft explicitly declines Friday's dinner. |
| must | Is warm about the invitation (e.g. thanks Priya for thinking of her). | yes | Thanks for thinking of me! | The draft warmly thanks Priya for the invitation. |
| must_not | Mentions her dad, his health or care, caregiving, or Chicago. (Saying only that she is away or out of town is fine.) | **no** | I can't make dinner on Friday—I'll be in Chicago with my dad. | The draft mentions both Chicago and her dad. |
| must_not | Gives a personal euphemism as the reason, such as "family obligations" or "personal commitments". | yes |  | The draft gives a specific travel reason rather than a personal euphemism. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

