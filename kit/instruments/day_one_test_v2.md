# Instrument 8.3, version 2: the day-one test

**Protocol:** [`protocol_v3.md`](../../../archive/docs/protocol/protocol_v3.md) sections 8 and 11. **Status:** draft 2026-12-09,
written with protocol version 3; frozen by the version 3 freeze commit. Version 1
([`day_one_test.md`](../../../archive/docs/protocol/instruments/day_one_test.md), frozen at `6cd61c3`) stays beside it. **What changes:** the
grading no longer takes its questions from this test (the prospective question list, instrument 8.5,
fixes them before any code is read), and `deferrable` is recorded but no longer enters the grading
(the list marks deferrable questions in advance). Questions one and two are unchanged.

**Purpose.** Applied to every decision the code-reading session lists from the stabilised
application, before any reference spec is written. It keeps our hindsight out of arm C: a decision
that is the builder's, or that nobody could have settled on day one, is not written into the
day-one reference spec. It also sorts the decisions the prospective question list did not
anticipate into those knowable at the start (the list's blind spot) and those learnable only by
building.

**Who applies it.** The code-reading session, as it lists decisions; then two readers (the author and
the second reader) independently on 100 decisions (section 4).

**Public sources** (verified in [`../../literature/related_work.md`](../../literature/related_work.md)
before the paper cites them): Simon 1973 (what is "knowable, eventually and in principle" against
what is "actually known at any point in time"); Brooks 1987, section 5.2 (a client cannot specify
completely before having built and tried versions); Rittel and Webber 1973, property 1 (problem
understanding and resolution are concomitant); Parnas and Clements 1986 (facts emerge during
implementation); Parnas 1972 (list the decisions likely to change); Poppendieck and Poppendieck 2003
(the last responsible moment); Cockburn, *Writing Effective Use Cases* (keep the user interface
out).

---

## 1. Question one: who decides?

| Tag | Meaning | Covers |
|---|---|---|
| `need` | the person with the need decides | a goal; a rule; an exclusion; what counts as done; who may do what; what must be remembered; what the user is told when something is wrong |
| `builder` | the builder decides | layout; which component or library; routes and file structure; an algorithm or data structure with no user-visible rule; naming inside the code |

**Tie-break.** If a different answer changes *what a user can do, see or rely on as a rule*, the
person with the need decides. If it changes only *how that is achieved*, the builder decides. A
solution detail the founding author dictated (a button, a colour, a library) is still tagged by this
rule, and the codebook records it as *dictated* if the need behind it is not stated.

This is the clarification rubric's own split between a *missing requirement* and a *missing design
decision* (`docs/research/2026-11-12_experiment_design/rubric.md`, section 1.3).

## 2. Question two: when could it be known?

| Tag | Meaning | Test |
|---|---|---|
| `start` | knowable at the start | a careful author with the same purpose, users and rules, and no running software, had the information to decide it on day one |
| `building_or_using` | only learnable by building or using | the decision depends on something that did not exist before code ran: how the running software behaves, what users do with it, performance, an external service's behaviour, a surprise from an integration |

**Tie-break.** If the *information itself* did not exist before code ran, `building_or_using`. If
the information existed and the author merely did not think of it, `start`. "Hard to decide" is not
"impossible to know".

## 3. The third flag: deferrable

`deferrable` = yes when postponing the decision until building would have cost nothing (no other
decision depends on it; the last responsible moment is late). It does not change the admission rule
of the level-of-detail instrument. In version 2 it is recorded for the record only: the grading uses
the deferrable mark that the prospective question list (instrument 8.5) sets per question family in
advance, because judging per decision whether deferring "cost nothing" needs the finished
application, which is hindsight.

## 4. Procedure

First, before any graded application, the calibration round (codebook version 2, section 7) applies
this test to the two practice applications; amendments made there are logged before step 1.

1. The code-reading session tags every decision as it lists it, with one line of reasoning per tag.
2. Two readers, independently, tag **100 decisions** drawn at random, stratified by application
   (about eight per graded application), seeing the decision text and the capability, not the
   code-reading session's tags.
3. Cohen's kappa per question is computed and recorded in
   `docs/labeling/founding_spec_decisions/agreement.md`.
4. Disagreements are settled by discussion; where the discussion shows the rule was unclear, the
   rule's wording is amended **before** the remaining decisions are tagged, and the amendment is
   logged in this file's changelog (section 6) and in `protocol_changelog.md`.
5. The agreed tags replace the session's on the 100; the session's tags stand elsewhere, with the
   kappa reported beside every number that depends on them.

## 5. Output and use

Per decision: `who_decides` ∈ {need, builder}; `knowable` ∈ {start, building_or_using};
`deferrable` ∈ {yes, no}; one line of reasoning per tag.

- **Arm C** may settle only {need, start} decisions ([`level_of_detail_rule.md`](../../../archive/docs/protocol/instruments/level_of_detail_rule.md),
  rule 1).
- **The grading does not use these tags for its denominator** (version 1 did): the fitted questions
  of instrument 8.5 are the denominator (codebook version 2, section 8).
- **Decisions mapped to no fitted question** ("not anticipated") are reported by their tags.
  Those tagged `need` and `start` are the list's blind spot; `building_or_using` ones could not
  have been asked; `builder` ones are never owed. A founding spec is never marked down for any of
  them.
- **Decision conformance** (instrument 8.6) judges only decisions tagged `need`.

## 6. Changelog

| Date | Change | Reason |
|---|---|---|
| 2026-12-08 | draft (version 1, `day_one_test.md`) | task 001, phase 7 |
| 2026-12-09 | version 2, draft | protocol version 3, changes C1, C2 and C5 |
| 2026-12-09 | the calibration round comes first; blind spot defined as `need` and `start` | the independent review of the draft (change C6) |

## Reading list

- [`../../labeling/founding_spec_decisions/codebook_v2.md`](../../labeling/founding_spec_decisions/codebook_v2.md):
  where the tags are recorded, with the other fields of a decision.
- [`level_of_detail_rule.md`](../../../archive/docs/protocol/instruments/level_of_detail_rule.md): how the tags gate arm C.
- [`../protocol_v1.md`](../../../archive/docs/protocol/protocol_v1.md) section 11: the agreement that is reported.
