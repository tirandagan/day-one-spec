# Instrument 8.1a, version 2: the reference spec as a linked wiki

**Protocol:** [`protocol_v4.md`](../../../archive/docs/protocol/protocol_v4.md) sections 7 and 8. **Status:** draft 2026-12-10,
written with protocol version 4; frozen by the version 4 freeze commit, before any reference spec is
written. Version 1 ([`reference_spec_template.md`](../../../archive/docs/protocol/instruments/reference_spec_template.md), frozen at
`6cd61c3`) stays beside it.

**What changes from version 1.** The *form* of arms C and D, never their content. Version 1 was one
document of nine sections. Version 2 spreads the same nine sections over a small linked wiki: an
index the agent reads first, one page per capability, one page per remaining section, a roadmap, and
one task file per capability. The agent opens a page only when the work in hand needs it. What each
sentence may say is still fixed by the level-of-detail rule
([`level_of_detail_rule_v2.md`](level_of_detail_rule_v2.md)), so C and D still differ only in what
they state, and share one form.

**Why.** A coding agent works best with little loaded at once and clear pointers to the rest; one long
document is either loaded whole or summarised away when the session's context is compressed, which
would handicap the fullest arm most. The layout follows the practitioner pattern of a linked
knowledge base behind an index (Karpathy, "LLM Wiki", 2026), and the planning-then-tasks structure of
a practitioner starter kit for agent-built web applications (the Baseline Spec Project: an index, a
product brief, pages and functionality, a roadmap, numbered task files, implementation logs).

**Who writes, and sees what** (protocol section 8). Unchanged from version 1, with protocol version
3's reconciliation: the spec-writing session receives `founding_scope.csv` (capabilities verbatim,
the stated purpose, what the spec itself calls out of scope or later), the decision list with its
day-one tags and settled answers, and for arm D the design-detail list. It never sees the code, the
running application, the founding spec's text, or the acceptance scenarios.

**Public sources** (to be verified in [`../../literature/related_work.md`](../../literature/related_work.md)
before the paper cites them): Cockburn, *Writing Effective Use Cases* (goals, the short main course,
keeping the user interface out); ISO/IEC/IEEE 29148 (scope, verifiability); Wiegers and Beatty,
*Software Requirements* (data and business rules); Karpathy, "LLM Wiki" (2026, a gist) for the
linked form.

---

## 1. The layout

The same files, the same names and the same headings in every reference spec, C and D alike. A file
the application does not owe is **kept** with the single line `Not owed: <reason>`, so every wiki
has the same shape. The application's name, author and repository never appear.

```text
spec/
  INDEX.md                    read first: purpose in one line, every file with one line, how to use
  product.md                  1 Purpose and users; 2 Scope (In, Out, Later)
  capabilities/
    01_<slug>.md              3 one page per founding-scope capability, in the founding spec's order
    02_<slug>.md
  data.md                     4 Data
  rules.md                    5 Rules and edge cases
  access.md                   6 Security and privacy
  constraints.md              7 Constraints (the stack statement)
  left_to_builder.md          8 Left to the builder
  roadmap.md                  the order of work: one line per task, linking its task file
  tasks/
    01_<slug>.md              one task per capability, same numbering as capabilities/
    02_<slug>.md
  design/                     arm D only: 7a Design as built
    as_built.md               data model as built, screens and routes, libraries, structure
    built_decisions.md        every decision learnable only by building or using, tagged [built]
```

Section 9 of version 1 (acceptance) becomes one line in `INDEX.md`: acceptance scenarios exist, are
held by the evaluator, and are not part of the spec.

## 2. The pages

**`INDEX.md`**

```markdown
# <code>: <one-line purpose>

Start here. Each line below is one file; open a file when the task in hand needs it.

| File | What it holds |
|---|---|
| [product.md](product.md) | who uses the application and what is in, out and later |
| [roadmap.md](roadmap.md) | the order of work and a link to every task |
| [capabilities/01_<slug>.md](capabilities/01_<slug>.md) | <capability name> |
| ... | ... |
| [data.md](data.md) | what the application remembers |
| [rules.md](rules.md) | validation, limits, what the user sees when something is wrong |
| [access.md](access.md) | who may do what |
| [constraints.md](constraints.md) | the technology stack and outside services |
| [left_to_builder.md](left_to_builder.md) | decisions that are yours to make |

Acceptance scenarios exist for every capability; they are held by the evaluator and are not part of
this spec.
```

Arm D's index adds two rows, for `design/as_built.md` and `design/built_decisions.md`.

**`product.md`**: version 1's sections 1 and 2, unchanged in content (purpose and users; In, Out,
Later from `founding_scope.csv`).

**`capabilities/NN_<slug>.md`**: version 1's section 3.n for one capability: `Goal`, `Main course`,
`Rules`, `Done when`, and a `See also` line of links to the entries of `data.md`, `rules.md` and
`access.md` it depends on.

**`data.md`, `rules.md`, `access.md`, `constraints.md`, `left_to_builder.md`**: version 1's
sections 4 to 8, unchanged in content. Each entry has its own heading, so that it can be linked.

**`roadmap.md`**

```markdown
# Roadmap

Work through the tasks in this order. Each task links what it needs.

1. [<capability name>](tasks/01_<slug>.md)
2. ...
```

The order is the order in which the founding spec lists its capabilities. The roadmap sequences
nothing technical: which part to build first, in what layers, with what scaffolding, is left to the
builder.

**`tasks/NN_<slug>.md`**

```markdown
# Task NN: <capability name>

Goal: <the capability page's goal, restated>
Read: [the capability](../capabilities/NN_<slug>.md); <links to the data, rules and access entries it
needs>; for arm D, <links to the design pages it needs>
Done when: <the capability page's "Done when", restated>
```

A task adds no decision: every line is a link, the capability's name, or a restatement of a traced
sentence of its capability page.

**`design/as_built.md`, `design/built_decisions.md`** (arm D only): version 1's section 7a, split
in two, each entry under its own heading.

## 3. The writer's copy and the agent's copy

As in version 1: in the writer's copy every sentence of `capabilities/`, `data.md`, `rules.md`,
`access.md` and `design/built_decisions.md` ends with the identifier it traces to (`[d:<id>]` or
`[f:<passage>]`); a sentence with no trace is removed before the freeze. The agent's copy is the
writer's copy with every trace stripped by script; both are committed; the agent sees only its copy,
as the folder `spec/` in its empty starting repository.

## 4. Arms A and B

Unchanged in content. Arm A is one file, `spec/idea.md`, holding the one paragraph of version 1's
section 3. Arm B is the founding spec's documents as exported at T0, placed under `spec/` in their
own folders and names, the application's name replaced by its code, otherwise byte-identical; it
gets no index, because it is the founding author's own form.

## 5. What is recorded per spec

Version 1's list, plus: the number of files, the number of links, and that every link resolves and
every file is listed in `INDEX.md` (checked by script).

## Reading list

- [`level_of_detail_rule_v2.md`](level_of_detail_rule_v2.md): what each page may say.
- [`reference_spec_template.md`](../../../archive/docs/protocol/instruments/reference_spec_template.md): version 1, whose nine sections these
  pages carry.
- [`../protocol_v4.md`](../../../archive/docs/protocol/protocol_v4.md) sections 7 and 8: the arms, the harness and the roles.
