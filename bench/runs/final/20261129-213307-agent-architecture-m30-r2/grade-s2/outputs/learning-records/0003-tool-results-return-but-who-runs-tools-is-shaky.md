# Tool results feed the next step, but who runs the tools is not yet solid

Riley can explain that a tool's result goes back to the model as input, so the model can decide what to do next, which is a good starting point for teaching context.
Who runs the tools is still shaky: Riley picked the request-only option on q2, then wrote on q4 that the model runs each tool itself (M4), so check this again before building on it.

**Evidence:** quiz 0001, submission s2 (from memory, four days after the first attempt): q1, q2 and q5 correct; q4 partial, with the right count of 4 and a wrong reason (M4); q3 wrong, choosing to let a stuck agent run longer instead of adding a step limit (M6); q6 partial, saying the model picks a tool by its name alone.

**Implications:** Revisit the split between model and program early in the next lesson, along with step limits (M6) and the role of tool descriptions, which matters for the mission goal of writing one.
Record 0002 left open whether Riley sees that each step is a separate model call; the count on q4 and the answer to q5 support that, but whether the program runs each tool remains open.
