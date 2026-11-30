# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- On quiz 0001 (s1): picked the loop as what makes an agent and a step limit as the safeguard for a stuck one, and explained that the model chooses a tool from the names and descriptions it is sent (learning record 0003).

## What Riley does not know yet
- As of s1, M4: thinks the model runs tools itself (q2, q4), so counted one model call where there were four.
- As of s1, M3: thinks the model remembers on its own what it did in earlier sessions (q6).
- As of s1: said a tool result goes back to the model but not why (q5).
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s1 is graded (`grades/0001-s1.json`); s2 has not been graded yet.
- Suggested practice after s1: trace "check whether the 3D printer is free Saturday, and if it is, book it" (tools `check_calendar` and an assumed `book_machine`) in Model and Program columns, numbering each model call and writing its input.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
