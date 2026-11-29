# Open misconception: a stuck agent will get there if left running (M6)

Riley chose to let an agent that had repeated the same failing edit for 40 steps keep running, instead of adding a step limit.
This is not yet corrected, and it matters for both the assistant's loop design and its small model budget.

**Evidence:** quiz 0001, submission s2, item q3.

**Implications:** Check stopping conditions again with a new scenario before treating the agent loop as complete.
