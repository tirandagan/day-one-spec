# Assessment A: design review of `README.md` (day-one-spec)

Target: `material/README.md`, the front page of the public GitHub repository for the `day-one-spec`
Claude Code skill. Surface: Markdown rendered by GitHub. Mode: Read, with a Persuade job in the
first screen (value in ten seconds, then what to type). Read alongside `material/SKILL.md` for what
the skill actually does. Scored against `material/critique-rubric.md`.

Run note: Assessment A only, from source. No browser render was made; GitHub rendering is judged
from how GitHub lays out this Markdown (headings, fenced blocks, code spans, no images). The
owner's rewrite brief (simple, value first, how it works, example prompts and replies, troubleshooting
and command lines moved to a linked file, hero and supporting graphics GitHub can render) is the
yardstick for the fixes.

---

## 1. Design-specificity verdict

**Specific in substance, generic-to-absent in form.** The words are clearly authored for this
product: the `spec/` tree, "the prompts never guess", "a question you have not answered is written
as an open point", the strip to `spec_for_agent/`. No other tool could reuse this text unchanged.
That is the README's real asset.

The composition is not authored at all. It is the default README skeleton (title, paragraph, code
block, Install, Use, What is in here, Where it comes from, Licence) with no hero, no image, no
example exchange, and no visual idea of the product. The one structural choice that is
product-specific, putting the 13-line `spec/` tree in the first screen, is the wrong one for a
Persuade surface: it shows the *output's file layout* before the visitor knows *why they would want
the output*. The page explains the artefact to someone who has already decided; it does not win the
visitor who has not.

Missed opportunities for product character: the "interview, then a checked spec, then a clean copy
for the agent" pipeline is inherently diagrammable and is the obvious hero; the traced-versus-stripped
sentence is a striking, unique proof point that is described in one abstract clause instead of shown;
the "What never happens here" list in `SKILL.md` (no code, no brand or price questions, nothing the
user did not say) is the sharpest differentiator the product has and the README omits it.

---

## 2. Heuristic scores (0 to 4)

All ten scored. A README is documentation, so H10 applies; H7 applies because the page offers
alternative paths (global or per-project install, resume, manual check).

| # | Heuristic | Score | Key issue | Next point |
|---|-----------|-------|-----------|------------|
| 1 | Visibility of system status | 2 | Says "eight prompts" and that progress lives in `notes.md`, but never names the stages, shows a step, or says how long a session runs. | F8, F18, F4 -> 3 |
| 2 | Match system / real world | 2 | First sentence is plain; then P1 to P12, K1 to K11, "turn", "traces", "question family", "main course", "strip", `--arm D` leak through unexplained. | F7, F6, F21, F10 -> 3 |
| 3 | User control and freedom | 2 | Resume via `notes.md` is good; nothing on stopping, redoing a stage, skipping the optional design stage, or removing the skill. | F17, F27 -> 3 |
| 4 | Consistency and standards | 2 | "Copy or link" over a `git clone`; "looks good / all set" here versus "all set / save it" in SKILL.md; "eight prompts" means stages, not things you type; file paths are code spans, not links; "Licence" heading, `LICENSE` file. | F11, F15, F10, F20, F25 -> 3 |
| 5 | Error prevention | 2 | Manual check command uses a relative script path that fails from the project folder; no prerequisites; no "start a new session" after install. | F5, F13, F14 -> 3 |
| 6 | Recognition rather than recall | 2 | No example of what to type or what comes back; the finished example spec is mentioned once, at the bottom, unlinked. | F4, F19, F16 -> 3 |
| 7 | Flexibility and efficiency | 2 | Two install scopes, but the per-project one has no command; natural-language triggers ("write a spec", describing an app) are hidden in SKILL.md. | F12, F16 -> 3 |
| 8 | Aesthetic and minimalist design | 2 | Short, but the first screen is a dense paragraph plus a 13-row tree; the checker's internals and a repo file map sit on the front page; no visual anchor at all. | F1, F2, F9, F7, F20 -> 3 |
| 9 | Error recovery | 1 | Nothing on what to do when the check reports findings, `python3` is missing, or the skill is not found. SKILL.md has the key rule (fix by re-running the owning stage, never hand-edit) and the README drops it. | F17, F14, F13 -> 2; F28 -> 3 |
| 10 | Help and documentation | 2 | No troubleshooting, no linked usage doc, no link to SKILL.md or the example; help is all inline and partial. | F17, F19, F20 -> 3 |
| **Total** | | **19/40** | **Poor (top of band, one point from Acceptable)** | |

Honest reading: the prose is careful and the product is coherent, so this is not a broken page; it
scores Poor because it fails its Persuade job, hides its proof, has one command that does not work
as written, and offers no recovery path.

---

## 3. Cognitive-load checklist

| Item | Result | Evidence |
|------|--------|----------|
| Single focus | **Fail** | First screen competes between a definition, a file tree, the P/K question numbering, and the checker's five checks. There is no single "do this" moment until line 36. |
| Chunking (≤4 per group) | **Fail** | `spec/` tree: 13 entries. Checker list in one sentence: 5 checks. "What is in here": 6 bullets. |
| Grouping | Pass | Sections are coherent; Install and Use are adjacent. |
| Visual hierarchy | **Fail** | The bold "before any code exists" is the only emphasis. Install sits at line 34, below the fold on a laptop and several screens down on a phone. Nothing tells the eye where to land. |
| One thing at a time | Pass | Install then Use is sequential. |
| Minimal choices (≤4) | Pass | Install offers two scopes; Use offers one command. |
| Working memory | **Fail** | "Eight prompts" are never named; P1 to P12 and K1 to K11 are introduced and never used again; "the check" is defined in paragraph 3 and invoked in Use 25 lines later; `--arm D` is never defined. |
| Progressive disclosure | **Fail** | Checker flags, the strip command, the repo file map and research provenance are all on the front page; there is no linked deeper doc. |

**5 failures: high cognitive load.** Decision points or information groups with more than 4 visible
items: the `spec/` tree (13), the "What is in here" map (6), the checker's checks (5).

---

## 4. Emotional journey

**First screen (curiosity, then fog).** "Writes the specification for a new web application before
any code exists" earns interest. Then the visitor hits a wall of filenames whose comments are
compressed to the point of telegraphese ("what is remembered, the terms, each record's life") and a
paragraph about question identifiers and traces. The emotional valley is right here, in the ten
seconds that matter. There is no image, no "here is what a conversation looks like", no promise
framed as the visitor's gain (an agent that builds the right thing, an agent that does not invent
your rules). The visitor who is not already sold scrolls away before reaching Install.

**Install (brief confidence, small doubt).** One `git clone` line is reassuring. Doubt creeps in at
"Copy or link this folder" (which folder?), the per-project option with no command, and silence on
whether Claude Code must be restarted or how to tell the install worked.

**First run (high stakes, no reassurance).** This is the high-commitment moment: an interview of
unknown length about an idea the user may only half have. The README gives no session length, no
names for the eight stages, no sample exchange, no statement that unanswered questions are fine
(that comfort exists in the paragraph above, but phrased as a rule about open points, not as
reassurance). The vocabulary "looks good" / "all set" is the one piece of real guidance and it
does not match SKILL.md's "save it". The **end** of the journey, handing `spec_for_agent/` to a
coding agent, is the product's peak, and the README gives it half a sentence with no instruction on
how to hand it over. The page itself ends on provenance and Licence, so the peak-end rule works
against it: the last thing read is bibliography.

---

## 5. Strengths

1. **The promise of honesty is specific and credible.** "The prompts never guess: a question you
   have not answered is written as an open point, and every sentence carries the turn of the
   conversation it came from." This is the most differentiating sentence on the page and it is
   concrete. It should be kept, simplified, and promoted.
2. **The install is one copy-pasteable line, and Use is one command.** `git clone ... ~/.claude/skills/day-one-spec`
   then `/day-one-spec` is the right weight. The rewrite should keep this exact minimalism, just
   higher on the page.
3. **The output is shown, not only described.** The `spec/` tree with one-line purposes tells a
   developer exactly what lands in their repo, and the existence of `examples/shelf/` (spec,
   transcript and check log) is real proof. Both are assets in the wrong place, not liabilities.

---

## 6. Findings

Severity: P0 blocking, P1 major, P2 minor, P3 polish. No P0: a visitor can install and run the skill.

### F1 · P1 · H8, H2 · Lines 1 to 7 (title and opening)

**What is wrong.** The page opens with a definition ("A Claude Code skill that writes...") rather than
a value proposition. It says what the tool *is*, not what the visitor *gets* or what problem it
removes. "Eight prompts, one question family at a time" is mechanism, not benefit.

**Fix.** Replace lines 3 to 7 with a one-line tagline and a two-sentence pitch:

```markdown
# Day-one spec

**Describe your app idea. Get the spec your coding agent needs, before any code exists.**

Day-one spec is a Claude Code skill that interviews you in eight short stages and writes a small,
linked set of Markdown pages: what the app does, what it remembers, its rules, and who may do what.
It writes only what you said. Anything you have not decided stays marked as an open question, so
your coding agent asks instead of guessing.
```

### F2 · P1 · H8 · Top of page (no hero graphic)

**What is wrong.** No image anywhere. The product is a pipeline (conversation, spec, check, clean
copy, agent) that a single diagram communicates faster than any paragraph.

**Fix.** Add `docs/images/hero.svg` (plus `hero-dark.svg`) directly under the tagline: a left-to-right
flow of five labelled boxes, "Your idea" -> "8 guided stages" -> "`spec/` (checked)" ->
"`spec_for_agent/`" -> "Your coding agent", with the stage names in small type under box 2. Keep the
SVG self-contained (no scripts, no external fonts; use a system font stack or convert text to
paths), set `viewBox` and `width="100%"`, and keep text ≥14px at 400px wide so it survives a phone.
Embed with light/dark variants GitHub honours:

```markdown
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/hero-dark.svg">
  <img src="docs/images/hero.svg" width="100%"
       alt="Your idea goes through eight guided stages, becomes a checked spec folder, then a clean copy your coding agent reads.">
</picture>
```

### F3 · P1 · H6, H8 · Lines 34 to 50 (Install and Use buried)

**What is wrong.** The two things a visitor must do sit below a 13-line tree and a dense paragraph:
line 34 on a laptop, several screens down on a phone. The Persuade job ("know what to type") fails.

**Fix.** Directly after the hero, add:

````markdown
## Quick start

1. Install it for every project:
   ```bash
   git clone https://github.com/tirandagan/day-one-spec.git ~/.claude/skills/day-one-spec
   ```
2. Open an empty project folder and start a new Claude Code session there.
3. Type `/day-one-spec`, or just say *"I want to build an app where..."*.

Answer the questions. When the last stage is done you get `spec/` and a clean copy,
`spec_for_agent/`, to hand to your coding agent.
````

Delete the old Install and Use sections once their remaining content is moved (see F5, F12, F17).

### F4 · P1 · H6, H1 · Missing section (no example of what you type and what comes back)

**What is wrong.** The owner's brief asks for example prompts and replies; the README has none. A
first-time visitor cannot picture the interview, which is the whole experience.

**Fix.** Add `## What a session looks like` after Quick start with a short verbatim excerpt from
`examples/shelf/`'s transcript (do not write a new one; copy 6 to 10 real lines): the user's opening
idea, Claude's first question, the user's answer, Claude's draft, the user saying "looks good", then
"all set" and the save line. Follow it with a 5 to 8 line excerpt of one real page from
`examples/shelf/` (a capability page shows the format best) and a link:
`[Read the full example spec and transcript](examples/shelf/)`. Wrap the transcript in a
`<details><summary>Show the conversation</summary>` block if it exceeds ~12 lines.

### F5 · P1 · H5 · Lines 57 to 62 (manual check command)

**What is wrong.** `python3 -I scripts/check_spec.py ...` is a path relative to the skill folder, but
Use tells the reader to work "inside the project folder". Run from there, as written, it fails with
"No such file or directory". `SKILL.md` itself uses `<this skill's folder>/scripts/check_spec.py`.

**Fix.** Move both commands to `docs/USAGE.md` (see F17) and write them with the installed path:

```bash
python3 -I ~/.claude/skills/day-one-spec/scripts/check_spec.py check spec --arm D
python3 -I ~/.claude/skills/day-one-spec/scripts/check_spec.py strip spec spec_for_agent
```

Add one line: "For a per-project install, use `.claude/skills/day-one-spec/scripts/check_spec.py`."
In the README keep only: "The skill runs the check for you. To run it by hand, see
[Usage](docs/USAGE.md#check-a-spec-by-hand)."

### F6 · P2 · H2 · Line 60 (`--arm D`)

**What is wrong.** "arm D" is research-study vocabulary (a study arm) with no meaning to a user. It
reads like a magic constant.

**Fix.** In `docs/USAGE.md`, add one clause stating what `--arm D` selects and that users should
always pass it as shown. Better: make `D` the script's default so the user command is
`check_spec.py check spec`, and mention `--arm` only in the research background.

### F7 · P2 · H2, H8 · Lines 27 to 32 (internals paragraph)

**What is wrong.** "P1 to P12 are always asked, K1 to K11 only when the idea calls for them", "the
turn of the conversation", "every sentence traced, nothing restated, no implementation names",
"with the traces removed": accurate, but it is the checker's spec, not the visitor's benefit. Six
unexplained terms in one paragraph.

**Fix.** Replace the paragraph with three plain promises:

```markdown
- **It never guesses.** A question you skip is written down as an open question, not filled in.
- **Every line is traceable.** Each sentence records which part of the conversation it came from.
- **It checks itself.** A script confirms every page is indexed and every link works, then makes a
  clean copy for your agent with the trace marks removed.
```

Move the P/K numbering and the full list of checks to `docs/HOW-IT-WORKS.md`.

### F8 · P2 · H1, H6 · Missing section (how it works; the eight stages are never named)

**What is wrong.** "Eight prompts" is a count with no contents. The user cannot see the road ahead,
and stage 07 being optional (SKILL.md) is not mentioned.

**Fix.** Add `## How it works` after the session example, chunked into three groups so no group
exceeds four items:

```markdown
## How it works

Eight short stages, in order. Your progress is saved after each one, so you can stop and continue
in a later session.

**What the app is**
1. Product: purpose, users, what is in and out
2. Capabilities: one page per thing a user can do

**How it behaves**
3. Data and rules
4. Access: who may do what, and personal data
5. Qualities and outside services

**How it gets built**
6. Roadmap and one task per capability
7. Design pages (optional; skip if you have no view)
8. Index and check, then the clean copy for your agent
```

### F9 · P2 · H8 · Lines 9 to 25 (`spec/` tree in the first screen)

**What is wrong.** 13 entries in the first screen, before the value is established. Rows run to ~88
characters (`capabilities/NN.md    one page per thing a user can do: goal, main course, rules,`),
so on a phone the block scrolls sideways and the comments are cut off.

**Fix.** Move the tree under a new `## What you get` section after How it works. Shorten every
comment to ≤36 characters so rows fit ~60 columns (for example `capabilities/NN.md  one page per user action`,
`left_to_builder.md  choices left to the builder`), drop the wrapped continuation line, and put the
long descriptions in `docs/HOW-IT-WORKS.md`. Optionally render it as a supporting SVG
(`docs/images/spec-tree.svg`) grouping the files into "What", "Rules", "Build plan".

### F10 · P2 · H2, H4 · Line 6 ("eight prompts")

**What is wrong.** On a Claude Code page, "prompt" means something the user types. "It talks you
through eight prompts" reads as "you will write eight prompts". The skill means eight stages, each
driven by a prompt file.

**Fix.** Use "eight short stages" (or "eight guided conversations") everywhere on the README. Keep
"prompt" for the prompt files in `docs/HOW-IT-WORKS.md`.

### F11 · P2 · H4 · Line 36 ("Copy or link this folder")

**What is wrong.** The instruction says copy or link; the command clones. "This folder" has no
referent on a GitHub page.

**Fix.** "Clone it into your Claude Code skills folder:".

### F12 · P2 · H7, H5 · Line 42 (per-project install)

**What is wrong.** The per-project option is a bare path with no command.

**Fix.** In `docs/USAGE.md` (linked from Quick start as "Install for one project only"):

```bash
# from your project's root folder
git clone https://github.com/tirandagan/day-one-spec.git .claude/skills/day-one-spec
```

### F13 · P2 · H5, H9 · Missing (prerequisites)

**What is wrong.** No mention that it needs Claude Code and git, or that the final check needs
`python3` (SKILL.md runs the check only "if `python3` is available", so without it the user silently
gets no check and no `spec_for_agent/`).

**Fix.** One line under Quick start: "**Needs:** Claude Code and git. Python 3 is optional but
needed for the final check and the clean agent copy (standard library only, nothing to install)."

### F14 · P2 · H5, H9 · After Install (no confirmation the install worked)

**What is wrong.** Nothing tells the user to open a new session, or what to do if `/day-one-spec`
is not recognised.

**Fix.** In Quick start step 2, "start a new Claude Code session" (already in F3). In
`docs/TROUBLESHOOTING.md`: "**`/day-one-spec` is not recognised.** Check the folder is at
`~/.claude/skills/day-one-spec/` and contains `SKILL.md` directly (not a nested
`day-one-spec/day-one-spec/`), then start a new Claude Code session."

### F15 · P2 · H4 · Line 52 (approval words)

**What is wrong.** README: "looks good" accepts a draft, "all set" saves. SKILL.md: a page is never
saved until the user says "all set" **or "save it"**. Users who say "save it" will think they have
gone off-script.

**Fix.** "Say **looks good** to accept a draft, and **all set** (or **save it**) to save the page.
Nothing is saved until you say so."

### F16 · P2 · H7, H6 · Line 49 (only the slash command shown)

**What is wrong.** SKILL.md triggers on "write a spec", "start a spec", "spec this idea", or simply
describing a new app. The README shows only `/day-one-spec`, so the most natural entry is invisible.

**Fix.** In Quick start step 3: "Type `/day-one-spec`, or just say *"I want to build an app where..."*
or *"spec this idea"*."

### F17 · P2 · H9, H10, H3 · Missing (troubleshooting and a linked usage doc)

**What is wrong.** No recovery help at all, and the owner wants detailed command lines out of the
README.

**Fix.** Create `docs/USAGE.md` (install for one project, run the check and strip by hand, resume,
what each output folder is for) and `docs/TROUBLESHOOTING.md` with at least:

- *`/day-one-spec` is not recognised* (F14 text).
- *No check ran and there is no `spec_for_agent/`*: "Python 3 was not found. Install it, then ask
  Claude to run the check, or run it by hand (see Usage)."
- *The check reports findings*: "Ask Claude to re-run the stage that owns that page. Do not edit
  pages by hand; the trace marks would no longer match." (rule from SKILL.md)
- *I stopped half-way*: "Start Claude Code in the same folder and run `/day-one-spec` again; it
  reads `notes.md` and continues from the next stage."
- *I want to redo a stage*: document the supported way (the owner must state it; SKILL.md only
  defines resuming).

Link both from the README in a short section near the end:

```markdown
## Help

- [Usage and command lines](docs/USAGE.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [How it works, in detail](docs/HOW-IT-WORKS.md)
```

### F18 · P2 · H1 · Missing (how long a session takes)

**What is wrong.** The first run is a commitment of unknown size. Uncertainty about length is the
main reason a visitor will postpone trying it.

**Fix.** Measure the `examples/shelf/` transcript and state it in How it works: "The example spec
took about N questions over roughly M minutes; you can stop after any stage." Use the real figures;
do not estimate.

### F19 · P2 · H6, H10 · Line 72 (example spec buried and unlinked)

**What is wrong.** `examples/shelf/`, the strongest proof on the page, appears once in the second to
last section as a code span, not a link.

**Fix.** Link it in the first screen, right under the pitch:
"See a finished example: [a reading-group app's spec and the conversation that wrote it](examples/shelf/)."
Link it again from What a session looks like (F4).

### F20 · P3 · H4, H8 · Lines 64 to 73 ("What is in here")

**What is wrong.** A contributor-facing repo map on the user-facing front page; every path is a code
span, so nothing is clickable.

**Fix.** Move the section to `docs/HOW-IT-WORKS.md` under "Repository layout", converting each path to
a link (`[SKILL.md](../SKILL.md)`, `[the eight prompts](../kit/instruments/spec_kit_v1/prompts/interactive/)`).

### F21 · P2 · H2 · Line 14 ("main course")

**What is wrong.** "Main course" is Cockburn's use-case term; to most readers it is a meal.

**Fix.** In the README tree use "main steps". In `docs/HOW-IT-WORKS.md`, keep the term with a gloss:
"main course (the normal sequence of steps, in use-case terms)".

### F22 · P2 · H2, H8 · Missing (what it will not do, and when not to use it)

**What is wrong.** SKILL.md's "What never happens here" is the clearest differentiator and the best
trust signal, and the README omits it. Scope is also unstated: it is for a *new web application*,
not an existing codebase.

**Fix.** Add after How it works:

```markdown
## What it won't do

- Write code.
- Ask for a name, brand, colour, logo, price or business model.
- Put framework, library or screen names in the spec (except the constraints and optional design pages).
- Write anything you did not say.

It is made for a **new web application** with no code yet. It is not for documenting an existing codebase.
```

### F23 · P2 · H10 · Lines 75 to 81 ("Where it comes from")

**What is wrong.** For a reader judging rigour, provenance is asserted but not checkable: the study
is unnamed and unlinked, the sources are not linked, and nothing says whether the kit has been
evaluated or what the checker does and does not guarantee.

**Fix.** Rename to `## Background`, move it below Help, and give it: a link or citation for the
study (or "paper in preparation" with a date); links for ISO/IEC/IEEE 29148 and the two books; one
sentence on what the checker verifies mechanically (indexing, links, traces, restatement,
implementation names) versus what it cannot (whether the answers are good requirements). Add a
`CITATION.cff` if the study is to be cited.

### F24 · P2 · H1, H10 · Line 54 (the handover, the journey's peak, is half a sentence)

**What is wrong.** "makes `spec_for_agent/`, the folder to hand to your coding agent" does not say
how. SKILL.md has the real instruction: give the agent that folder and the one standing instruction
in its `left_to_builder.md`.

**Fix.** Add a final step to Quick start or a short `## Hand it to your agent` section:
"Give your coding agent the `spec_for_agent/` folder and the standing instruction at the top of
`spec_for_agent/left_to_builder.md`. The agent starts at `INDEX.md` and opens pages as each task
needs them."

### F25 · P3 · H4 · Line 83 ("Licence")

**What is wrong.** Heading "Licence" (British), file `LICENSE`, and GitHub's own UI says "License".
Minor, but it is the last word on the page.

**Fix.** `## License` with "MIT. See [LICENSE](LICENSE)." (linked).

### F26 · P3 · H8, H6 · Missing supporting graphic (traced versus stripped)

**What is wrong.** "Every sentence carries the turn it came from ... with the traces removed" is the
product's most original idea and is invisible. Readers have to imagine what a trace looks like.

**Fix.** Add `docs/images/trace-and-strip.svg` (with a dark variant, as in F2) beside the "Every line
is traceable" promise: two stacked panels, the same sentence from a real `examples/shelf/` page as it
appears in `spec/` (with its trace mark) and in `spec_for_agent/` (without). Alt text: "The same
sentence in spec/, with a mark showing which turn of the conversation it came from, and in
spec_for_agent/, with the mark removed."

### F27 · P3 · H3 · Missing (removal)

**What is wrong.** No way out is described: how to uninstall, and what is safe to delete in a project
(`notes.md`, `spec/`).

**Fix.** One line in `docs/USAGE.md`: "To uninstall, delete `~/.claude/skills/day-one-spec`. In a
project, `notes.md` only tracks progress; delete it once the spec is finished, or to start over."
(Owner to confirm that deleting `notes.md` restarts from stage 1, which follows from SKILL.md step 1.)

### F28 · P3 · H9 · Missing (what check output looks like)

**What is wrong.** The user is told a check runs, but not what a pass or a finding looks like, so
they cannot tell success from failure at the end of a long session.

**Fix.** In `docs/USAGE.md`, paste the real check log from `examples/shelf/` (it ships one) under
"What the check prints", with one annotated finding and the line "a clean run ends with ..." using
the script's actual final line.

**Findings total: 28** (P0: 0 · P1: 5 · P2: 18 · P3: 5).

---

## 7. Persona red flags

**First-time Claude Code user ("Jordan").** Reads "eight prompts" and assumes they must write eight
prompts (F10). Meets "P1 to P12", "K1 to K11", "turn", "traces" before learning how to install (F7).
Install says "copy or link this folder" with no folder in sight (F11). Is never told to start a new
session, so `/day-one-spec` may appear not to exist, and there is no troubleshooting to turn to
(F14, F17). Does not know whether "save it" works (F15). Reaches the end with `spec_for_agent/` and
no idea what to do with it (F24). Likely abandons at the install step or after the first stage when
the session length becomes apparent (F18).

**Developer skimming on a phone ("Casey").** First screen on a phone is the title, one paragraph and
the top of a code block that scrolls sideways because rows run to ~88 characters (F9). No image to
grasp the idea at a glance (F2). The one command worth remembering is three to four screens down
(F3). Nothing is linked, so they cannot tap through to the example to judge the output later (F19,
F20). They leave without a star or a bookmark-worthy takeaway; the tagline in F1 is what they needed.

**Researcher judging rigour.** Sees a claim of research grounding with no study name, link or
citation (F23). `--arm D` hints at an experimental design that is never explained (F6). Sources are
named but not linked or cited by edition. The traceability claim, the strongest methodological
idea, is never demonstrated (F26), and there is no statement of what the checker guarantees or what
evaluation exists (F23). They would want the check log (F28) and the transcript (F4) on the surface,
not inferred from a file list.

---

## 8. Provocative questions

1. If the honesty guarantee ("it never guesses; every line says where it came from") is what makes
   this different from asking an LLM to "write me a PRD", why is it in paragraph three instead of
   being the headline?
2. What if the README *were* the first two minutes of a session: the visitor's idea, the first
   question, the first drafted page, and nothing else above the Install line?
3. Is the `spec/` tree something a visitor needs before trying it, or something they will discover
   in thirty seconds after they do? If the latter, what earns that first screen instead?

DONE w15-critique-readme 28
