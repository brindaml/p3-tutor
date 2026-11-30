# Riley knows how tool results flow back, but not firmly who runs the tools

Riley picked the loop as what makes an agent, picked a tool request as the model's output, explained that the result goes back to the model to guide its next step, and counted 4 model calls for three tools plus an answer.
But Riley's reason for that count says the model runs each tool itself (M4), so the split between model and program needs work before building on it. Riley also chose to let a stuck agent keep running (M6), and said the model picks a tool by its name, leaving out the description.

**Evidence:** quiz 0001, submission s2 (taken from memory four days after s1, as spaced practice): q1, q2 and q5 correct; q3 wrong (M6); q4 and q6 partial (q4 shows M4).

**Implications:** Have Riley label each step of a loop as MODEL or PROGRAM, and add a stopping rule such as a step limit, which matters for the small model budget.
Cover tool descriptions before Riley writes one for the makerspace assistant.
M4 and M6 are open, not corrected.
