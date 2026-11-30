# Agent Architecture Glossary

Terms for designing the makerspace assistant.

## Terms

**Agent**:
A system in which a model is called in a loop: it picks actions, they are run, and the results come back to it, until it gives a final answer or a limit is reached.
_Avoid_: Chatbot (for a system that acts)

**Tool request**:
The model's output asking for a named tool to be used with given arguments.
_Avoid_: The model running the tool
