import asyncio, os
from dotenv import load_dotenv

load_dotenv()

from claude_agent_sdk import query, ClaudeAgentOptions, AssistantMessage, ResultMessage

async def main():
    async for message in query(
        prompt=(
            "Review bugfile.py for bug that would cause crashes"
            "Fix any issue if find"
        ),
        options=ClaudeAgentOptions(
            model="nvidia/llama-3.3-nemotron-super-49b-v1",
            env={
                "ANTHROPIC_BASE_URL": "https://integrate.api.nvidia.com/v1/messages",
                "ANTHROPIC_API_KEY": os.getenv("NVDIA_API_KEY"),
            },
            allowed_tools=["Read", "Glob"],  # Auto-approve these tools
            permission_mode="acceptEdits",  # Auto-approve file edits
        )
    ):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if hasattr(block, "text"):
                    print(block.text)
                elif hasattr(block, "name"):
                    print(f"Tool: {block.name}")

        elif isinstance(message, ResultMessage):
            print(f"Done: {message.subtype}")

asyncio.run(main())
