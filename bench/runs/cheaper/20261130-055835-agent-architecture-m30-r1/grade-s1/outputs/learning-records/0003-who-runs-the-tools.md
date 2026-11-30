# Who runs the tools and what the model remembers are still open

On quiz 0001's first attempt, Riley identified the loop as what makes an agent, chose a step limit to stop a stuck agent, and explained that the model picks a tool from the names and descriptions it is sent.
Riley also showed M4 (the model runs tools itself, so three tool uses and an answer take one model call) and M3 (the model remembers earlier sessions on its own), so both need work before lessons build on them.

**Evidence:** quiz 0001, submission s1: q1 and q3 correct (multiple choice, no reasons given); q2 and q4 wrong (M4); q5 partial (result goes back to the model, no reason given); q6 partial (right on descriptions, M3 in the second sentence).

**Implications:** Practise the split between model and program, with each model call numbered and its input written out, which also covers why the result goes back.
That leads into the planned context and memory work, which should address M3 directly.
This is evidence from the day of the agent-loop session; `submissions/s2.json`, a later attempt, has not been graded, so it may change this picture.
