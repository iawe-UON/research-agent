#!/usr/bin/env python=3.14
# -*- coding: UTF-8 -*-
"""Local debug runner for the deep researcher graph."""

import asyncio
import uuid

from dotenv import load_dotenv
from langgraph.checkpoint.memory import MemorySaver

from open_deep_research.deep_researcher import deep_researcher_builder


load_dotenv("../../.env")


async def main():
    graph = deep_researcher_builder.compile(checkpointer=MemorySaver())

    config = {
        "configurable": {
            "thread_id": str(uuid.uuid4()),
            "allow_clarification": False,
            "search_api": "tavily",
            "max_concurrent_research_units": 2,
            "max_researcher_iterations": 2,
            "max_react_tool_calls": 3,
            "deepseek_thinking_disabled": True,
        }
    }

    result = await graph.ainvoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": "调研 LangGraph 在多 Agent 编排中的使用方式",
                }
            ]
        },
        config,
    )

    print(result.keys())
    print(result.get("research_brief"))
    print(result.get("final_report"))


if __name__ == "__main__":
    asyncio.run(main())
