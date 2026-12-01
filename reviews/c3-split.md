# Reviews: c3-split

Your quick rounds while you split up the teach job, and then the major review of `c3-split`.
Add one subagent of the teach pipeline per round, so the run before it shows the lesson without it and the run after it shows the lesson with it.
The major review covers the lesson only, and its previous step is `c2-review`.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c2-review/20261129-022855-agent-architecture-m30-r1, the c2-review full run

**My thoughts:**

i want to make one for the visual design to make the figures more valuable so that they aren't just minimal effort and actually add to the lesson

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/visual-designer.md, tutor/.claude/skills/teach/SKILL.md
- Why: Most of the c2-review lesson's figures were plain box-and-arrow restatements of the text (Figure 8 was two bars), so a visual-designer subagent now redesigns every figure in the draft before review, each one showing a mechanism over time, a quantity to scale, the running example mapped onto the idea, a side-by-side comparison or a failure case, with the one thing to notice marked, and the teach skill starts it between drafting and the lesson reviewer.

### Round 2

**Run:** bench/runs/_live/20261129-070038-agent-architecture-m30-r1, teach only

**My thoughts:**

the images are better, the color variation from the background could be a little stronger. i think the plannar is the best subagents to add next to ensure that the images are slightly more useful.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-planner.md, tutor/.claude/skills/teach/SKILL.md, tutor/.claude/agents/visual-designer.md
- Why: A lesson-planner subagent now plans the lesson before drafting, with a word budget, the running example and a figure brief for every section (what to picture, the kind of figure, the names and numbers, the one thing to mark), and the teach skill drafts from the plan and hands it to the visual designer, so the figures are planned around what each section needs the learner to see.

## Major review

**Run:**  bench/runs/c3-split/20261129-072803-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5

fully correct info

#### Pedagogy

Rating: 5

explained well

#### Alignment with the learning goal

Rating: 5

fully encompassed the details

#### Overall quality

Rating: 4

visuals are good but feeling a little clunky

### Compared with the previous step

it is better now because there are more visuals, but now i think they are a little clunky and taking up too much of the space.

### What the next step should fix

The next step should balance the information in text with the visuals better, now it feels like just visuals with very little supplemetal text. There were just a lot of figures, and I am a pretty visual learner but I need the supplemental information to be able to correlate them together. This was throughout the entire thing, with just lots of figures, all of them felt this way. Can you do something animated or like a click through, so its one simple example but different parts to it maybe
