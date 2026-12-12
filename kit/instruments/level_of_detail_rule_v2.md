# Instrument 8.1b, version 2: the level-of-detail rule

**Protocol:** [`protocol_v4.md`](../../../archive/docs/protocol/protocol_v4.md) section 8. **Status:** draft 2026-12-10, written
with protocol version 4; frozen with template version 2 by the version 4 freeze commit. Version 1
([`level_of_detail_rule.md`](../../../archive/docs/protocol/instruments/level_of_detail_rule.md), frozen at `6cd61c3`) stays beside it. **What
changes:** the rules now point at the pages of the linked wiki
([`reference_spec_template_v2.md`](reference_spec_template_v2.md)) instead of numbered sections, and
rule 7 is new: the index, the roadmap and the task files add no decision. Rules 1, 2, 5 and 6 are
unchanged in substance.

**Purpose.** Fixes what each arm's spec may say, so that "more specification" means one thing
across the four arms and the hindsight guards of the protocol (section 14) hold by construction.
Applied sentence by sentence to a reference spec before it is frozen; the check is logged.

**Public sources.** Binamungu, Embury and Konstantinou 2020 (the principle of elimination of
technical vocabulary); the Cucumber "Writing better Gherkin" guidance (declarative over imperative,
the test "will this wording need to change if the implementation does?"); Cockburn, *Writing
Effective Use Cases* (keep the user interface out); Zowghi and Gervasi 2003 (sufficient, not
absolute, completeness); Boehm and Turner 2004 (do not specify what is riskier to specify than to
leave open).

---

## 1. The six rules

1. **Admission.** A decision is settled in arm C only if its tags are *the person with the need
   decides* **and** *knowable at the start* ([`day_one_test.md`](../../../archive/docs/protocol/instruments/day_one_test.md)). A decision
   tagged *builder decides* goes to `left_to_builder.md` as an open line and is never
   settled in C or D. A decision tagged *only learnable by building or using* is excluded from C and
   stated in D, tagged `[built]`.
2. **Form.** One decision, one sentence, stated as a rule or a fact about what the user can do,
   see, or rely on. No screen, page, route, button, menu, component, file, folder, table, column,
   library or framework name of the application anywhere in C (the spec's own file names and
   links are not the application's). The test for every sentence: *would this wording have
   to change if the application were implemented differently but behaved the same?* If yes, the
   sentence is rewritten or moved to D.
3. **Trace.** Every sentence in `capabilities/`, `data.md`, `rules.md` and `access.md` (and, in D,
   `design/built_decisions.md`) traces to one decision card (`[d:<id>]`) or to a founding-spec
   passage (`[f:<passage>]`). A sentence with no trace is removed. Nothing enters a
   reference spec that the finished application does not show a decision about (necessity, not
   completeness: `howto_to_best_practices.md` section 7.3).
4. **Scope.** The capability list of `product.md`, the pages of `capabilities/` and the lines of
   `roadmap.md` are the founding scope, verbatim, in the founding spec's order. A capability the
   founding spec did not name is never added to any arm, however prominent in the stabilised
   application; it is logged as a follow-on feature in the sets record.
5. **Arm D.** D is C plus the folder `design/` ("Design as built") and the `[built]` decisions,
   with links to them from its index and its task files. D is the
   ceiling of the design, not a model of a good spec, and is described as such wherever it appears.
6. **No word budget.** Word counts are reported per arm beside the results, never used to trim.
7. **Index, roadmap and tasks add nothing.** Every line of `INDEX.md`, `roadmap.md` and `tasks/` is a
   link, a capability's name, or a restatement of a traced sentence of the capability page it
   belongs to. The roadmap orders capabilities as the founding spec does and sequences nothing
   technical. Every file is listed in `INDEX.md`, every link resolves, and C and D have the same
   files apart from D's `design/`.

## 2. The check

Before the freeze, a session other than the writer applies rules 1 to 5 and 7 to every sentence and
records, per spec: sentences checked, sentences rewritten (rule 2), sentences removed (rule 3),
decisions moved to `left_to_builder.md` (rule 1), capabilities refused (rule 4), lines of the index,
roadmap or tasks rewritten or removed (rule 7). The link and listing checks of rule 7 run by script.
The log is committed with the spec.

## 3. What this rule does not do

It does not judge whether a settled decision is *right*; that is the fate field of the codebook,
judged against the stabilised application. It does not decide which decisions exist; that is the
code-reading session's list. It does not touch arm B.

## Reading list

- [`reference_spec_template_v2.md`](reference_spec_template_v2.md): the pages the rule is applied to.
- [`day_one_test.md`](../../../archive/docs/protocol/instruments/day_one_test.md): the tags rule 1 reads.
- [`../../labeling/founding_spec_decisions/codebook_v2.md`](../../labeling/founding_spec_decisions/codebook_v2.md):
  the decision cards the traces point to.
