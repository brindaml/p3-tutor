# The loop is solid, but who runs the tool is not yet secure

Riley identifies the agent loop, knows the model outputs a tool request, and explains that the result goes back into the model's next input so it can decide what to do next.
Their reasoning still slips into the model running tools itself (M4), so revisit the split between model and program before building on it.

**Evidence:** quiz 0001, submission s2 (spaced practice, from memory): q1, q2 and q5 correct; q4 had the right count (4) with the reason that the model runs one tool itself each call.
On q6, Riley named only the tool's name, not its description, as what the model chooses from.

**Implications:** Cover tool descriptions before Riley writes a tool definition for the makerspace assistant.
