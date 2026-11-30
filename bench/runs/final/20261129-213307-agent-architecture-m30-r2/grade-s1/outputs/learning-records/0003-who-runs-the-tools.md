# Open misconception: the model runs tools itself (M4)

On quiz 0001, Riley said the model reads the booking system on its own (q2), and that one model call runs all three tools and then answers (q4), so the split between model and program in the loop of record 0002 is not yet secure.
The model only requests a tool; the program runs it and calls the model again with the result, which also determines how many model calls, and so how much cost, a request takes.

**Evidence:** quiz 0001, submission s1: q2 and q4 show M4. q6 correctly says the model picks a tool from a list of names and descriptions, but adds that it remembers past picks on its own across sessions (M3). q5 says the result goes back to the model but gives no reason. q1 and q3 (multiple choice) were correct: the loop is what makes an agent, and a step limit guards against a stuck one.

**Implications:** Revisit the model and program handoffs before building on the loop. Address M3 in the coming context and memory session. Submission s2, a later attempt at the same quiz, was not graded when this was written.
