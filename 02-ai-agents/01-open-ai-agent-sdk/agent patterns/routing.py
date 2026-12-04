import asyncio
import uuid

from openai.types.responses import ResponseContentPartDoneEvent, ResponseTextDeltaEvent

from agents import Agent, Runner, TResponseInputItem, trace, RawResponsesStreamEvent, handoff, RunContextWrapper
from auto_mode import input_with_fallback, is_auto_mode

import os
from openai import AsyncOpenAI
from agents import OpenAIChatCompletionsModel
from dotenv import load_dotenv

load_dotenv()

"""
This example shows the handoffs/routing pattern. The triage agent receives the first message, and
then hands off to the appropriate agent based on the language of the request. Responses are
streamed to the user.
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

nvd_base_url = "https://integrate.api.nvidia.com/v1"
nvd_api_key = os.getenv("NVDIA_API_KEY")

nvd_client = AsyncOpenAI(
    base_url=nvd_base_url,
    api_key=nvd_api_key,
)

nvd_model = OpenAIChatCompletionsModel(
    openai_client=nvd_client,
    model="nvidia/nemotron-3.5-lightning-30b-a3b"
)

model = kilo_model
fast_model = nvd_model

french_agent = Agent(
    name="french_agent",
    instructions="You only speak French",
    model=fast_model
)

spanish_agent = Agent(
    name="spanish_agent",
    instructions="You only speak spanish",
    model=fast_model
)

english_agent = Agent(
    name="english_agent",
    instructions="You only speak english",
    model=fast_model
)

def onFrenchAgent(ctx: RunContextWrapper[None]):
    print(f"Handover to french agent")

def onSpanishAgent(ctx: RunContextWrapper[None]):
    print(f"Handover to spanish agent")

def onEnglishAgent(ctx: RunContextWrapper[None]):
    print(f"Handover to english agent")

triage_agent = Agent(
    name = "triage_agent",
    instructions="Handoff to the appropriate agent based on the language of the requests.",
    handoffs=[
        handoff(agent=french_agent, on_handoff=onFrenchAgent),
        handoff(agent=spanish_agent, on_handoff=onSpanishAgent),
        handoff(agent=english_agent, on_handoff=onEnglishAgent),
    ],
    model = model
)

async def main():
    # We'll create an ID for this conversation, so we can link each trace
    conversation_id = str(uuid.uuid4().hex[:16])

    msg = input_with_fallback(
        "Hi We speak french, spanish and english. how can i help ?",
        "Hello how do i say good evening in french?",
    )

    agent = triage_agent

    inputs: list[TResponseInputItem] = [{"content": msg, "role": "user"}]

    auto_mode = is_auto_mode

    while True:
        with trace("Routing example", group_id=conversation_id):
            result = Runner.run_streamed(
                agent, 
                input=inputs,
            )

            async for event in result.stream_events():
                if not isinstance(event, RawResponsesStreamEvent):
                    continue
                data = event.data
                if isinstance(data, ResponseTextDeltaEvent):
                    print(data.delta, end="", flush=True)
                elif isinstance(data, ResponseContentPartDoneEvent):
                    print("\n")


        inputs = result.to_input_list()
        print("\n")

        if auto_mode:
            break

        user_msg = input_with_fallback("Enter a message: ", "Thanks!")
        inputs.append({"content": user_msg, "role": "user"})
        agent = result.current_agent

if __name__ == "__main__":
    asyncio.run(main())