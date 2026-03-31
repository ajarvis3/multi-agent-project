import os
from functools import lru_cache

from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain.prompts import ChatPromptTemplate
from langchain.tools.retriever import create_retriever_tool
from langchain_community.tools.tavily_search import TavilySearchResults


def build_llm() -> ChatOpenAI:
    """Return a ChatOpenAI instance configured from environment variables."""
    model_name = os.getenv("MODEL_NAME", "gpt-4o-mini")
    return ChatOpenAI(model=model_name, temperature=0)


def build_vector_store() -> Chroma:
    """Return a Chroma vector store backed by the configured persistence directory."""
    persist_dir = os.getenv("CHROMA_PERSIST_DIR", "./chroma_db")
    embeddings = OpenAIEmbeddings()
    return Chroma(
        collection_name="multi_agent",
        embedding_function=embeddings,
        persist_directory=persist_dir,
    )


def build_search_tool() -> TavilySearchResults:
    """Return a Tavily web-search tool."""
    return TavilySearchResults(max_results=5)


@lru_cache(maxsize=1)
def get_agent() -> AgentExecutor:
    """
    Build and cache the tool-calling agent.

    The agent is initialised once and reused across requests to avoid the
    overhead of recreating the LLM, embeddings, and tools on every call.
    """
    llm = build_llm()

    vector_store = build_vector_store()
    retriever_tool = create_retriever_tool(
        vector_store.as_retriever(),
        name="knowledge_base",
        description="Search the local knowledge base for relevant information.",
    )

    tools = [build_search_tool(), retriever_tool]

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "You are a helpful AI assistant. Use the available tools when needed."),
            ("human", "{input}"),
            ("placeholder", "{agent_scratchpad}"),
        ]
    )

    agent = create_tool_calling_agent(llm, tools, prompt)
    return AgentExecutor(agent=agent, tools=tools, verbose=True)
