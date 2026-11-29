# The split between model and program is not yet solid

Riley thinks the model runs tools itself (M4), and so counted one model call for a request that needed four.
Riley also added that the model remembers earlier tool choices on its own (M3), despite not choosing automatic memory as what defines an agent.
Fix M4 before building on the loop (tool definitions, cost per request), and address M3 when teaching memory.

**Evidence:** quiz 0001, submission s1: M4 in q2 and q4; M3 in q6. In the same attempt, q1 and q3 (multiple choice) correctly picked the loop and a step limit; q5 said the result goes back to the model but not why; q6 correctly explained, in Riley's own words, that the model picks a tool from names and descriptions.

**Implications:** Record 0002's open check (the program runs each tool, and each step is a separate model call) is not yet met. Have Riley trace a new request in "Model" and "Program" columns and number the model calls.
