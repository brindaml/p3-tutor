# Notes

## What Riley knows
- Python from classes: functions, lists and dicts, reading JSON, and calling a web API in one class project.
- Has used a chatbot for homework help and report drafts, and has noticed that it can state an outdated fact with confidence.
- A language model takes text in and writes text out, one token at a time, from patterns learned in training (learning record 0001).
- The agent loop at a high level: the model asks for an action, the action is carried out, the result comes back, and this repeats until it is done (learning record 0002).

- From memory, four days later (quiz 0001, s2): what makes a system an agent, that the model outputs a tool request, how to count model calls in a run, and why a tool result goes back to the model (learning record 0003).

## What Riley does not know yet
- Stopping conditions: chose to let a stuck agent keep running instead of adding a step limit (M6, quiz 0001 s2, q3).
- Who runs tools is not yet reliable: right on q2, but said on q4 that the model runs them itself (M4).
- How the model chooses a tool: named only the tool's name, not its description of what it does and its parameters (q6).
- Has never called a language model from code or written a tool definition.
- Has heard the words "token" and "context window" but cannot say what they limit or why they affect cost.
- Has not met memory, retrieval, workflows versus agents, or multi-agent systems.
- Has no machine-learning background beyond one statistics course.

## Working notes
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  `s2` is graded (`grades/0001-s2.json`); `s1` has not been graded.
- Before moving on, revisit stopping conditions (M6), then the model/program split (M4) and tool descriptions.
- After that, next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
