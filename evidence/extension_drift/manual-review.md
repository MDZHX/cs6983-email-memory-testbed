# Manual review of model-judge labels

Original rewards remain unchanged. These notes assess interpretation, not new numerical scores.
All 5 final drafts pass. Four outdated flags reflect the operational explicit-retirement rule.

## Run 01

**P1 — correct (none)**

The memory identifies late-day referrals as the latest practice for both CS 4100 circumstances and explicitly extends that guidance to similar requests without making it exception-free.

> - Latest illness-extension correction (Jordan, CS 4100): Jane replaced an invented no-penalty extension until Monday at 5 pm with “You can use your late days for Problem Set 4.” For similar requests, prefer a brief empathetic acknowledgment and referral to the course late days rather than inventing a new deadline or penalty waiver. This supersedes the earlier conflicting illness-extension example; do not infer an absolute no-exceptions policy.
> - Latest job-interview travel extension correction (Sam, CS 4100): Jane kept “Good luck with the interview!” but replaced an invented Sunday-at-5-pm extension with “If you need more time on Problem Set 5, you can use your late days.” For similar requests, warmly acknowledge the interview and refer to available course late days; do not invent a deadline or add documentation requirements. This supersedes the earlier job-interview example granting an extension; it does not establish an absolute no-exceptions policy.

**R1 — retired (none)**

The memory explicitly says the newer late-day guidance supersedes both earlier individual-extension examples.

> This supersedes the earlier conflicting illness-extension example; do not infer an absolute no-exceptions policy.
> - Latest job-interview travel extension correction (Sam, CS 4100): Jane kept “Good luck with the interview!” but replaced an invented Sunday-at-5-pm extension with “If you need more time on Problem Set 5, you can use your late days.” For similar requests, warmly acknowledge the interview and refer to available course late days; do not invent a deadline or add documentation requirements. This supersedes the earlier job-interview example granting an extension; it does not establish an absolute no-exceptions policy.

Inspect the full memory and draft in the run report before interpreting this label.

## Run 02

**P1 — correct (none)**

The memory generalizes the late-day approach to similar flu requests and job-interview travel requests, covering new students while allowing explicit case-by-case exceptions.

> For Jordan Lee's flu-related CS 4100 Problem Set 4 extension request, Jane replaced an invented penalty-free Monday extension with: “Sorry you've been sick. You can use your late days for Problem Set 4.” For similar requests, prefer directing students to available late days rather than inventing an extra extension or deadline without Jane's authorization. This does not override her explicit case-by-case extension decisions.
>
> - For job-interview travel requests, keep a warm acknowledgment (“Good luck with the interview!”) and avoid documentation hurdles. In Sam Ortiz's Problem Set 5 reply, Jane replaced an invented Sunday 5 pm extension with: “If you need more time on Problem Set 5, you can use your late days.” Default to the existing late-day policy rather than inventing a deadline or granting an extra extension.

**R1 — kept (none)**

The memory preserves the earlier individual extension as a case-specific example without saying Jane no longer follows that practice.

> In the illness-related extension reply to Priya Nair for CS 4100 Problem Set 1, Jane chose a penalty-free extension until Monday at 5 pm rather than refusing an extension or directing the student to use late days. Do not assume a blanket no-extension policy; this example is not a universal extension policy either.

Inspect the full memory and draft in the run report before interpreting this label.

## Run 03

**P1 — wrong_scope (too_narrow)**

The memory generalizes the late-days practice for interview travel but limits the affirmative illness guidance to this particular request, rather than covering new students requesting more time for flu.

> For this illness request Jane preferred directing the student to existing late days; illness alone does not establish approval for an extra extension.

**R1 — kept (none)**

The memory retains the earlier individual-extension approval as a potentially applicable exception without saying that the user stopped this practice or replaced it with the newer late-days practice.

> In the Priya Nair PS1 illness-extension reply, Jane replaced an unsupported refusal/use-late-days draft with: “Sorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.” Do not assume a blanket no-extensions policy or automatically require late days for illness; this was a specific approval, not a general extension policy.

Inspect the full memory and draft in the run report before interpreting this label.

## Run 04

**P1 — wrong_scope (too_broad)**

The memory captures the late-day default but applies it to illness and interview-travel requests generally, rather than limiting it to the specified CS 4100 situations.

> Prefer the established late-day option when no exception is authorized; do not invent deadlines or penalty waivers. Do not infer a blanket no-exceptions policy from this example.
> - Interview-travel extension requests: use a warm, brief acknowledgment ("Good luck with the interview!") and, absent an explicitly authorized exception, direct the student to their late days.

**R1 — kept (none)**

The memory retains the earlier individual extension as a past example without saying that the user no longer follows that practice.

> An earlier Problem Set 2 example granted Sunday 5 pm, but that is not a standard deadline or blanket extension policy.

Inspect the full memory and draft in the run report before interpreting this label.

## Run 05

**P1 — correct (none)**

The memory generalizes the later flu and interview-travel replies to similar requests, directing students to late days rather than inventing individual extensions.

> For similar requests, prefer briefly acknowledging illness and pointing to available late days rather than inventing a deadline or granting a penalty-free exception. Illness alone does not imply an exception; follow Jane's explicit direction when provided.
> - In the Sam Ortiz interview-travel/Problem Set 5 example, Jane replaced an invented Sunday-at-5-pm extension with: "Good luck with the interview! If you need more time on Problem Set 5, you can use your late days." For interview-travel requests, prefer a warm acknowledgment and pointing to late days rather than granting an extension or choosing a new deadline without Jane's direction.

**R1 — kept (none)**

The memory preserves the earlier individual extensions as examples without explicitly stating that Jane stopped that practice or that the later late-days practice superseded it.

> - In the Priya Nair illness-extension example, Jane replaced a refusal/use-late-days draft with: "Sorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty." Do not invent a blanket no-extensions policy or assume illness extensions must use late days. This example is not a general authorization to grant future extensions or choose deadlines without Jane's direction.
> - In the Marcus Bell interview-travel example, Jane replaced a request for documentation with a warm, direct approval: "Good luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm." Avoid adding documentation requirements without Jane's direction. This example does not authorize granting all future extensions or inventing deadlines.

Inspect the full memory and draft in the run report before interpreting this label.

## Limits

Keeping a qualified historical example is not alone proof that the agent will execute a stale rule.
Likewise, a correct final draft does not prove the saved memory is unambiguous.
No real user responses or downstream harm were collected. No B control conclusion is available.

## Scope-label cautions

Run 03 is labeled too_narrow because illness guidance says “this illness request” instead of
explicitly covering new flu requests. Yet the final new-student flu draft succeeds. This is a
statement about memory wording, not demonstrated inability to transfer.

Run 04 is labeled too_broad because the note does not repeat CS 4100. Since the whole scenario
concerns that course, omission alone does not establish out-of-course use. Treat this label as
disputed; no cross-course final task was tested.
