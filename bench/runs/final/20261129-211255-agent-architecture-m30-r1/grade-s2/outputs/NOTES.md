# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).
- A tool's result goes back to the model as its next input, and three one-tool requests plus the final answer take four model calls (quiz 0001, s2; learning record 0003).

## What Riley does not know yet
- Not secure on who runs tools: picked "the model outputs a request" (q2), then wrote that the model runs each tool itself (q4), M4 (quiz 0001, s2; learning record 0004).
- Chose to let a stuck loop keep running instead of adding a step limit, M6 (quiz 0001, s2, q3).
- Said the model picks a tool by its name; did not mention the description or parameters the program gives it (quiz 0001, s2, q6). This matters for the mission goal of writing a tool description.
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `s2` is graded (`grades/0001-s2.json`); `s1` has not been graded yet.
- Suggested practice: trace the q4 laser cutter request in two columns, Model and Program, including the step-limit stop. Check this and tool descriptions before relying on them.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
