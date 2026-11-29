# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

## What Riley does not know yet
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  s1 is graded (`grades/0001-s1.json`); s2 has not been graded yet.
- From s1 (learning record 0003):
  - Solid so far: picked the loop as what defines an agent and a step limit as the safeguard (multiple choice); explained that the model picks tools from their names and descriptions.
  - Partly there: knows tool results go back to the model, but did not say why.
  - To fix first: M4, the model runs tools itself (q2, q4), including counting one model call instead of four.
  - Also open: M3, the model remembers earlier sessions on its own (q6).
  - Next practice: trace "Is the 3D printer free Friday? If it is, book it." in Model and Program columns, numbering each model call.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
