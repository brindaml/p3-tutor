# The split between model and program is not yet solid (M4, M3)

On quiz 0001's first attempt, Riley answered that the model reads the booking system on its own (q2) and runs three tools itself within one model call (q4), which is M4, and added that the model remembers its earlier tool picks across sessions by itself (q6), which is M3.
Riley did explain that the model picks a tool from a list of names and descriptions, and that a tool's result goes back to the model (without saying why), so the next teaching should start from that and fix who runs, sends back and saves things before building on it for context and memory.

**Evidence:** quiz 0001, submission s1: q2, q4, q5 and q6. On q1 and q3 (multiple choice), Riley also picked the loop as what makes an agent and a step limit as the safeguard for a stuck one.

**Implications:** Neither M4 nor M3 has evidence of being corrected from this attempt. The later attempt, `submissions/s2.json`, is still ungraded, so this record describes s1 only. Record 0002's open check (the program runs each tool, and every step is a separate model call) was not passed on s1.
