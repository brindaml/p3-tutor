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
  `s1` is graded (`grades/0001-s1.json`): q1 and q3 correct, q5 and q6 partial, q2 and q4 wrong. `s2` has not been graded yet.
- From `s1`, Riley can pick out the loop as what makes an agent and a step limit as the safeguard against a stuck loop (both multiple choice).
  In their own words, they explained that the model chooses a tool from a list of names and descriptions.
- Open in `s1`: M4, shown as the model running tools itself (q2, q4; learning record 0003).
  M3, shown as the model remembering past tool choices across sessions on its own (q6); address it in the memory lesson.
  On q5, Riley gave no reason why the tool result goes back to the model.
- Suggested practice: diagram "Is the laser cutter free on Friday, and do I need training?", label each arrow MODEL or PROGRAM, and number the model calls.
- Next in the mission is context and memory, because the makerspace assistant has to answer from long machine manuals and remember each student's training status between visits.
