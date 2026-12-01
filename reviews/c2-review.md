# Reviews: c2-review

Your quick rounds while you build the review loops on teach, quiz and grade, and then the major review of `c2-review`.
Add one reviewer subagent per round, so the run before it shows the output without it and the run after it shows the output with it.
The major review covers the lesson, the quiz and the feedback, and its previous step is `c1-skills`.
Say in it whether the problems your `c1-skills` review found are gone.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1

**Run:** bench/runs/c1-skills/20261128-030511-agent-architecture-m30-r1, the c1-skills full run

**My thoughts:**

I want a reviewer to validate that the examples are good and also ensure that the text isn't so dense and doesn't have as much jargon, make it easier to follow with not as much blocks of text.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/lesson-reviewer.md, tutor/.claude/skills/teach/SKILL.md
- Why: The c1 review found the examples convoluted and only loosely tied to the idea and the lesson dense and wordy, so a lesson-reviewer with a fresh context checks the draft in drafts/ in four separate sections, with checks for one simple example world built on its own mechanics, undefined jargon, walls of text and repeated filler, and the teach skill now revises at most twice, writes the lesson to lessons/ once and records the loop in review-records/NNNN-teach.md.

### Round 2

**Run:** bench/runs/_live/20261128-063209-agent-architecture-m30-r1, teach and quiz

**My thoughts:**

The reviewer did a good job.The quiz is good for the most part, keep the eamples the way they are but the short answers could be difficult to be gradeed. make them have a stronger black and white answer where there is little wishy washy-ness.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/quiz-reviewer.md, tutor/.claude/skills/quiz/SKILL.md
- Why: The short items asked for a choice and a reason in one sentence (q3, q6) and keyed full sentences that a grader would have to match in meaning, so a quiz-reviewer with a fresh context checks the drafts in drafts/ in five sections, led by a check that every short item asks for one thing with a keyed answer of a few words that grades right or wrong at a glance, and the quiz skill now revises at most twice, writes quizzes/ and keys/ once and records the loop in review-records/NNNN-quiz.md.

### Round 3

**Run:** bench/runs/_live/20261129-021238-agent-architecture-m30-r1, quiz and grade-s1

**My thoughts:**

the quiz reviewer was good, for the grade reviewer you want to reward partial understanding but ensure that the viewer knows which one is correct and which one isn't. you can say part of this answer was right, but this is what makes it wrong.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grade-reviewer.md, tutor/.claude/skills/grade/SKILL.md
- Why: Partial feedback could leave the learner unsure which part cost them (q5 said "Half there" without saying why the missing part made the answer incomplete), so a grade-reviewer with a fresh context checks the draft grades in drafts/, flags any wrong verdict that hides a right part and any partial feedback that does not say first which part is right and then what makes it wrong, and the grade skill now revises at most twice, writes grades/ once and records the loop in review-records/NNNN-sN-grade.md.

## Major review

**Run:**  bench/runs/c2-review/20261129-022855-agent-architecture-m30-r1

**Live tries:**

TODO

### Lesson

#### Technical correctness and facts

Rating: 5

the facts are all really straight

#### Pedagogy

Rating: 5

examples are helpful

#### Alignment with the learning goal

Rating: 5

fully understoof purpose

#### Overall quality

Rating: 5

feel like i learned a lot

### Quiz

#### Difficulty

Rating: 4

could be a little more complex

#### Coverage of the lesson's core

Rating: 5

fully covered lesson

#### Wording and possible misreadings

Rating: 5

none

#### Writing quality

Rating: 5

good and straight forward

#### Alignment with the learning goal

Rating: 5

aligned well

### Feedback

#### Useful

Rating: 5

very useful

#### Explains enough

Rating: 5

yes explains good and bad

#### Personalized to how I like things explained

Rating: 5

yes adds examples

### Compared with the previous step

this does a lot better and includes good examples that are useful

### What the next step should fix

the questions need to be a little bit harder, maybe like mcq with an "explain your answer" otherwise they are too straight forward, like q2 it was just an easy answer but you want the learner to feel like they have to critically think more. Adding an explain your answer so there is still a true and false for the correct answer but requires more thought would be helpful.
