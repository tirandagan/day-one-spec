<img src="assets/hero.webp" width="100%" alt="Day-one spec: write the spec you could have written on day one, as a small linked wiki a coding agent reads on demand, built from your answers only. The command is /day-one-spec." />

# Day-one spec

**Describe your app idea. Get the spec your coding agent needs, before any code exists.**

Day-one spec is a [Claude Code](https://claude.com/claude-code) skill that interviews you in eight
short stages and writes a small, linked set of Markdown pages: what the app does, what it
remembers, its rules, and who may do what. It writes only what you said. Anything you have not
decided stays marked as an open question, so your coding agent asks instead of guessing.

See a finished example: [a reading-group app's spec, and the conversation that wrote it](examples/shelf/).

<table><tr>
<td width="180" valign="middle"><a href="https://www.stevens.edu/"><img src="assets/stevens-logo.png" width="160" alt="Stevens Institute of Technology" /></a></td>
<td valign="middle">Developed by Tiran Dagan at <a href="https://www.stevens.edu/">Stevens Institute of Technology</a>, with guidance from advisor William Eiers, from a study of specification-driven development. The same pages are also written in reverse, from a finished application's records, so that an agent can rebuild it; that half is not in this repository.</td>
</tr></table>

## Quick start

1. Install it once, for every project. In any Claude Code session, type:
   ```text
   /plugin marketplace add tirandagan/day-one-spec
   /plugin install day-one-spec@day-one-spec
   ```
   (No Claude Code plugins? Clone it instead:
   `git clone https://github.com/tirandagan/day-one-spec.git ~/.claude/skills/day-one-spec`)
2. Open an empty project folder and start a new Claude Code session there.
3. Type `/day-one-spec`, or just say *"I want to build an app where..."* or *"spec this idea"*.

Answer the questions. Say **looks good** to accept a draft and **all set** (or **save it**) to
save a page; nothing is saved until you say so. When the last stage is done you have `spec/` and a
clean copy, `spec_for_agent/`.

**Needs:** Claude Code and git. Python 3 is optional, but the final check and the clean copy need
it (standard library only, nothing to install).

## What a session looks like

The first exchange of the example, word for word ([the whole transcript](examples/shelf/transcript.md)):

> **Session:** Who is it for? (who = ______) What outcome do they want? (outcome = ______)
> What does the application let them do? (does = ______)
>
> **Designer:** who = a small reading group: its members, and the facilitator who runs the
> meetings. outcome = one shared list of the books they have suggested and read, and everyone
> knowing which book the next meeting is about. does = a member adds a book and says who
> suggested it, and marks a book read with a one-line note; the facilitator sets the next
> meeting's book and can remove a book; anyone with the link can see the list; only members and
> the facilitator can change it.
>
> **Session:** *Step 2, Purpose (P1).* One sentence of purpose anchors every later decision. An
> outcome you can observe is what tells the builder when the work is done. *Draft:* Helps a small
> reading group keep one shared list of the books it has suggested and read, and know the next
> meeting's book, by letting members add books and mark them read and letting the facilitator set
> the next meeting's book. [...]

Every question carries its number from a fixed list, and every sentence on a page carries the turn
of the conversation it came from:

<img src="assets/rhythm.svg" width="100%" alt="One step: the session asks P6, what happens when something goes wrong in Add a book; you answer; the page says: when a save is refused, the form stays filled in and the field at fault is named, tagged with the turn it came from." />

And this is what one page of the result looks like, from the example's
[`capabilities/02_add_a_book.md`](examples/shelf/spec/capabilities/02_add_a_book.md):

```markdown
# Add a book

## Goal
A member adds a book to the list and says who suggested it. [t:01-1]

## Main course
1. A member gives the book's title, its author and who suggested it. [t:02-8]
2. The member sees the book on the list straight away, at the top of the books not yet read. [t:02-8]

## Rules
- Title: required, up to 200 characters. [t:02-9]
- Author: optional, since some books are anthologies; up to 100 characters. [t:02-9]
- The same title and author cannot be on the list twice; capital letters do not make a book different. [t:02-12]
- See [A field that is missing or too long](../rules.md#a-field-that-is-missing-or-too-long). [t:03-4]
```

("Main course" is the use-case term for the normal sequence of steps.) The example took 68
answers from the designer over the eight stages, in one sitting; you can stop after any stage and
continue later.

## How it works

Eight short stages, in order. Your progress is saved after each one.

<img src="assets/flow.svg" width="100%" alt="Eight prompts run in order, each writing its pages: product; capabilities; data and rules; access; qualities and services; roadmap and tasks; design, optional; index and check. Then the check script and the strip that makes the agent's copy." />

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

Three promises hold throughout:

- **It never guesses.** A question you skip is written down as an open question, not filled in.
- **Every line is traceable.** Each sentence records which turn of the conversation it came from.
- **It checks itself.** A script confirms every page is indexed, every link works and nothing is
  restated, then makes a clean copy for your agent with the trace marks removed.

## What you get

```text
spec/
  INDEX.md            start with the roadmap; every file in one line
  product.md          purpose, users; in, out and later
  capabilities/NN.md  one page per user action
  data.md             what is remembered
  rules.md            rules shared by several actions
  access.md           who may do what; personal data
  qualities.md        targets, devices, languages
  constraints.md      the stack and outside services
  left_to_builder.md  choices left to the builder
  roadmap.md, tasks/  the order of work, one task each
  decisions_log.md    what the build decided
  design/             the builder's pages, optional
```

## Hand it to your agent

Give your coding agent the `spec_for_agent/` folder and the standing instruction at the top of its
`left_to_builder.md`: where the spec is silent, decide, write the decision in `decisions_log.md`,
and continue. The agent starts at `INDEX.md` and opens a page when a task needs it.

## What it won't do

- Write code.
- Ask for a name, brand, colour, logo, price or business model.
- Put framework, library or screen names in the spec (except in the constraints page and the
  optional design pages).
- Write anything you did not say.

It is made for a **new web application** with no code yet, not for documenting an existing
codebase.

## Help

- [Reference: command lines, the pages, the questions, troubleshooting](docs/reference.md)
- [How the skill runs the stages](SKILL.md)
- [The layout and the rules every sentence follows](kit/instruments/spec_kit_v1/layout.md)
- [Where it comes from: the study, ShipKit, the sources, the credits](docs/provenance.md)

## Questions or feedback

Open an [issue](https://github.com/tirandagan/day-one-spec/issues), or write to Tiran Dagan at
[tiran@tirandagan.com](mailto:tiran@tirandagan.com).

## Background

Developed by Tiran Dagan at [Stevens Institute of Technology](https://www.stevens.edu/), with
guidance from advisor William Eiers, in a study of how much has to be specified before building a
web application starts (paper in preparation, December 2026). The rules draw on Alistair
Cockburn's *Writing Effective Use Cases* (2001), the requirements standard
[ISO/IEC/IEEE 29148](https://www.iso.org/standard/72089.html), Karl Wiegers and Joy Beatty's
*Software Requirements* (3rd edition, 2013), and the practice of keeping an agent's knowledge as a
linked wiki of small pages read on demand. The checker verifies structure (indexing, links,
traces, restatement, implementation names); it cannot judge whether an answer is a good requirement.
The full provenance, with credits, is in [docs/provenance.md](docs/provenance.md).

## License

MIT. See [LICENSE](LICENSE).
