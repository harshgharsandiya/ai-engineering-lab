import asyncio
from dotenv import load_dotenv
import os

from agents import Agent, Runner, OpenAIChatCompletionsModel, trace
from openai import AsyncOpenAI
from pydantic import BaseModel
from auto_mode import input_with_fallback


load_dotenv()

"""
This example demonstrates a deterministic flow, where each step is performed by an agent.
1. The first agent generates a story outline
2. We feed the outline into the second agent
3. The second agent checks if the outline is good quality and if it is a scifi story
4. If the outline is not good quality or not a scifi story, we stop here
5. If the outline is good quality and a scifi story, we feed the outline into the third agent
6. The third agent writes the story
"""

kilo_base_url = "https://ai-gateway.kilo.ai/api/v1"
kilo_api_key = os.getenv("KILO_API_KEY")

kl_client = AsyncOpenAI(
    base_url=kilo_base_url,
    api_key=kilo_api_key,
)

kilo_model = OpenAIChatCompletionsModel(
    openai_client=kl_client,
    model="kilo-auto/free"
)

model = kilo_model


story_outline_agent = Agent(
    name = "story_outline_agent",
    instructions="Generate a very short story outline based on the user's input.",
    model=model
)

class OutlineCheckerOutput(BaseModel): 
    good_quality: bool
    is_scifi: bool

outline_checker_agent = Agent(
    name="outline_checker_agent",
    instructions="Read the given story outline, and judge the quality. Also, determine if it is a scifi story.",
    output_type=OutlineCheckerOutput,
    model=model
)

story_agent = Agent(
    name="story_agent",
    instructions="Write a short story based on the given outline.",
    output_type=str,
    model=model
)


async def main():
    input_prompt = input_with_fallback(
        "What kind of story do you want? ",
        "Write a short sci-fi story.",
    )

    with trace("Deterministic story flow"):
        # 1. Generate an outline
        outline_result = await Runner.run(
            story_outline_agent,
            input_prompt
        )
        print("Outline generated")

        # 2. Check the outline
        outline_checker_result = await Runner.run(
            outline_checker_agent,
            outline_result.final_output
        )

        assert isinstance(outline_checker_result.final_output, OutlineCheckerOutput)
        if not outline_checker_result.final_output.good_quality:
            print("Outline is not good quality, so we stop here.")
            exit(0)

        if not outline_checker_result.final_output.is_scifi:
            print("Outline is not a scifi story, so we stop here.")
            exit(0)

        print("Outline is good quality and a scifi story, so we continue to write the story.")

        # 4. Write the story
        story_result = await Runner.run(
            story_agent,
            outline_result.final_output,
        )
        print(f"Story: {story_result.final_output}")


if __name__ =="__main__":
    asyncio.run(main())