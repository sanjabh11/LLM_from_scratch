# Research Notes (2026-02-11)

## 1. CrewAI process requirements

- Hierarchical process requires a manager model (`manager_llm`) or manager agent.
- Task outputs should be explicit with `expected_output` for better consistency.
- Crew-level `memory` and `cache` are native settings and are useful for iterative outreach optimization.

Sources:
- [CrewAI Hierarchical Process](https://docs.crewai.com/en/learn/hierarchical-process)
- [CrewAI Tasks](https://docs.crewai.com/concepts/tasks)
- [CrewAI Crews](https://docs.crewai.com/en/concepts/crews)

## 2. Tooling setup

- CrewAI docs show `SerperDevTool` and `ScrapeWebsiteTool` imports from `crewai_tools`.
- Serper requires `SERPER_API_KEY`.
- Public-page browsing should remain limited to publicly accessible URLs.

Sources:
- [CrewAI SerperDevTool](https://docs.crewai.com/en/tools/search-research/serperdevtool)
- [CrewAI ScrapeWebsiteTool](https://docs.crewai.com/tools/web-scraping/scrapewebsitetool)

## 3. OpenAI model integration

- `ChatOpenAI` supports direct model selection and configurable parameters.
- OpenAI model availability changes over time; fallback selection is required for resilience.
- As of 2026-02-11, OpenAI model docs list `GPT-5.2-Codex`; this skill probes in order:
  `gpt-5.3-codex` -> `gpt-5.2-codex` -> `gpt-5-codex` -> `o1-preview` -> `gpt-4o`.

Sources:
- [LangChain ChatOpenAI Integration](https://python.langchain.com/docs/integrations/chat/openai/)
- [LangChain ChatOpenAI API Reference](https://python.langchain.com/api_reference/openai/chat_models/langchain_openai.chat_models.base.ChatOpenAI.html)
- [OpenAI Models Documentation](https://platform.openai.com/docs/models)

## 4. LinkedIn policy constraints

- LinkedIn policy pages explicitly restrict software/bots scraping and automated account actions.
- This skill is draft-generation only; sending is manual copy/paste by a human.

Sources:
- [LinkedIn User Agreement](https://www.linkedin.com/legal/user-agreement)
- [LinkedIn Terms for Crawling and Scraping](https://www.linkedin.com/legal/crawling-terms)
