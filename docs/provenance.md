# Where day-one spec comes from

The front page says what the skill does. This page says where its ideas came from, who did the
work, and what it owes to others.

## The study behind it

Day-one spec was built in December 2026 inside a research study at
[Stevens Institute of Technology](https://www.stevens.edu/) by Tiran Dagan and William Eiers. The
study asks a plain question: **how much has to be specified before building a web application
starts?** It mines [SpecMine](https://doi.org/10.5281/zenodo.22102779), a public corpus of the
specification files that AI coding tools leave in GitHub repositories (Agarwal, Singhal, Breaux and
Vasilescu, Carnegie Mellon University, 2026), selects web applications that were founded with a
spec and then grew through real use, grades each founding spec decision by decision against the
application as it stabilised, and has one fixed coding agent rebuild a few of them from specs of
increasing detail.

The rebuild needs a spec of a fixed shape, written the same way every time. That shape is the
layout in this repository. In the study it is written **in reverse**, from a finished
application's records and never from its code, so that a day-one version can be told apart from
hindsight. This skill is the same layout written **forwards**, from a designer's answers. The
reverse half, the grading and the study's own records are not in this repository; a paper is in
preparation.

## The Baseline Spec Project: ShipKit

The rhythm of the interview comes from [ShipKit](https://shipkit.ai/), the template set by the
ShipKit team that Tiran used for his own projects before this study: a planning chain of nine
numbered prompts, each one talking a designer through a step as *explain, draft, your turn,
reflect*, with a cap on follow-up questions, a confirmation phrase before anything is saved, and
one fixed outline assembled at the end; then a task template for the build. The study's records
refer to it as the Baseline Spec Project.

What day-one spec keeps from it: the step rhythm; draft first and let the designer edit; the
three-blank kickoff (who, what outcome, what the application does); one sentence of purpose in a
fixed shape, with a good and a vague example side by side; asking for missing kinds of user by
name; capabilities per role; "now" and "later" split out loud; a one-line recap before moving on;
at most two follow-ups per step; one outline at the end.

What it leaves out, and why: naming, colours, logos, pricing and business models (branding, not
behaviour); page inventories, routes, wireframes, table design and architecture diagrams (the
builder's decisions, which a founding spec should leave open). A read of ShipKit's nine planning
prompts found 74 questions to the designer, of which 21 are on the question list below and 44 are
the builder's; day-one spec asks the full list instead.

## The question list and the rules

Every question the prompts ask is one of 23 families, fixed before the study read any code: 12
asked of every web application and 11 asked when the idea calls for them. The families were
distilled from three sources:

- **Twenty years of running large programs.** Tiran Dagan's requirements and design work across
  multiple companies and consultancies, from 2004 on: the how-to documents and templates those
  programs used, and the real specifications they produced. Those files are private and name
  former clients, so none is reproduced here; what they contributed is the list of things a spec
  owes before building starts, and the observation, checked on the archive of a later program,
  that about two thirds of the decisions that changed late could have been asked on day one.
- **Public standards and books.** Alistair Cockburn, *Writing Effective Use Cases*
  (Addison-Wesley, 2001): goals, the main course, keeping the user interface out of the
  requirement. ISO/IEC/IEEE 29148, the requirements engineering standard: scope and
  verifiability. Karl Wiegers and Joy Beatty, *Software Requirements*, 3rd edition (Microsoft
  Press, 2013): data and business rules. Didar Zowghi and Vincenzo Gervasi, "On the interplay
  between consistency, completeness, and correctness in requirements evolution" (2003): sufficient,
  not absolute, completeness. Barry Boehm and Richard Turner, *Balancing Agility and Discipline*
  (2004): do not specify what is riskier to specify than to leave open. Leonard Binamungu, Suzanne
  Embury and Nikolaos Konstantinou, on eliminating technical vocabulary from behaviour
  specifications (2020), and the Cucumber project's "Writing better Gherkin" guidance: the test
  behind the level-of-detail rule, *would this wording have to change if the application were built
  differently but behaved the same?*
- **The corpus itself.** What the founding specs in SpecMine actually say, and what their
  applications later settled, shaped which questions earn a place on the list.

The **day-one test**, which tags every decision by *who decides it* (the person with the need, or
the builder) and *when it could be known* (before any code, or only by building and using), is the
study's own instrument. It is what keeps the builder's choices out of the spec.

## The linked-wiki form

A spec as an index and small pages that an agent opens on demand follows Andrej Karpathy's
"LLM Wiki" note (April 2026): an agent compiles knowledge into a persistent, interlinked set of
Markdown pages rather than re-reading raw documents. Thorsten Ball's note on context handoff
("Handoff (No More Compaction)", Amp) supplied the reason to prefer it: a long single document
loses detail when an agent's context is compressed. ShipKit's planning folder, an index with
numbered prompts, pages and task files, is the practitioner shape the layout was modelled on.

## The panel

The layout and the prompts were reviewed twice against the public work of seven practitioners,
through a panel method in which each view is a paraphrase of that person's published writing,
never a quote: Andrej Karpathy (the wiki form, and the risk of curating a day-one spec by what
turned out to matter), John Ousterhout (deep modules: a capability page as an interface that hides
how), Kent Beck (executable examples; test first, one failing test at a time), Amanda Askell
(prompts read by a literal new colleague; never force a bluff; one standing instruction), Dex
Horthy (context kept small; a plan before code), Shreya Shankar (criteria drift; measure the judge)
and François Chollet (contamination from memorised repositories). Their changes are in the layout's
rules 8 to 14. None of them was consulted in person, and none endorses this work.

## Credits

- **Research and design:** Tiran Dagan and William Eiers, Stevens Institute of Technology.
- **The interview rhythm:** the ShipKit team, [shipkit.ai](https://shipkit.ai/).
- **The corpus:** Shyam Agarwal, Ashish Singhal, Travis Breaux and Bogdan Vasilescu, SpecMine
  (Carnegie Mellon University), released for the MSR 2027 Mining Challenge.
- **The sources named above**, whose rules the question list and the level-of-detail rule restate
  in plain words.
- **The prompts, the examples and this page** were drafted with Claude (Anthropic) under the
  authors' direction and review.

Mistakes in how any source is read are the authors' own.
