# Agent architecture Resources

## Knowledge

- [Anthropic Engineering: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context as a finite resource, context rot, just-in-time retrieval, compaction, tool-result clearing, structured note-taking. Use for: primary source on O3.
- [Claude Platform Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, how turns accumulate, what happens on overflow. Use for: window mechanics.
- [LangChain Docs: Memory overview](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term (within one thread) versus long-term (across threads) memory. Use for: what is kept between steps and between sessions.
- [Anthropic Engineering: Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval)
  Chunking, embeddings, BM25 keyword search, top-K, when to skip retrieval, chunks that lose their context. Use for: finding pages in long manuals.
