# The loop and tool requests hold from memory; the program's jobs are still shaky

Four days after the agent-loop session, Riley identified the loop as what makes an agent, picked a tool request as the model's output, and explained that the result goes back in as input so the model can decide what to do next.
The split between model and program is not yet reliable: their q4 reason says the model runs each tool itself (M4), even though q2 was right, and on q3 they chose to let a stuck agent keep running instead of adding a step limit (M6).

**Evidence:** quiz 0001, submission s2: q1, q2 and q5 correct; q3 wrong (M6); q4 partial (right count, M4 in the reason); q6 partial (said the model chooses a tool by its name alone, leaving out the description and parameters).

**Implications:** Before or alongside context and memory, revisit what the program does (runs tools, feeds results back, enforces a stop), and teach tool descriptions before Riley writes a tool definition.
Neither M4 nor M6 has been shown to be corrected yet.
