# Riley knows the loop's shape but thinks the model runs the tools (M4)

On quiz 0001, Riley picked the loop as what defines an agent and a step limit as the safeguard, but said the model opens the booking system itself and runs three tools within one call.
Fix this before building on the loop, since it also hides what each request costs in model calls.

**Evidence:** quiz 0001, submission s1: q2 and q4 wrong (M4); q1 and q3 correct (multiple choice).
In q6, Riley explained that the model picks a tool from names and descriptions, but added that it remembers past choices on its own (M3).
In q5, Riley said the result goes back to the model but gave no reason.

**Implications:** This answers the open check in record 0002 as of s1: Riley did not yet show that the program runs each tool or that each step is a separate model call.
Submission s2 is a later attempt that has not been graded, so it may change this picture.
