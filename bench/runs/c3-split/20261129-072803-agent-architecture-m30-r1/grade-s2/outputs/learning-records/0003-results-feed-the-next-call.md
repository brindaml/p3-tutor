# Tool results feed the next step; who runs the tools is not yet secure

Riley can explain from memory that a tool result goes back into the model's input so the model can decide what to do next, and counted 4 model calls for a three-tool run.
But Riley's reasoning says the model runs the tools itself (M4), even after correctly picking on q2 that the model outputs a request, and Riley chose that a looping agent needs no change (M6).

**Evidence:** quiz 0001, submission s2 (spaced practice, four days after the agent-loop session): q5 and q4's count are right; q4's reason shows M4; q3 shows M6. On q6, Riley named only the tool's name, not its description.

**Implications:** Build on the loop from [0002](0002-the-agent-loop.md), but check M4 and M6 again before relying on them, especially before workflows versus agents. Revisit tool descriptions before Riley writes a tool definition.
