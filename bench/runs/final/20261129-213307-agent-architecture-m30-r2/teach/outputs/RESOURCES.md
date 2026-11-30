# Agent Architecture Resources

## Knowledge

- [Claude docs: Handle tool calls](https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls)
  Tool requests must be paired with results. Use for: trimming history safely. (Checked by the lesson reviewer.)

- [Anthropic: Effective context engineering for AI agents](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a limited budget, context rot, compaction, note-taking, just-in-time retrieval. Use for: deciding what goes into an agent's context. Primary source for O3.
- [Claude docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, what happens on overflow, usage and token counting. Use for: limits and cost.
- [Claude docs: Working with messages](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  The API is stateless: you send the full history each time (a beta thread feature is the exception). Use for: what is kept between steps.
- [Claude docs: Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  File-based memory that your own program stores and runs, with security cautions. Use for: memory between sessions.
- [Anthropic: Contextual Retrieval](https://anthropic.com/news/contextual-retrieval)
  Chunking, embeddings, keyword (BM25) search, and when to just put everything in the prompt. Use for: finding the right manual page.
