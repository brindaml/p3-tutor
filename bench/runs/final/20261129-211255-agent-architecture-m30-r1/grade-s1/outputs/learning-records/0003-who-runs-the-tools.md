# Riley showed that the line between the model and the program is not yet clear (M4)

On quiz 0001, first attempt, Riley answered that the model reads the calendar by opening the booking system itself, and that one model call covers a run in which it "runs the 3 tools itself and answers."
This should steer the next lessons: context and cost both depend on seeing that the model only requests a tool, the program runs it, and the program calls the model again with the result.

**Evidence:** quiz 0001, submission s1, items q2 and q4 (both wrong, M4). On q5, Riley said the result goes back to the model but gave no reason.

**Implications:** Revisit who does what, and count the model calls in a traced request, before relying on it in context, memory or cost. Submission s2 (four days later) is not yet graded, so check it before concluding that M4 is still open.
