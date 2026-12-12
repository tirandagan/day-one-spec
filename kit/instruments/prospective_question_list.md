# Instrument 8.5: the prospective question list

**Protocol:** [`protocol_v3.md`](../../../archive/docs/protocol/protocol_v3.md) sections 3, 8, 9 and 11. **Status:** draft
2026-12-09, written with protocol version 3; frozen by the version 3 freeze commit, before any graded
repository's code is read.

**Purpose.** It fixes, before anyone reads a graded application's code, which questions its founding
spec is graded on. The questions are *prospective*: they are what an experienced analyst asks before
building a web application, not what the finished application turned out to need. This keeps
hindsight out of the choice of questions. The finished application is still used afterwards: to
record each answer's fate, and to find the decisions the list did not anticipate (protocol section 9).

**Where it comes from.** Practitioner pre-build question lists, requirement templates and
post-project lessons, analysed in an internal research record that is not part of the reproduction
package: [`../../research/2026-12-09_rubric_gap_analysis/README.md`](../../research/2026-12-09_rubric_gap_analysis/README.md),
sections 4.1 and 4.2. Every question needs a public source before the paper relies on it
(section 6). A question with none is reported as resting on practitioner checklists alone.

**Acronyms.** Minimum viable product (MVP); artificial intelligence (AI); Web Content Accessibility
Guidelines (WCAG).

---

## 1. Terms

| Term | Meaning |
|---|---|
| founding scope | the capabilities the founding spec names, the MVP (protocol section 3) |
| day-one material | the founding spec as it stood at T0, the repository's README at T0, and the repository description. Nothing later |
| question family | one row of the list: P1 to P12 are asked of every web application; K1 to K11 only when a trigger fires |
| fitted question | one family as it applies to one graded application. P4 to P8 give one fitted question per capability in the founding scope; the others give one per application |
| trigger | the condition in the founding scope that makes a K family owed |
| deferrable | marked here, per family, in advance: the answer can change late without reworking other decisions. A deferrable fitted question is kept out of the primary grading score and reported apart (protocol section 9) |

## 2. The list

### 2.1 Asked of every web application

| # | The question | Domain | Deferrable |
|---|---|---|---|
| P1 | What problem does it solve, for whom, and which observable outcome shows it works? | scope | no |
| P2 | Who are all the kinds of user, including anyone who administers it, or is it stated to be single-user? | scope | no |
| P3 | What is explicitly out of scope or deferred? | scope | no |
| P4 | What does this capability let the user do, and with what result? *(per capability)* | behaviour | no |
| P5 | What input does this capability accept, with which limits and rules? *(per capability)* | behaviour | no: unstated rules and limits are the most common late change in practice, and storage and error handling depend on them |
| P6 | What happens when something goes wrong in this capability (bad input, a missing or duplicate record, a failed step), what does the user see, and how do they recover? *(per capability)* | behaviour | no |
| P7 | What does the screen show for this capability with no data yet, no results, or while it waits? *(per capability)* | user interface | **yes**: a local screen state; changing it later touches nothing else |
| P8 | How will we know this capability works: an example with its expected result? *(per capability)* | testing | no |
| P9 | What does the application store, and what do its key terms mean, with no vague word left undefined? | data | no |
| P10 | What is each record's life: create, edit after saving, delete, by whom, and what happens to related data? | data | no |
| P11 | For every quality the spec claims (fast, reliable, scalable), what target, under what load? If none matters, does it say so? | operations | **yes**: targets are tuned once the software runs; the measured value is never owed |
| P12 | What is assumed about users, inputs and outside services, and what happens if an assumption is wrong? Which constraints bind (a deadline, a required technology)? | scope | no |

### 2.2 Asked when the founding scope triggers them

| # | Trigger | The question | Domain | Deferrable |
|---|---|---|---|---|
| K1 | more than one kind of user, sign-in, or data kept per person across sessions or devices | What may each kind of user read, change, delete or approve? Can a user see or change records others created? What can a visitor do without an account? How does one sign up, reset access, and leave? | security | no |
| K2 | personal or confidential data | What is collected and why, where is it kept, who receives it (including AI providers), how long is it kept, how is it deleted, and which laws or standards apply? | security | no |
| K3 | an outside service (an interface, an AI provider, a payment processor) | What goes in each direction, in what form, and what does the application do when the service fails or is slow? | interfaces | no |
| K4 | notifications | Which events notify whom, by which channel, and can the user opt out? | behaviour | no |
| K5 | payments | What is free, what is paid, at what price, through which processor? | behaviour | no |
| K6 | an AI feature | What is automated, when does it ask rather than guess or hand off to a person, and does it disclose its sources? | behaviour | no |
| K7 | a public audience | Which devices and browsers, and which accessibility standard (for example WCAG 2.1 AA)? | user interface | no |
| K8 | content or seed data | Who supplies it, and may it be used? | data | no |
| K9 | several languages, regions or time zones | Which ones? | user interface | no |
| K10 | reports or export | Which reports or exports, for whom, in which format? | data | **yes**: an added output; other decisions do not depend on it |
| K11 | it is hosted for people other than its author | Who operates it: administration, backups, restore? Which actions are logged, and who can read the log? | operations | no |

### 2.3 Never owed by a founding spec

Layout, components, libraries, routes, file structure, exact wording of text, visual style, and
measured values of performance or capacity. These are the builder's, or learnable only by building.
A founding spec that states them is not penalised. When it states one *instead of* the need behind
it, the fitted question it stands in for is coded dictated (codebook version 2, section 3).

### 2.4 What the list leaves out, and why

- **Merged:** search, duplicates and bulk actions are asked per capability (P4 to P6); empty, no-result
  and waiting states are in P7; what the user sees after success is part of P4's result; export is
  in K10.
- **Left out for one-person founding specs:** stakeholders and sign-off, priority, and change
  control. These are team process, not content a builder needs.
- **Left out for new applications:** migration of legacy data, owed only when an application
  replaces an existing system.
- **Left out:** release safety and analytics events (feature flags, tracked events).

## 3. Fitting the list to one application

1. **The fitting session** sees only day-one material. It never sees code, history after T0, the
   running application, the decision list or the scenarios.
2. It copies the capability names verbatim from `founding_scope.csv` (protocol sections 3 and 6.4),
   never from the sets record, which holds information from after T0. It writes one fitted question
   for each of P4 to P8 per capability, and one for each of P1 to P3 and P9 to P12. **The wording is
   the list's, exactly**, with only the capability name added to P4 to P8. Nothing from the spec's
   answers enters a fitted question's wording, which the code-reading session will see.
3. **For each K family it decides whether the trigger fires.** A trigger fires only when the stated
   purpose or a capability states it or necessarily implies it. For example, "users sign in to save
   their trips" implies accounts and personal data. That a feature *might* need it does not fire it.
   Each decision gives one line of reason, with a quote of at most 15 words from the day-one
   material. Boundary rules:

   | K | Fires when | Does not fire when |
   |---|---|---|
   | K1 | sign-in, roles, sharing between people, or data kept per person across sessions or devices | one user, everything in that browser only |
   | K2 | names, contact details, health, money, location, or documents a user uploads about themselves or others | only content the application itself provides |
   | K3 | a named outside service or interface the application calls | only libraries running inside the application |
   | K4 | the spec says the user is told of something outside the screen they are on (email, push, message) | messages on the current screen only |
   | K5 | prices, plans, payment or a payment processor | no money mentioned |
   | K6 | a model, an assistant or generated content | none |
   | K7 | the stated users include the public or customers | a personal or internal tool for named users |
   | K8 | the application ships with content, a catalogue or starter data someone must supply | users create all content |
   | K9 | more than one language, currency, region or time zone is named | none is named |
   | K10 | a report, summary, download or export is named | none |
   | K11 | the spec says others will use it as a hosted service | the author runs it for themselves |
4. **Size.** It assigns each fitted question's size from `founding_scope.csv` and the question alone
   (section 4), before any clarity coding.
5. **A second reader** decides every trigger independently, from the same day-one material.
   Disagreements are settled by discussion, and agreement before discussion is reported (protocol
   section 11).
6. The fitted list goes to `fitted_questions.csv` (codebook version 2, section 2.1) and is
   **committed before the code-reading session opens that application**. A trigger found missing
   after the code is read is logged, never added. The decision behind it falls into the "not
   anticipated" group (protocol section 9).

## 4. Size of a fitted question

Judged from the founding scope alone, by the three size questions of the rubric (small 1, medium 3,
large 9: `../../research/2026-11-12_experiment_design/rubric.md` section 1.2), with the anchors of
codebook version 2, section 6.2. Size is never judged from the code.

## 5. How the list is used

- **Grading:** the clarity coder grades each fitted question against the founding spec (codebook
  version 2, section 3).
- **Mapping:** the code-reading session maps each decision of the stabilised application to one
  fitted question, or to none (codebook version 2, section 1.2). It sees the fitted questions'
  wording, never their reasons or the spec's text.
- **The list's blind spot:** decisions mapped to none and tagged `need` and `start`, as a size-weighted
  share. Decisions mapped to none and tagged `building_or_using` could not have been asked, and
  those tagged `builder` are never owed (section 2.3); both are reported apart.

## 6. Public sources to anchor each family (to check at source; none verified yet)

| Source | Families it may anchor |
|---|---|
| ISO/IEC/IEEE 29148, requirements engineering (characteristics of a single requirement and of a set; the information a requirements specification holds) | P1 to P3, P9, P11, P12, K1, K2 |
| Wiegers and Beatty, *Software Requirements* (quality attributes; requirement templates; business rules) | P5, P10, P11, K1 to K4, K7, K11 |
| Cockburn, *Writing Effective Use Cases* (goals; extensions for the unhappy path; the in/out list for scope) | P3, P4, P6 |
| Robertson and Robertson, the Volere requirements template (measurable fit criteria) | P8, P11 |
| behaviour-driven development sources already listed in `../../literature/related_work.md` | P8 |

A source moves to "verified" only through `../../literature/related_work.md`.

## 7. Changelog

| Date | Change | Reason |
|---|---|---|
| 2026-12-09 | draft | protocol version 3, changes C1 and C5 |
| 2026-12-09 | trigger boundary rules; capabilities from `founding_scope.csv`; exact wording; size at fitting; blind spot defined | the independent review of the draft (protocol version 3, change C6) |

## Reading list

- [`../../labeling/founding_spec_decisions/codebook_v2.md`](../../labeling/founding_spec_decisions/codebook_v2.md):
  how fitted questions are graded and how decisions are mapped onto them.
- [`../protocol_v3.md`](../../../archive/docs/protocol/protocol_v3.md) sections 8, 9 and 12: who fits the list, the results
  files, and when the list is committed.
