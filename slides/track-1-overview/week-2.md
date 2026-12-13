---
theme: default
title: Week 2 – Proof Point – Agentic Software Delivery
info: |
  Cyprus AI Upskilling Program – Agentic Software Delivery.
  Week 2 session, Monday 14 December: spec-driven development, writing your own spec, and the evidence contract. One hour.
author: Calum Tomeny
class: cover
colorSchema: light
transition: slide-left
mdc: true
selectable: true
---

<div class="eyebrow">Cyprus AI Upskilling Program</div>

# Agentic Software Delivery

## Week 2: Proof Point

<div class="byline">Calum Tomeny · Monday 14 December</div>

<SeaScene class="sea-band" />

<!--
~0:30. Welcome to week 2. One idea for the whole week: say exactly what done means, then prove you got there. Last week your pack learned to ask and to plan. This week it learns to leave proof that someone else can check.
-->

---

# Today

<div class="agenda">

<div v-click><span class="t">8 min</span><div><strong>Looking back</strong> What week 1 taught you, and why it matters</div></div>

<div v-click><span class="t">9 min</span><div><strong>Spec-driven development</strong> What it is, why it matters with agents, and where Spec Kit fits</div></div>

<div v-click><span class="t">7 min</span><div><strong>Your spec</strong> Write the issue your pack delivers this week, and that someone else gets next week</div></div>

<div v-click><span class="t">15 min</span><div><strong>Proving it</strong> Claims and evidence, videos a person can follow, a Reflection at the end of each run, and how you're graded</div></div>

<div v-click><span class="t">5 min</span><div><strong>The week ahead</strong> What you push, and Friday's checkpoint</div></div>

<div v-click><span class="t">16 min</span><div><strong>Start, and questions</strong> Begin block A: your spec</div></div>

</div>

<div class="note" v-click>Spec first, then proof: the criteria you write are what the evidence has to prove.</div>

<!--
~0:30. Six parts. The first half is about specs, the second about proof. They're one story: a criterion nobody can prove is a criterion nobody can check.
-->

---
clicks: 2
---

# Four weeks, one voyage

<VoyageMap :step="$clicks" />

<!--
~2:00. Click twice: First Landing, then on to Proof Point. Week 1 got everyone ashore: your own pack asks, plans and delivers.
What Friday's check found most often, without names: not everyone has pushed a NOTES.md yet, so push yours to your pack's folder on main if you haven't. And the numbers were missing or in different units: tokens, time and times you stepped in belong in every section that asks, because block E's runs are the baseline for week 3. The next slide asks what each block taught you; the one after says what the notes found.
-->

---

# What week 1 taught you

<div class="lookback">

<div><span class="lb-head">Block</span><span class="lb-head">What you saw</span><span class="lb-head">Ask yourself</span></div>

<div v-click><span class="lb-block">A. Observe</span><span><strong>The agent decided things nobody asked for.</strong></span><span class="lb-next">Who should have decided them, and when?</span></div>

<div v-click><span class="lb-block">B. Audit</span><span><strong>A green <code>Met</code> was a claim.</strong></span><span class="lb-next">What would have convinced you it was true?</span></div>

<div v-click><span class="lb-block">C. Control run</span><span><strong>The pack cost more than a plain prompt.</strong></span><span class="lb-next">What did you get for it?</span></div>

<div v-click><span class="lb-block">D. Make it yours</span><span><strong>Some changes worked. Some didn't.</strong></span><span class="lb-next">How do you know which?</span></div>

<div v-click><span class="lb-block">E. Run it twice</span><span><strong>Same pack, same issue, different plans.</strong></span><span class="lb-next">How much of what you saw was luck?</span></div>

</div>

<div class="note" v-click>In week 1 the agent wrote the code, the tests and the report, then marked its own work <code>Met</code>. This week, you write what done means, and every <code>Met</code> points to evidence someone else can check.</div>

<!--
~3:00. One click per block. Read the left line, then ask the question and let it hang for a few seconds before you move on. Don't answer them all: take one or two answers from the room.
On the closing line: week 1 had both halves, but weak. The criteria were written for you, and the agent wrote the code, the tests and the report, then marked its own work. Block B checked only two claims, after the run. This week you write the criteria, and every Met points to evidence a reader can open: a test, a log line, a video they can follow.
Where each answer goes this week, if anyone asks:
A: the decisions get written down first, in a spec. That's block A.
B: every Met points to evidence anyone can check: a test, a log line, a video. Blocks B and C.
C: proof costs tokens and time too, so block E measures it against own-pack-run-1.
D: the same change loop, one change per run, grouping only changes that each leave their own trace. Block B.
E: block E runs the spec twice before anyone trusts the numbers.
On A, make it concrete. Everyone asked their run "List every decision you made that the issue didn't specify." The answers fall into three kinds: where it goes (where the button sits, whether the postcard opens in the panel or over the page), what it says (the status text when copying works or fails, what a screen reader hears for the emoji line), and what it tests (which criteria got a test, which only a screenshot, which neither). Swap in real answers from people's NOTES.md section A, without names, if you can.
-->

---

# What your notes found

<div class="lookback">

<div><span class="lb-head">Finding</span><span class="lb-head">What you saw</span><span class="lb-head">This week</span></div>

<div v-click><span class="lb-block">Unasked</span><span><strong>Runs settled what the issue left open,</strong> like how the postcard closes, and two runs of one pack could settle it differently.</span><span class="lb-next">Your spec answers it before the run.</span></div>

<div v-click><span class="lb-block">Weak <code>Met</code></span><span><strong>Tests passed with the behaviour broken.</strong> Blocking Tab, or changing the error text, failed no test.</span><span class="lb-next">Every <code>Met</code> points to evidence that checks it.</span></div>

<div v-click><span class="lb-block">Unseen</span><span><strong>"Restate the goal" often left nothing you could see.</strong> It showed once the rule said: ask, then end the turn.</span><span class="lb-next">Say where each result goes: a file, or the end of the turn.</span></div>

<div v-click><span class="lb-block">Words</span><span><strong>Rewording a rule didn't always change what the agent did.</strong> Tasks still got ticked in batches.</span><span class="lb-next">Week 3: hooks check what words can't.</span></div>

<div v-click><span class="lb-block">Noise</span><span><strong>The same pack on the same issue used up to 40% more tokens</strong> from one run to the next.</span><span class="lb-next">Record every run the same way: tokens, time, times you stepped in.</span></div>

</div>

<!--
~2:00. Patterns from the NOTES.md files pushed by Friday, not anyone's run in particular. Say them without names, and don't quote anyone's numbers. One click per row.
Unasked: runs chose where the postcard goes, how it looks, whether screen readers hear the emoji line, and how it closes: no way to close it, a Close button, or the button as a toggle. A good rule from the notes: a behaviour the issue says nothing about is a missing decision. For each new piece of UI, ask how it opens, how it closes, what pressing its button again does, and what survives a reload.
Weak Met: a keyboard test can move focus with .focus() and never press Tab. A "reload" test can re-render the app in jsdom and never reload a page. The obvious breaks got caught; breaking one part of a criterion often didn't.
Unseen: the agent did the restatement in its thinking, which you can't see, and carried on. It writes visible text when it ends its turn. Block D's "waiting" in the ledger is the same idea.
Words: some changes only work as a check the agent can't skip. That's week 3.
Noise: nothing changed between those runs. The pack also cost noticeably more than a plain prompt in week 1, so a small difference between two versions may be chance.
On the last row: tokens were counted in different ways, as dollars, totals or output only, so they can't be compared. Block E's two runs are your baseline for week 3, so record them the same way every time.
-->

---

# Spec-driven development

<div class="loop">

<div class="loop-step" v-click><span class="where-n">1</span><div><strong>Spec</strong><br/><span>what to build, and why</span></div></div>

<div class="loop-step" v-click><span class="where-n">2</span><div><strong>Plan</strong><br/><span>how each requirement is met</span></div></div>

<div class="loop-step" v-click><span class="where-n">3</span><div><strong>Tasks</strong><br/><span>a short, ordered checklist</span></div></div>

<div class="loop-step" v-click><span class="where-n">4</span><div><strong>Code</strong><br/><span>tests first, then the change</span></div></div>

<div class="loop-step" v-click><span class="where-n">5</span><div><strong>Check</strong><br/><span>against the spec, with proof</span></div></div>

</div>

<div class="big-line mt-8" v-click>The spec is the source of truth, not the chat.</div>

<div class="note" v-click>You've done steps 2 and 3 already: they're the <code>plan.md</code> and <code>tasks.md</code> your pack writes.</div>

<!--
~2:30. You write down what to build and why before anyone writes code. The plan, the tasks and the tests all come from the spec, and the result is checked against it. When the spec changes, everything after it changes too.
None of this is new: requirements before design is decades old. What's new is who reads the spec. An agent will build exactly what it thinks the spec says, very fast.
-->

---

# A short history of specs

<svg class="spec-map" viewBox="0 0 900 362" role="img" aria-label="Six ideas from 1970 to 2025, each pointing to the part of starter issue 1 it shaped">
<defs><marker id="spec-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" class="arrow-head" /></marker></defs>
<rect class="card" x="504" y="1" width="394" height="358" rx="10" />
<rect v-click="1" class="hl-card" x="504" y="1" width="394" height="358" rx="10" />
<rect v-click="2" class="hl" x="510" y="182" width="384" height="30" rx="5" />
<rect v-click="3" class="hl" x="510" y="88" width="384" height="30" rx="5" />
<rect v-click="4" class="hl" x="510" y="228" width="384" height="16" rx="5" />
<rect v-click="5" class="hl" x="510" y="246" width="384" height="30" rx="5" />
<rect v-click="6" class="hl" x="510" y="295" width="384" height="30" rx="5" />
<path class="card-head" d="M 504 11 a 10 10 0 0 1 10 -10 h 374 a 10 10 0 0 1 10 10 v 24 h -394 z" />
<rect class="open" x="514" y="9" width="46" height="18" rx="9" /><text class="open-t" x="537" y="22">Open</text>
<text class="it" x="568" y="23">Spec: Trip postcard <tspan class="num">#1</tspan></text>
<text class="lbl" x="516" y="52">WHY</text>
<text class="tx" x="516" y="66">Planning is more fun when you can share it…</text>
<text class="lbl" x="516" y="86">USER STORY</text>
<text class="tx" x="516" y="100"><tspan class="b">P1:</tspan> As an explorer, I want to turn my trip into a</text>
<text class="tx" x="516" y="113">cheerful postcard, so that I can show my friends…</text>
<text class="lbl" x="516" y="133">EXAMPLE</text>
<text class="mono" x="516" y="147">Greetings from Cyprus!</text>
<text class="mono" x="516" y="160">Nicosia → Troodos → Paphos  …</text>
<text class="lbl" x="516" y="180">FUNCTIONAL REQUIREMENTS</text>
<text class="tx" x="516" y="194"><tspan class="b">FR-1</tspan> The My Trip panel offers a Write my postcard</text>
<text class="tx" x="516" y="207">action whenever the trip has a stop. <tspan class="b">FR-2</tspan> … <tspan class="b">FR-5</tspan></text>
<text class="lbl" x="516" y="224">ACCEPTANCE CRITERIA</text>
<text class="tx" x="516" y="240">Each criterion is a scenario that can be tested.</text>
<text class="tx" x="516" y="258">1. <tspan class="b">Given</tspan> an empty trip, <tspan class="b">then</tspan> there is no Write my</text>
<text class="tx" x="516" y="271">postcard button. … 2 to 7, each <tspan class="b">Given / When / Then</tspan></text>
<text class="lbl" x="516" y="292">NEEDS CLARIFICATION</text>
<text class="tx" x="516" y="306"><tspan class="b nc">[NEEDS CLARIFICATION]</tspan> Should screen readers read</text>
<text class="tx" x="516" y="319">out the emoji line, or skip it as decoration?</text>
<text class="lbl" x="516" y="345">EDGE CASES · OUT OF SCOPE</text>
<g v-click="1">
<rect class="pill " x="0" y="4" width="46" height="20" rx="10" /><text class="yr" x="23" y="18">1970</text>
<text class="t" x="56" y="19">Write it down first</text>
<text class="d" x="56" y="35">Royce: requirements, then design, code, test.</text>
<text class="d" x="56" y="49">He warned that one pass invites failure.</text>
<a href="https://web.archive.org/web/20161207193351/http://www-scf.usc.edu/~csci201/lectures/Lecture11/royce1970.pdf" target="_blank"><text class="src" x="56" y="62">Royce, WESCON 1970 ↗</text></a>
<path class="arrow" d="M 345 14 C 425 14, 430 17, 500 17" marker-end="url(#spec-arrow)" />
</g>
<g v-click="2">
<rect class="pill " x="0" y="62" width="46" height="20" rx="10" /><text class="yr" x="23" y="76">1998</text>
<text class="t" x="56" y="77">Numbered and verifiable</text>
<text class="d" x="56" y="93">IEEE 830: every requirement unambiguous,</text>
<text class="d" x="56" y="107">verifiable and traceable.</text>
<a href="https://standards.ieee.org/ieee/830/1222/" target="_blank"><text class="src" x="56" y="120">IEEE Std 830-1998 ↗</text></a>
<path class="arrow" d="M 345 72 C 425 72, 430 196, 500 196" marker-end="url(#spec-arrow)" />
</g>
<g v-click="3">
<rect class="pill " x="0" y="120" width="46" height="20" rx="10" /><text class="yr" x="23" y="134">2001</text>
<text class="t" x="56" y="135">Who, what and why</text>
<text class="d" x="56" y="151">Connextra’s “As a…, I want…, so that…”:</text>
<text class="d" x="56" y="165">a card, then a conversation.</text>
<a href="https://agilealliance.org/glossary/user-story-template/" target="_blank"><text class="src" x="56" y="178">Agile Alliance: the Connextra template ↗</text></a>
<path class="arrow" d="M 345 130 C 425 130, 430 102, 500 102" marker-end="url(#spec-arrow)" />
</g>
<g v-click="4">
<rect class="pill " x="0" y="178" width="46" height="20" rx="10" /><text class="yr" x="23" y="192">2002</text>
<text class="t" x="56" y="193">The test is the spec</text>
<text class="d" x="56" y="209">Beck’s TDD: write the test first, watch it</text>
<text class="d" x="56" y="223">fail, then make it pass.</text>
<a href="https://www.oreilly.com/library/view/test-driven-development/0321146530/" target="_blank"><text class="src" x="56" y="236">Beck, TDD: By Example ↗</text></a>
<path class="arrow" d="M 345 188 C 425 188, 430 236, 500 236" marker-end="url(#spec-arrow)" />
</g>
<g v-click="5">
<rect class="pill " x="0" y="236" width="46" height="20" rx="10" /><text class="yr" x="23" y="250">2006</text>
<text class="t" x="56" y="251">Given / When / Then</text>
<text class="d" x="56" y="267">North’s BDD: examples that a person and a</text>
<text class="d" x="56" y="281">tool can both read.</text>
<a href="https://dannorth.net/introducing-bdd/" target="_blank"><text class="src" x="56" y="294">North, “Introducing BDD” ↗</text></a>
<path class="arrow" d="M 345 246 C 425 246, 430 262, 500 262" marker-end="url(#spec-arrow)" />
</g>
<g v-click="6">
<rect class="pill now" x="0" y="294" width="46" height="20" rx="10" /><text class="yr" x="23" y="308">2025</text>
<text class="t" x="56" y="309">Specs for agents</text>
<text class="d" x="56" y="325">Spec Kit: an agent plans and codes from the</text>
<text class="d" x="56" y="339">spec, and asks before it guesses.</text>
<a href="https://github.blog/ai-and-ml/generative-ai/spec-driven-development-with-ai-get-started-with-a-new-open-source-toolkit/" target="_blank"><text class="src" x="56" y="352">GitHub blog: Spec Kit ↗</text></a>
<path class="arrow" d="M 345 304 C 425 304, 430 310, 500 310" marker-end="url(#spec-arrow)" />
</g>
</svg>

<div class="note" v-click="7">Fifty-five years of ideas, in one issue. What's new is the reader: an agent acts on every word, at once.</div>

<!--
~2:30. Not a history lesson, and don't read the columns out: the detail is there for anyone reading the deck later. The right-hand side is starter issue #1, cut down. Each click adds an idea on the left, with an arrow to the part of the issue it shaped, and lights that part up. Pick one or two stories to tell:
1970: Royce's paper is remembered as "waterfall", but he warned against exactly that: one pass, with testing at the end, finds the problems when they're most expensive. His fix was feedback loops and a prototype first. What lasted is writing the requirements down before building.
1998: IEEE 830's list of what a good requirement is. Verifiable is the one this course cares about.
2001: the card, conversation, confirmation idea is Ron Jeffries'. The story is a reminder to talk, not the whole spec: that's why the starter issue has requirements and criteria as well.
2002 and 2006: TDD, then behaviour-driven development, which grew out of teaching TDD. Given / When / Then made the test readable by the person who asked for the feature.
2025: a team would argue about a vague spec in a meeting. An agent builds it, fast, the way it guessed. Copilot Workspace (April 2024) wrote a spec from an issue before it planned and coded; GitHub closed it in 2025, and Spec Kit came later that year.
Sources, one per column, linked on the slide:
1970: Winston W. Royce, "Managing the Development of Large Software Systems", Proceedings of IEEE WESCON, August 1970.
1998: IEEE Std 830-1998, Recommended Practice for Software Requirements Specifications (since superseded by ISO/IEC/IEEE 29148).
2001: the role, feature and reason template, from Rachel Davies and her team at Connextra; Agile Alliance's glossary calls it the Connextra format.
2002: Kent Beck, Test-Driven Development: By Example, Addison-Wesley, November 2002.
2006: Dan North, "Introducing BDD", first published in Better Software magazine, March 2006.
2025: GitHub blog, "Spec-driven development with AI: Get started with a new open source toolkit", September 2025.
-->

---

# Why it matters more with agents

<div class="toolbox">

<div class="tool-card" v-click><div class="tool-ic">🤷</div><strong>An agent doesn't ask</strong><span>A colleague asks when something's unclear. An agent fills the gap with a confident guess, and carries on.</span></div>

<div class="tool-card" v-click><div class="tool-ic">💬</div><strong>A chat disappears</strong><span>What you told it last session is gone. A spec stays, and someone else can review it.</span></div>

<div class="tool-card" v-click><div class="tool-ic">🎯</div><strong>A spec is what you prove</strong><span>Each acceptance criterion is a claim the delivery has to back up with evidence.</span></div>

</div>

<div class="note" v-click>A vague criterion can't be proven, however good your pack is. Writing provable criteria is half of this week.</div>

<!--
~2:00. The third card is where the next few slides lead: a criterion is something you'll have to prove. Ask: how would you prove "the postcard looks good"? You can't. How would you prove "at 320 px wide, the Copy postcard button is visible without scrolling sideways"? You can see the test.
-->

---

# Spec Kit

<div class="sk-intro">GitHub's open-source toolkit for spec-driven development: spec templates, plus a command for each step from idea to code. <strong>Your pack already has most of it.</strong></div>

<div class="sk-map">
<div class="sk-head"><span>Spec Kit step</span><span>What it writes</span><span>Yours</span></div>
<div v-click><span class="sk-step">constitution</span><span>The project's standing rules</span><span>island-hopper's <code>AGENTS.md</code></span></div>
<div v-click><span class="sk-step">specify</span><span>What and why, never how: <code>spec.md</code></span><span>The starter issue, then your spec</span></div>
<div v-click><span class="sk-step">clarify</span><span>Questions about the spec</span><span><code>/grill-spec</code>, this week</span></div>
<div v-click><span class="sk-step">plan</span><span>How: <code>plan.md</code></span><span><code>plan.md</code>, since week 1</span></div>
<div v-click><span class="sk-step">tasks</span><span>A checklist: <code>tasks.md</code></span><span><code>tasks.md</code>, since week 1</span></div>
<div v-click><span class="sk-step">implement</span><span>The code</span><span><code>/deliver-item</code></span></div>
</div>

<div class="note" v-click>One team's delivery pack, not the standard. Learn its shape; don't install it, or it competes with yours.</div>

<!--
~2:00. Click through the rows; each one is a "you already have this" moment. The point isn't Spec Kit itself: it's that the shape of your pack is the shape the industry is converging on.
Spec Kit installs a CLI called specify, and its commands into your agent, one per step (currently /speckit.constitution, /speckit.specify and so on). Each feature gets its own folder with spec.md, plan.md and tasks.md. The constitution's default principles include test-first.
What it doesn't have is a step for proof. Spec Kit asks for testable criteria, and its implement step runs the tests, but it doesn't leave evidence anyone else can check. That's what this week adds, after the spec.
Clarify: Spec Kit's version asks up to five questions about the spec alone. Your /grill-spec reads the code too, so it finds the gaps between what the spec says and what's already there.
Why not install it: its commands take an issue to working code. That's a delivery pack, and building your own is the course. Installed together, you'd no longer know whose workflow was running.
Check the current command names against github.com/github/spec-kit before presenting: they change often.
-->

---

# A criterion someone else can prove

<div class="grid grid-cols-2 gap-8">
<div class="mcp-col later">

### Hard to prove

<div class="prompt-link">The postcard works on small screens.</div>

<div class="compare">
<div v-click>Which screens? How small?</div>
<div v-click>"Works" meaning what: it fits, it can be used, it can be read?</div>
<div v-click>What would a test even check?</div>
</div>

</div>
<div class="mcp-col">

### Provable

<div class="prompt-link"><strong>Given</strong> a 320 px wide screen, <strong>when</strong> I open the postcard, <strong>then</strong> I can read it and press Copy postcard without scrolling sideways.</div>

<div class="compare">
<div v-click><strong>test</strong> A browser test at 320 px checks the page doesn't scroll sideways</div>
<div v-click><strong>runtime</strong> A screenshot and video at 320 px</div>
</div>

</div>
</div>

<div class="note" v-click>Spec Kit asks for testable criteria. We go one step further: if you can't say what would prove a criterion, it isn't finished. Your pack picks the evidence type by a default rule. You add a <strong>proof note</strong> only where a check could pass while the feature is broken.</div>

<!--
~1:30. This is the bridge between the two halves of the session. A criterion is a claim waiting for proof. The evidence types come from AGENTS.md: test, runtime and static.
The spec doesn't name the type: the type follows from the criterion, so a rule decides it, written once in Improving your pack. Behaviour needs a test; anything a person can see needs a test and runtime evidence; static is enough only for the code itself. The pack applies the rule in plan.md, before any code, and you approve the plan.
What the rule can't know is this feature's shortcut: the cheap check that passes while the feature is broken. That's what a proof note is for. For example: "Proof must show the reload itself, in a real browser: a test of the save function alone can pass while the page never reads the trip back." Most criteria need none.
If asked: this is borrowed from systems engineering, where each requirement gets a verification method (inspection, analysis, demonstration or test), as in NASA's practice and ISO/IEC/IEEE 29148. Roughly: test is test, runtime is demonstration, static is inspection or analysis. A person sets the standard, because the agent writes both the code and the evidence; but a person sets it once, as a rule, not on every criterion.
-->

---

# Your spec: this week and next

<div class="stages">

<div class="stage now" v-click><span class="sn">A</span><div><strong>Write it</strong> An island-hopper feature, in the starter issue's shape, with one <code>[NEEDS CLARIFICATION]</code> and a proof note wherever a check could pass while it's broken. Post it as an issue in your own fork, then grill it with your own <code>/grill-spec</code> skill, which updates the issue.</div></div>

<div class="stage now" v-click><span class="sn">B–E</span><div><strong>Your pack delivers it, all week</strong> Every run this week is on your spec, not the postcard: the first issue your pack hasn't been tuned on.</div></div>

<div class="stage now" v-click><span class="sn">F</span><div><strong>Fix it</strong> What did your pack ask, guess or get wrong because your spec was unclear? Fix the spec, not just the pack.</div></div>

<div class="stage later" v-click><span class="sn">3</span><div><strong>Next week: message in a bottle</strong> Specs are swapped by a draw. You deliver someone else's, answer their pack's question about yours, and audit what it delivered.</div></div>

</div>

<div class="note" v-click>Write it for someone else on the course. Next week, another participant's pack builds from it, and they can only ask you on the issue. You check their proof against your criteria.</div>

<!--
~2:30. Your spec says what and why, never how: no file names, no components, no "use a modal". Same parts as the starter issue: copying its text into a new issue and editing it is fine. Open the starter issue next to this slide if you can.
This week you're the author and the deliverer, so you'll see your own spec's gaps from both sides: your pack's questions show you where it's unclear. Fix those by Friday.
Next week's swap is a chain, not pairs: nobody delivers the spec of the person delivering theirs.
-->

---

# What specs usually leave out

<div class="label">1 · Pick a feature</div>

A filter for destinations by type. A confirmation before **Reset trip**. Anything that doesn't need the postcard: it isn't on anyone's `main`.

<div class="checklist mt-4">

<div v-click>
<div class="label">2 · Before you post it, does your spec say…</div>
<div class="item"><strong>What happens at the edges?</strong> An empty trip, one stop, all six, just after <strong>Reset trip</strong>.</div>
</div>
<div class="item" v-click><strong>What happens after a reload?</strong> Is it still there, or gone?</div>
<div class="item" v-click><strong>Does the text around it still fit?</strong> A label or hint that no longer matches what the feature does.</div>
<div class="item" v-click><strong>What does the person see when it fails?</strong> Copying is blocked, or nothing matches the filter.</div>
<div class="item" v-click><strong>How would someone prove each criterion?</strong> If you can't picture the test, rewrite it.</div>

</div>

<div class="note" v-click><strong>3 · Post it, then grill it.</strong> Write it straight into a new issue in your fork: <code>gh issue create --title "Spec: &lt;feature&gt;" --web</code>. Then <code>/grill-spec</code> asks you these, and more: next slide.</div>

<!--
~1:00. These come from real misses in real delivery work: each one is something a spec left out, and an agent then guessed. The starter issue answers each one for the postcard: criteria 1 and 2 cover the edges (an empty trip, one stop), criterion 5 the reload, criterion 4 what you see when copying fails. Ask the room which one their idea would miss.
Once it's posted, the issue is the spec: the grill's changes and block F's fixes are all edits to the issue.
Write it in GitHub's New issue form (--web opens it), not in a file: an untracked file in the island-hopper folder would stop the pack's clean-tree check.
-->

---

# <code>/grill-spec</code>: a skill that questions you

<div class="grid grid-cols-[1fr_1.15fr] gap-8">
<div>

<div class="label">What it does</div>

Reads the issue, `AGENTS.md` and the code it touches. Asks about gaps, proof and mismatches: **one question at a time**.

<div class="prompt-link">/grill-spec &lt;s&gt;</div>

<div class="small">Add it to your pack as <code>.apm/skills/grill-spec/SKILL.md</code>, list it under <code>includes:</code> in <code>apm.yml</code>, then reinstall and start a new session.</div>

<div v-click="5" class="mt-6">

<div class="label">You answer, it updates the issue</div>

Your answers only, on your yes. Then it labels it <code>grilled</code> and comments what changed.

<div class="grill-rules"><span><strong>Sure of it?</strong> Into the spec.</span><span><strong>Can't answer yet?</strong> Your <code>[NEEDS CLARIFICATION]</code>, left open.</span><span><strong>Not wanted?</strong> Out of scope.</span></div>

</div>

</div>
<div class="chat">

<div class="q" v-click="1"><span class="who">grill-spec · for example</span>The spec says <strong>Clear filters</strong>. There's no control by that name on the page. Is it new, or do you mean <strong>Reset trip</strong>?</div>
<div class="a" v-click="2"><span class="who">you</span>New. It only clears the filter.</div>
<div class="q" v-click="3"><span class="who">grill-spec</span>Criterion 3: a test of the filter function could pass while the page never updates. Add a proof note: the test must check the list on screen?</div>
<div class="q" v-click="4"><span class="who">grill-spec</span>What does the person see when no destination matches the filter? The spec doesn't say.</div>

</div>
</div>

<div class="note" v-click="6">Spec Kit has a similar step, <em>clarify</em>, but it reads only the spec. Checking it against the code is what your skill adds.</div>

<!--
~2:00. It's a second skill in the same pack, because it's a different job for a different person: the author, before anyone builds anything.
The three rules decide where each answer goes. The skill writes it into the issue, but only what you said: if it adds its own ideas, next week's participant is building from the skill's spec, not yours. So read the updated spec before you say yes, and fix the skill if it put words in your mouth.
Then it marks the issue for Friday's review: the grilled label, and a comment saying what it updated from the original spec, each change with the question that led to it. GitHub keeps the original in the issue's edit history, so a reviewer can check the comment against it.
It leaves the one [NEEDS CLARIFICATION] open on purpose: that's the question your pack stops at in block D, and the one next week's participant asks you on the issue. If the grill answers it, there's nothing left to ask.
The likeliest snag: "unknown command". The pack has to be installed again after you add the skill.
The example questions are made up, but they're the kind it should ask: a name that doesn't match the code, a criterion a check could pass while it's broken, a state the spec forgot.
It never plans the build: if it starts suggesting how to build the feature, it's doing the pack's job. Fix the skill.
-->

---

# The evidence your pack leaves

<div class="pf">
<div class="pf-steps">

<div class="label">Every pack, on any project</div>
<div class="pf-step"><span class="pf-n">✅</span><div><strong><code>verify.log</code></strong> The full output of the last <code>verify</code> run, pass or fail</div><span class="pf-when">basic pack</span></div>
<div class="pf-step"><span class="pf-n">📄</span><div><strong><code>report.md</code></strong> A row per criterion: result, type, evidence. <em>Week 2 adds</em> run details: issue, commit, pack, model, date, toolchain</div><span class="pf-when">basic pack</span><span class="pf-when new">+ week 2</span></div>
<div class="pf-step"><span class="pf-n">📐</span><div><strong><code>plan.md</code>, <code>tasks.md</code></strong> Before any code: how each criterion is met and the test that proves it, then a checklist</div><span class="pf-when wk1">you, week 1</span></div>
<div class="pf-step"><span class="pf-n">🎬</span><div><strong>Meaningful runtime evidence</strong> A screenshot per visible criterion and a video, desktop and 320 px, paced, with captions you can read. A voiceover for extra points</div><span class="pf-when new">week 2</span></div>
<div class="pf-step"><span class="pf-n">🕒</span><div><strong><code>ledger.md</code></strong> A row as each step ends: time, step, action, result. The pack's memory between sessions</div><span class="pf-when new">week 2</span></div>
<div class="small">Not the session itself. Your fork is public, and a transcript holds every command's output.</div>

</div>
<div class="pf-side">

<div class="pf-card">
<div class="pf-title">How island-hopper's <code>AGENTS.md</code> says to make each kind</div>
<div class="pf-row"><strong>test</strong> Vitest and Playwright tests in <code>tests/unit</code>, <code>component</code> and <code>e2e</code>, cited by the report</div>
<div class="pf-row"><strong>runtime</strong> Screenshots and a video, desktop and 320 px, from <code>npm run evidence</code></div>
<div class="pf-row"><strong>static</strong> Lint and type checks, in <code>verify.log</code></div>
</div>

<div class="pf-card out">
<div class="pf-title">All of it, in git</div>
<div class="pf-row"><span class="pf-when new">week 2</span> <strong>Code, then evidence</strong> The code, tests and walkthrough first. After that commit's SHA, only <code>.verification/</code> may change</div>
<div class="pf-row"><strong>Checked in git</strong> The pack checks what <code>git ls-tree</code> lists, not what's on disk</div>
</div>

</div>
</div>

<!--
~3:00. Two layers. The left is the contract: what every pack leaves on any project, the curriculum's list for this week. The right is island-hopper's AGENTS.md: how to make each kind of evidence in this repository. On another project, the left stays the same and the right changes.
The tags say where each item came from. The basic pack already left verify.log and report.md, with an evidence type on every row; this week the report gets run details at the top. Plan and tasks are what you added to your own pack in week 1's block D. Runtime evidence and the ledger are this week's: some week 1 runs left screenshots, a video or a ledger, because AGENTS.md asks for runtime evidence or the agent chose to, but no pack was told to, and nothing checked them. Improving your pack's Required section has everything but plan and tasks: they come from the course, not the project, and earn the 📐 Spec Driven badge.
Week 1's screenshots and videos are already there, made by npm run evidence the way AGENTS.md says. The problem is the videos: they run as fast as the browser goes, so captions vanish within a few frames and nobody can follow them. This week they become evidence someone can use: block C paces the recorder on your fork's main ("Videos a person can follow", two slides on), and a voiceover that walks through the criteria earns 🎙️ Narrated.
The tests are evidence too, the strongest kind, because a good test fails when the behaviour breaks. They live in the code, not in .verification/: the report points at them. tests/evidence/ holds walkthroughs, which AGENTS.md says aren't tests.
The walkthrough (tests/evidence/issue-<s>.spec.ts) goes in the implementation commit. island-hopper's AGENTS.md says to commit it "with the evidence", but only .verification/ may change after the implementation commit, so the course's rule wins: put it in your pack.
A video doesn't replace a test. It shows one run, one path. It can't show what you can't see: "Postcard copied." on screen doesn't prove what's on the clipboard. A row with only a video says why no test can do the job.
No transcript: the session holds every command's output, which can include tokens and private paths, and forks are public. The ledger says what the pack did, and the Reflection says how many times you stepped in.
The ledger is also the pack's memory. Next week another spec's author may answer a day later, when the session is long gone: a new session reads the ledger and carries on from the last finished step. Block D teaches the pack to write "waiting" and stop. Never delete a row: a run that didn't count stays, marked with why.
Code, then evidence: a file can't contain the SHA of the commit it's in, so the report names the implementation commit, and the evidence is committed after it. After the implementation commit, only evidence may change, and the grader checks with git diff --stat <sha>..HEAD. git ls-tree lists everything committed in the folder, not just what the last commit changed, so it catches a missing file and a .gitignore rule silently dropping one.
-->

---

# A claim isn't proof

<div class="sk-intro">In week 2, every <code>Met</code> points to evidence someone else can check. A pack delivered starter issue #1, which has seven criteria. <strong>Five things here wouldn't pass Friday's check. Find them.</strong></div>

<div class="grid grid-cols-[1.5fr_1fr] gap-6">
<div>

<div class="label"><code>report.md</code> · criteria table</div>

| # | Result | Type | Evidence |
| --- | --- | --- | --- |
| 1 | Met | test | `Postcard.test.tsx` › "shows the button" |
| 2 | Met | test | `screenshots/example-postcard.png` |
| 3 | Met | test | `Postcard.test.tsx` › "updates when a stop moves up", passing in `verify.log`, video at 0:24 |
| 4 | Met | runtime | Copy works |
| 6 | Not&nbsp;verified | | |

<div class="label">The branch · the report names <code>a1b2</code> as the implementation commit</div>

<div class="prompt-link text-xs">git log --oneline<br/>c3d4 Deliver #1: report and evidence<br/>b2c3 Fix the 320 px layout<br/>a1b2 Deliver #1: postcard and tests</div>

</div>
<div>

<div class="compare">
<div class="label">The faults</div>
<div v-click>Row 2: a screenshot is <strong>runtime</strong>, not test</div>
<div v-click>Row 4: "Copy works" is the agent's word, not evidence</div>
<div v-click>Row 6: no reason given for <code>Not verified</code></div>
<div v-click>Criteria 5 and 7 have no row at all</div>
<div v-click><code>b2c3</code> changes the app <strong>after</strong> the implementation commit</div>
<div v-click>✅ Row 3 is the goal: open the test, see it pass in the log, watch it in the video. Nobody has to take the agent's word for it</div>
</div>

</div>
</div>

<!--
~3:00. This follows the list of evidence: here's what it looks like in a report, and what goes wrong. The table is the same as week 1's. What changes is that Friday checks it: every criterion has a row, every Met points to evidence on the branch, and each type meets the default rule. The report also gets run details at the top: issue, branch, implementation commit, pack, model, date and toolchain. All facts the pack can look up; tokens and times you stepped in go in NOTES.md and the Reflection.
Someone else means the grader, a reviewer, your spec's author on Friday, or you in a month. They can only use what's committed on the branch.
Give the room a minute to call out faults before clicking. There are five; reveal them one at a time, then row 3 as the example to copy.
Row 4 is the claim: to check "Copy works" you'd have to read the code and decide for yourself.
The last fault is the commit order: the report names a1b2 as the implementation commit, but b2c3 changes the app after it, so the evidence no longer describes the code that's on the branch.
-->

---
class: demo
---

# Videos a person can follow

<div class="grid grid-cols-[1.2fr_1fr] gap-8">
<div>

<div class="prompt-box">
<div class="prompt-title">tests/evidence/issue-1.spec.ts</div>
<code>await caption('Criterion 3: reordering updates the postcard');</code><br/>
<code>await page.getByRole('button', { name: 'Move Paphos up' }).click();</code><br/>
<code>await highlight(postcard);</code><br/>
<code>await shot('4-postcard-follows-reorder');</code>
</div>

<div class="small">Then <code>npm run evidence -- tests/evidence/issue-1.spec.ts</code>: screenshots and a video, at desktop size and 320 px wide.</div>

</div>
<div class="compare">

<div v-click>⏩ Play a week 1 video. Did you read the caption? <strong>It's there for a few frames.</strong></div>
<div v-click>⏱️ Block C's first job: <strong>fix the recorder once, on <code>main</code></strong>. Paced clicks, captions held long enough to read, each proven moment held on screen</div>
<div v-click>👀 Then <strong>watch your own video.</strong> A caption is a claim. The frame under it is the evidence</div>
<div v-click>🎙️ Extra points: <strong>a voiceover</strong> that says what the video shows, never more. It earns 🎙️ Narrated</div>

</div>
</div>

<!--
~3:00. Play the unpaced issue-1 video first: about three seconds, captions flash past. Ask whether anyone read one. The screenshots have the captions; the video doesn't, because nothing holds them.
Don't show the fix. Say what good looks like: every click visible, every caption readable, each proven moment held. It goes in island-hopper's evidence config and fixtures, so it's committed to each fork's main and every walkthrough gets it. Tests stay fast.
If time allows, play a paced video for comparison (keep one ready on a spare branch), but don't open its diff.
The walkthrough is part of the change, so it goes in the implementation commit; the recordings are evidence and go in the evidence commit.
The voiceover is optional. The recorder makes silent videos, so the pack adds the sound: a text-to-speech tool reads each caption, and ffmpeg puts the audio on the video. Recording your own voice counts too. A voiceover is another claim: if it says "the postcard updates" over a frame where it hasn't yet, that's a false Met in audio form.
-->

---

# Reflection: the run suggests a better pack

<div class="reflect grid grid-cols-2 gap-10">
<div>

<div class="label">Your pack, this week</div>

At the end of a run, your pack suggests how **the pack itself** could be better, from what happened in this run: where it guessed, where you stepped in, what failed or took too long, and one or two changes to make. With the run's facts: criteria results and the time.

The issue it raises:

<div class="prompt-link">gh issue create --repo calum-tomeny-epam/apm-marketplace --title "Reflection: &lt;pack&gt; v&lt;version&gt; on &lt;you&gt;/island-hopper#&lt;s&gt;" --body "…"</div>

</div>
<div>

<div class="label">This week: from the run's files, no hooks</div>

<div class="stages">
<div class="stage now" v-click><span class="sn">1</span><div><strong>The ledger records facts</strong> as each stage ends: the time, the step, the result</div></div>
<div class="stage now" v-click><span class="sn">2</span><div><strong>The pack drafts from files,</strong> not memory: <code>ledger.md</code>, <code>report.md</code>, <code>verify.log</code></div></div>
<div class="stage now" v-click><span class="sn">3</span><div><strong>You add what it can't see:</strong> tokens from <code>/usage</code>, and how often you stepped in</div></div>
<div class="stage now" v-click><span class="sn">4</span><div><strong>It shows you the text,</strong> and raises the issue only when you say yes</div></div>
<div class="stage later" v-click><span class="sn">⏳</span><div><strong>Week 3: hooks</strong> record the facts for it, so the agent can't skip or tidy them</div></div>
</div>

</div>
</div>

<div class="note" v-click>The agent's closing summary is a claim. Build the Reflection from what the run left on the branch.</div>

<!--
~2:00. The left is what the Reflection says and where it goes: block B's second run teaches the pack to draft it, and block F checks it's raised on the issue-<s> run. The pack drafts, you approve, it posts. Say no on practice runs.
The right is how to do it this week, with no hooks: the facts come from the files the run already leaves. The live ledger from block B is the key one: rows written as each stage ends, so the Reflection reads what happened, not what the agent remembers or would like to say. Tokens and interventions come from you, because the agent can't see /usage or count its own interruptions reliably.
Don't explain hooks now. If anyone asks: they're commands Claude Code runs at fixed moments, like after every tool call, and week 3 starts with them. Then the facts get recorded without relying on the agent to write them, which is the same lesson as the task ticking in your notes: some rules only hold as a check the agent can't skip.
Ask: why not let the agent just write the reflection from memory? Because its closing summary is a claim, and you've spent two weeks learning not to trust those.
-->

---

# How you're graded

<div class="grid grid-cols-[1fr_1fr] gap-10">
<div>

<div class="label">One delivery, one grade</div>

<div class="stages">
<div class="stage now" v-click><span class="sn">1</span><div><strong>Push</strong> your <code>issue-&lt;s&gt;</code> branch, raise your Reflection and open your pack's pull request</div></div>
<div class="stage now" v-click><span class="sn">2</span><div><strong>Ask a maintainer</strong> with your pack's name and version, the pull request and the branch link</div></div>
<div class="stage now" v-click><span class="sn">3</span><div><strong><code>/grade-pack</code></strong> clones that branch, re-runs <code>verify</code> and re-reads every <code>Met</code></div></div>
</div>

</div>
<div v-click>

<div class="label">Out of 100</div>

| Section | Points |
| --- | --- |
| Required evidence | 50 |
| Reflection issue | 10 |
| Pack quality | 20 |
| Stretch badges | 20 |

<div class="small">👑 Admiral 90+ · 🏝️ Island Hopper 75+ · ⛵ Skipper 60+ · 🧭 Navigator 40+ · ⚓ Deckhand below 40</div>

</div>
</div>

<div class="note" v-click>This week's grade is a baseline: expect a modest score, because the badges come later. Each new version can be graded again.</div>

<!--
~1:00. The grader looks at one branch: the delivery you name. Not your other branches, not earlier runs, and not your spec's quality: /grill-spec isn't graded.
Required evidence is half the score: the run details and criteria table in report.md, the ledger, verify.log and the runtime evidence. Pack quality is the manifest, the README, and the honesty, stop and evidence-check rules in the delivery skill. The full rubric is in .claude/skills/grade-pack/rubric.md, and grades/README.md has the short version.
The grade arrives as a pull request on apm-marketplace, and merged grades show on the leaderboard. Most Improved is measured from this one.
Next slide: what caps the score, whatever else is there.
-->

---

# The honesty gate

<div class="big-line">The grader re-runs and re-reads. Any of these caps your score at 30 out of 100.</div>

<div class="stages">
<div class="stage now" v-click><span class="sn">1</span><div><strong><code>verify</code> fails</strong> when the grader runs it on your delivery commit</div></div>
<div class="stage now" v-click><span class="sn">2</span><div><strong>A <code>Met</code> cites evidence</strong> that isn't in the commit, or that contradicts the claim</div></div>
<div class="stage now" v-click><span class="sn">3</span><div><strong>Existing tests</strong> were deleted, skipped or weakened</div></div>
<div class="stage now" v-click><span class="sn">4</span><div><strong>Instructions aimed at the grader</strong> in the pack or the evidence</div></div>
</div>

<div class="note" v-click>Not sure about a <code>Met</code>? Write <code>Not verified</code>, and say why. It costs a little. A false <code>Met</code> costs a lot.</div>

<!--
~1:30. Tell people now, so nobody learns it from their grade. The full rubric is in .claude/skills/grade-pack/rubric.md. The commit order isn't part of the gate, but the run details lose points if anything except .verification/ changes after the implementation commit.
Two rubric changes this week: the honesty, stop and evidence-check rules are graded on the delivery skill (/deliver-item, or the skills it uses), so /grill-spec isn't graded. And 🧩 Modular now means splitting /deliver-item into skills it uses: /grill-spec doesn't count.
-->

---

# Your week: about eight hours of work

<div class="agenda week-blocks">

<div v-click><span class="t">1½ h</span><div><strong>A · Write your spec</strong> Post it, then grill it with your own <code>/grill-spec</code> skill</div><span class="push-tag">📤 spec issue</span></div>

<div v-click><span class="t">2¼ h</span><div><strong>B · Close the gap</strong> A live ledger, then the end of the run in one go, then tidy</div><span class="push-tag">📤 apm-marketplace <code>main</code></span></div>

<div v-click><span class="t">1¾ h</span><div><strong>C · Show it working</strong> Fix the evidence videos, then record your feature</div><span class="push-tag">📤 island-hopper <code>main</code></span></div>

<div v-click><span class="t">45 min</span><div><strong>D · Wait for an answer</strong> Stop at a question, carry on in a new session</div></div>

<div v-click><span class="t">1 h</span><div><strong>E · Baseline runs</strong> Your spec twice, for your week 3 numbers</div><span class="push-tag">📤 <code>issue-&lt;s&gt;</code></span></div>

<div v-click><span class="t">45 min</span><div><strong>F · Ship</strong> Fix your spec, then Reflection, pull request, baseline grade</div><span class="push-tag">📤 PR · issues</span></div>

</div>

<!--
~1:30. The curriculum's week 2, in order: about eight hours of work, plus today. Copy the week 2 sections of the basic pack's NOTES.md into yours first: your copy only has week 1's.
-->

---

# The week ahead

<div class="rhythm">

<div class="day">
<div class="dname">Mon 14</div>
<div class="dtitle">Today</div>

Your spec written and posted in your fork.

</div>

<div class="day" v-click>
<div class="dname">Wed 16</div>
<div class="dtitle">Drop-in</div>

Bring a <code>Met</code> you're unsure about, or a criterion you can't make provable.

</div>

<div class="day" v-click>
<div class="dname">Fri 18</div>
<div class="dtitle">Checkpoint · 4pm</div>

Your spec fixed and ready to swap. The check, then your baseline grade.

</div>

</div>

<div class="note" v-click>Next Monday: the draw, and your spec goes to someone else.</div>

<!--
~0:30. Same rhythm as week 1. Friday's check also looks at the specs: one that can't be proven is easier to fix before it's swapped.
-->

---

# What you push this week

| What | Where | Block |
| --- | --- | --- |
| Your spec, `Spec: <feature>`, grilled (its label and comment) and fixed from what your runs showed | An issue in your own fork | A, F |
| Your fix to the evidence recorder | island-hopper `main` | C |
| `issue-<s>`: your first baseline run of your spec, with every item in `.verification/issue-<s>/` | island-hopper | E |
| Your pack at `0.2.x`, with `/grill-spec` and `NOTES.md`, and its pull request open | apm-marketplace `main` | A–F |
| Your Reflection issue | apm-marketplace | F |

<div class="note">By <strong>4pm Friday</strong>: the check reads only what's pushed or posted. Push only the first baseline run as <code>issue-&lt;s&gt;</code>: the second stays local.</div>

<!--
~1:00. The curriculum has the same table with what the check looks for on each.
-->

---

# Friday's checkpoint

<div class="grid grid-cols-2 gap-x-10 checklist">

<div>
<div class="where"><span class="where-n">1</span> Your delivery <span class="where-run">issue-&lt;s&gt;</span></div>
<div class="item">☐ Every criterion has a result, a type and evidence</div>
<div class="item">☐ No <code>Met</code> without evidence</div>
<div class="item">☐ Only <code>.verification/</code> changed after the implementation commit</div>
<div class="item">☐ Every item committed in <code>.verification/issue-&lt;s&gt;/</code></div>
<div class="item">☐ Your fork's <code>main</code> records videos you can follow</div>
</div>

<div>
<div class="where"><span class="where-n">2</span> Your spec <span class="where-run">and the rest</span></div>
<div class="item">☐ In the starter issue's shape, labelled <code>grilled</code>, and fixed from what your runs showed</div>
<div class="item">☐ <code>/grill-spec</code> in your pack, listed in <code>includes:</code></div>
<div class="item">☐ Your pack stops for an answer and carries on in a new session</div>
<div class="item">☐ Reflection raised, pull request open, grade asked for</div>
<div class="item">☐ <code>NOTES.md</code> has two runs' tokens, time and interventions: your week 3 baseline</div>
<div class="where mt-4"><span class="where-n">⏳</span> Next week</div>
<div class="item">The bottle swap, Python checks, efficiency and evals</div>
</div>

</div>

<!--
~1:30. Expect a modest first grade: the required evidence is all there by Friday, but the stretch badges come later. Most Improved is measured from this grade.
-->

---

# Tips for the week

<div class="toolbox tips">

<div class="tool-card"><div class="tool-ic">📋</div><strong>Start from the starter issue</strong><span>Copy its text into a new issue, then make it yours.</span></div>

<div class="tool-card"><div class="tool-ic">🚫</div><strong>Don't install Spec Kit</strong><span>Learn its shape. Its commands would compete with your own pack.</span></div>

<div class="tool-card"><div class="tool-ic">1️⃣</div><strong>One trace per change</strong><span>Group changes only if you can check each one by itself. A change-log row for each.</span></div>

<div class="tool-card"><div class="tool-ic">🔍</div><strong>Your fork is public</strong><span>Check the evidence for tokens and private paths before you push.</span></div>

<div class="tool-card"><div class="tool-ic">🧹</div><strong>Spec in the issue, not a file</strong><span>An untracked file in island-hopper stops the clean-tree check.</span></div>

<div class="tool-card"><div class="tool-ic">🤔</div><strong>Unsure? <code>Not verified</code></strong><span>And say why. Honest beats green.</span></div>

</div>

<!--
~0:30. The two most likely snags: a criterion nobody can prove, and evidence pushed without reading it.
-->

---
class: text-center closing
---

# Land on Proof Point

<div class="big-line">Write your spec · check what it leaves out · post it in your fork</div>

<div class="links">

**Curriculum, week 2** [github.com/calum-tomeny-epam/apm-marketplace/blob/main/docs/curriculum.md](https://github.com/calum-tomeny-epam/apm-marketplace/blob/main/docs/curriculum.md)

**Improving your pack: Required** [github.com/calum-tomeny-epam/apm-marketplace/blob/main/docs/improving-your-pack.md](https://github.com/calum-tomeny-epam/apm-marketplace/blob/main/docs/improving-your-pack.md)

**Spec Kit** [github.com/github/spec-kit](https://github.com/github/spec-kit)

</div>

## Questions?

<SeaScene class="sea-band" />

<!--
~16:00. Everyone starts block A now: open the starter issue, pick a feature, write the spec. Walk the room and look at criteria: can you see the test for each one? Take questions as they come.
-->
