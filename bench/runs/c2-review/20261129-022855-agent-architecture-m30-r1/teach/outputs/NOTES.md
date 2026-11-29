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
- 2026-11-28: Wrote lesson 0001 on O3 (context and memory), cheat sheet `cheatsheets/context-and-memory.html` and quiz 0002. Covered is not learned: no evidence yet for O3.
- Lesson 0001's example world is the Vanderpump Rules reunion, with made-up cast members and events.
- Lesson 0001 explains that the program runs tools, sends results back, and that each step is a separate model call. This overlaps quiz 0001, whose two attempts (s1, s2) were submitted before the lesson; weigh any later retake with that in mind.
- M3 in quiz keys is used for the idea that memory of earlier conversations is automatic.
- Quiz 0001 (the agent loop and tool calling) was taken twice: `submissions/s1.json` on the day of the agent-loop session, and `submissions/s2.json` four days later, from memory, as spaced practice.
  Neither attempt has been graded yet.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
