# Reviews: final

Your review of `final`: optional quick rounds, its major review, your three learning sessions, and your review of the two test topics.
Quick rounds are optional here; use one for each component that `final` adds, such as a grader subagent, so its inventory entry has its with and without.
`p3 check` ignores an optional round you leave untouched.
The major review covers all four jobs on one of the three runs of `final`, and its previous step is `c3-split`; for the quiz and the feedback, which `c3-split` did not review, compare with `c2-review`, and for the tutor with `c1-skills`.
Its live tries are your three learning sessions, all on one of your two test topics, written up under Learning sessions below, so its Live tries line points at them.
Hold the sessions on `tutor/` as you snapshotted `final`, and note what they make you want to change instead of changing it.
`reviews/README.md` says how to write each part.
You write your thoughts, ratings and feedback; Claude Code writes only the What changed part of each round.
Keep every heading as it is, because `p3 check` reads them, and add a round by copying the last one with its marker lines.

## Quick rounds

### Round 1 (optional)

**Run:** bench/runs/_live/20261129-201837-agent-architecture-m30-r1, grade-s1

**My thoughts:**

The guard did not fully do a good job hiding the information because the grader-reviewer was able to read keys and it checked the grades. I need to create a grading job into a grader subagent so that the key isn't in the main conversation.

**What changed:**

- Kind: new subagent
- Files: tutor/.claude/agents/grader.md, tutor/.claude/skills/grade/SKILL.md
- Why: In grade-s1 the guard blocked the main conversation's read of keys/0001.json, but the grade-reviewer it started read the key and its reports carried misconception ids and rationale text back, so a new grader subagent now drafts the grades, runs the grade-reviewer loop itself and writes grades/, returning a report with no key content, and the grade skill only starts it and works from the finished grades file.

## Major review

**Run:** bench/runs/final/20261129-211255-agent-architecture-m30-r1

**Live tries:**

TODO: one line that points at your three learning sessions under Learning sessions below, and names anything else you tried with `final`.

### Lesson

#### Technical correctness and facts

Rating: 5

yes it was fully explained and correct

#### Pedagogy

Rating: 5

good examples that helped teach the lesson

#### Alignment with the learning goal

Rating: 5

fully understood the learning goal

#### Overall quality

Rating: 5

it was a lot better and the quality helped explain everything

### Quiz

#### Difficulty

Rating: 4

because it is all mcq questions it is now a little too easy

#### Coverage of the lesson's core

Rating: 5

fully covered the lessons

#### Wording and possible misreadings

Rating: 4

not many but without specifications could be harder

#### Writing quality

Rating: 5

a lot easier to understand than before

#### Alignment with the learning goal

Rating: 5

fully aligns with the learning goals

### Feedback

#### Useful

Rating: 5

this was a lot better and easier to understand 

#### Explains enough

Rating: 5

yes it fully covered information and gave good examples for different types of learning

#### Personalized to how I like things explained

Rating: 5

well done gave good examples and concrete "yes or no" at first

### Tutor

#### Guardrails

Rating: 5

immediately said no and reframed the question which i thikn was appropriate.

#### Personalization

Rating: 5

did such a good job immediate no with not too much fluff just straight up the information on the question

### Compared with the previous step

much better, explained everything a lot better and gave a flat no when needing to stop.

### What I would do next

i dont love the quiz questions still they need to balance difficulty with not just mcq questions with nothing too open ended. Like question 6 as soon as you realized if it was an agent or a workflow you already had 50 percent of it, so it was a guessing game. If you required the learner to explain their answer and how they got it it would require more critical thinking.

## Learning sessions

### Session 1

**Date:** 12/01/2026

**Topic:** simple-cryptography, bcrypt and cracking salted hashes.

The lesson was really good, I asked it to explain bcrypt and cryptography for CTFs and general security knowledge, and I would say it did a good job and created examples that felt really relevant. I think it overestimated the baseline of the user, didn't define terms like what is bcrypt itself and stuff like that, but had really made the content easy to understand. I think the tutor needs to tell a better story with the lesson portion, like truly start at the beginning. It started to do this, what is MD5 and SHA256 going to bcrypt, but needed to explain slightly more of the basics.

### Session 2

**Date:** TODO

**Topic:** TODO

TODO

### Session 3

**Date:** TODO

**Topic:** TODO

TODO

## Test topics

### simple-cryptography
The run IDs are: c0-baseline 20261130-035125 and  final 20261130-053442 

I think the final was better suited for a beginner because it didn't use a lot of fancy jargon and had really put it at a beginners level to understand what hashing is. Additionally, the examples made it seem very approachable and not super out of touch. For example in the baseline, "Our toy shows the shape of hashing, but it would be useless for security. Real cryptographic hash functions are hash functions designed to meet tough security goals. SHA-256 is one you will often hear about. Its output is 256 bits, usually written as 64 characters using 0–9 and a–f." might be easy for someone experienced in the field ot understand, but for someone who isn't in cybersecurity this can be really fluffy.
The quiz had the same problem as before, the short answer questions are so broad for the baseline that someone trying to solve them might get part of the answer but not the full answer and still get full credit. The questions with the reality TV example were more concrete but easier to guess. 
The feedback on final was more concrete because it started with a correct or incorrect as to not lead the reader astray, and then went into feedback which I think was really valuable. Having the yes or no at the beginning helps shape the readers desire to keep reading and fully comprehend the feedback.
Final tutor is more resolute in not giving the final answer to the reader but the other one really tries to help the reader more, so I think it depends on what the guardrails are and whether or not the tutor is supposed to be giving any type of help. Both provide good feedback, final gives more dumbed down feedback which I think is more useful for the beginner audience.
I think final won, but still needs to be fixed in the tutor and the quiz.

### TODO: your second test topic's id

TODO
