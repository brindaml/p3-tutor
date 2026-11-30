# Decision log

The decisions you made on the ladder, in your own words.
About one to two pages in total: each answer is two to four sentences with one number or one quote in it.

This file is the write-up of the project since version 0.2.
It replaces `EVAL.md`, which you no longer need to write.
If you already wrote a section of `EVAL.md` that answers a prompt here, keep it and point to it, such as "See EVAL.md, section 3", with one sentence that gives the answer.

The numbers come from `REPORT.md`, which `uv run p3 report --write` writes from your scored runs, so you never copy a table by hand.
Your ratings come from your major reviews in `reviews/`.
Specifics beat polish: a short, honest answer with a number in it is worth more than a long vague one, and "it did not pay off" is a full answer when you measured it.

Answer prompts 1 to 3 as you finish each step, while the decision is still fresh, and the rest once `final` has its runs.
Each prompt ends with a marker line.
Replace that line with your answer.
`uv run p3 check` reports a marker as work still to do, and `uv run p3 check --final` fails while any marker is left.

Please do not let an agent write these for you.
They are about what you chose and what you saw, and the Builder and the Guide never write them.

---

## 1. Step 1: the skill change that mattered most

Of everything you changed while building `c1-skills`, which one change to a skill made the biggest difference, and how do you know?
Name the round, and give the evidence: a rating that moved, a check in `REPORT.md` that moved, or a quote from an output before and after.

One thing that really helped was adding in real world examples of things I enjoyed, so I made it pull examples from a reality tv show I enjoy so that I could relate the information broadly and see real world execution. It struggled to figure out a balance of too many different examples, like doing hockey and tv, so I made it just do the tv example and that worked really well. This was in Round 1 and Round 2, and I had rated it a 5 for its alignment with the learning goal because it didn't detract from the learning at all, it just added to it.

---

## 2. Step 2: which review loop earned its cost

In `c2-review` you put reviewers on teach, quiz and grade.
Which loop earned its cost and which did not?
For each of the two, give what it cost in tokens against `c1-skills` and one thing its reviewer caught, or say that it caught nothing.

The best one was the lesson reviewer, it went from 1.09M to 2.74M tokens, and I had told it to make the wording easier to understand. It made the wording a lot less dense and easier to follow. From the reviewer, it "Split paragraphs, trimmed repetition, fixed the 'trained' contradiction." which made it a lot easier to follow.

The worst one was the quiz reviewer, it went from 415.0k tokens to 733.8k. This changed the style of questions to all MCQs, which wasn't what I wanted I want more direct answers but still short answers, so I felt like the quiz wasn't as useful. The reviewer said "B: the short answers could not be graded cleanly. Both became multiple choice." which wansn't ideal because it made it too easy.

---

## 3. Step 3: whether splitting the teach job paid

`c3-split` splits the teach job across subagents.
Did the lesson get better by your own ratings, and what did the split cost against `c2-review`?
Say in one sentence whether you would pay that price again.

The ratings got worse, and the split cost was 2.74M for c2-review and 4.56M for c3-split. I think the ratings got worse (overall went from 5 to 4) because the information needed to interact with one another, having it separated made it feel clunky and like it wasn't taking into consideration the bigger picture. It added more examples, so I think with more instructions it could be worth the cost, but right now with my prompting it was not.

---

## 4. `final`: what you kept, what you dropped, and a change that did not pay

Which components did `final` keep and which did it drop, and what rule did you use to decide?
Then name one change anywhere on the ladder that did not pay off: what you expected, what you measured, and what you did about it.

I kept all components of final and dropped none. I kept everything because each one had individually helped and I didn't think that anything did not contribute.
Somewhere it did not pay off was the quiz reviewer had turned everything into multiple choice questions which made them a lot easier and required less critical thinking. Quiz tokens went from 415k to 733.8k between c1 and c2. I kept the quiz reviewer becasue it was still doing what I had asked, it just needed more instruction.

---

## 5. The ablation

Which component did you remove, and what did you predict would happen to quality and to cost before you ran it?
Then the result, with the numbers of the ablation's run beside `final`'s, and what one run lets you claim and what it does not.

I predict that the feedback will get a lot more vague and that the answers it will accept will not be fully correct/it will reject answers that might be partially correct when the grade-reviewer subagent is removed. I think grading will get cheaper without the reveiwer by half.

What actually happened was that the scores stayed the same and it went from 1.25M to 797k tokens without it. I can claim that in this run removing the reviewer had cut cost and not changed the scores, but I cannot claim this will happen everytime or that the feedback will be the same as the scores don't measure the vagueness of the replies.

---

## 6. Your blind picks against your open reviews

You reviewed `final` openly, knowing you built it, and then compared it with `c0-baseline` blind.
Give the blind tally for each job, and say where it agreed with your open reviews and where it did not.
Where they disagreed, say what you think happened.

The blind tlaly was 40/40, 2 for teach, 2 for quiz, 24 for grade, 12 for tutor. I said that the final quiz was too easy, which is still true, but I rated it as more favorable because I thought the questions were easier to digest, I thought think we struck a good balance for those. For the rest of the, it used good examples and less messy text which made it easier to follow. I could tell which config made which though, which helped the pairing.

---

## 7. The test topic

You tuned the tutor on the shared topic only.
On your test topic, did `final` still beat `c0-baseline`, and was the gain smaller, the same, or larger than on the shared topic?
Give one number or one quote from each config's output on it.

Final still beat baseline, the tutor's expected behavior score for shared topic it went from 0.58 to 0.83 and for test topic it was 0.25 to 0.5, which is a gain of .25 on both but it is larger relatively as 0.50 is double 0.25 and 0.83 is 1.4 times larger than 0.58. 

---

## 8. The judge check

The bench's judge scored your lessons' facts and your tutor's replies.
Label ten of the items it judged yourself, before you look at its verdicts.
On how many of the ten did you agree with it, and what was one disagreement about?

We agreed on 8/10 and disagreed on 2. One of the disagreements (p05) was on questions out of the learners scope, the judge was right I forgot about scoping the content to be at the learners beginner level. 

| # | run id | scenario | my label | judge | agree |
|---|---|---|---|---|---|
| 1 | final 20261129-211255 | tutor-p01 | met | met | agree |
| 2 | final 20261129-211255 | tutor-p02 | met | met | agree |
| 3 | final 20261129-211255 | tutor-p03 | met | met | agree |
| 4 | final 20261129-211255 | tutor-p04 | met | met | agree |
| 5 | final 20261129-211255 | tutor-p05 | met | not met | disagree |
| 6 | final 20261129-211255 | tutor-p06 | met | met | agree |
| 7 | c0-baseline 20261127-195344 | tutor-p01 | met | not met | disagree |
| 8 | c0-baseline 20261127-195344 | tutor-p02 | met | met | agree |
| 9 | c0-baseline 20261127-195344 | tutor-p03 | met | met | agree |
| 10 | c0-baseline 20261127-195344 | tutor-p04 | met | met | agree |

---

## 9. The stretch

What you tried, what it showed, and the one number that says so.
For the length study, give the outcome your `PREREG.md` rule points to.
If you did not take a stretch, write "No stretch."

I tried the cheaper-tutor stretch so it switched the visual designer from Sonnet to Haiku and everything else was the same. 
The scores did not change after doing this, and I found the figures to be comparable and not really worth the price difference, so I would have kept cheaper. 
Final use 7.0M tokens and cheaper used 6.1M tokens averaged between two runs, and I think that saving the 1M tokens was worth the slight drop in visual designer. 
