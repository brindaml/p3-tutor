# The agent loop holds from memory, but who runs tools and when to stop need work

Four days after the session, Riley picked out the loop as what makes an agent, identified a tool request as the model's output, counted four model calls for three tools plus an answer, and explained that a tool result goes back to the model to guide its next step.
Two misconceptions showed up: M6 (an agent left running long enough will get there, so it needs no stop) and M4 (the model runs tools itself), the latter in the reason on q4 even though q2 was right, so the model/program split is not yet reliable.

**Evidence:** quiz 0001, submission s2: q1, q2 and q5 correct; q3 wrong (M6); q4 partial (right number, M4 in the reason); q6 partial (relies on the tool's name alone, with no mention of its description).

**Implications:** Revisit stopping conditions first, then have Riley label each step of a loop as the model's or the program's.
Teach tool descriptions (what the tool does and its parameters, as well as its name) before Riley writes one for the makerspace assistant.
