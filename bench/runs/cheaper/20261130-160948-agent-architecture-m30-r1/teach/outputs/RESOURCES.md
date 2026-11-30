# Agent architecture Resources

## Knowledge

- [Anthropic: Effective context engineering for AI agents](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, just-in-time retrieval, compaction, structured note-taking. Primary source for O3.
- [Claude docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how it grows each turn, what happens on overflow. Use for: limits and cost.
- [Claude docs: Using the Messages API](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  The API is stateless by default, so the program sends the history with each request (has an opt-in beta for server-kept threads). Use for: who holds the memory.
- [LangChain docs: Memory overview](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term (one thread) versus long-term (across threads) memory. Use for: what to keep between sessions.
- [Anthropic: Contextual Retrieval](https://anthropic.com/research/contextual-retrieval)
  Basic retrieval: chunking, embeddings, keyword (BM25) search, when to skip retrieval. 2024 experiments. Use for: finding pages in long manuals.

## Wisdom (Communities)

- [LangChain Forum](https://forum.langchain.com/)
  Discussion and help forum run around LangChain's tools. Use for: critique of a memory or retrieval design.
