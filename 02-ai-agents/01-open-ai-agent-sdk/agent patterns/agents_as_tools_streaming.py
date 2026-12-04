from models import kilo_model, nvd_model

import asyncio

from agents import (
    Agent,
    AgentToolStreamEvent, 
    ModelSettings,
    Runner, 
    trace,
)
from agents.decorators import tool

@tool(
    name_override="billing_status_checker",
    description_override="Answer questions about customer billing status.",
)
def billing_status_checker(customer_id: str | None = None, question: str = "") -> str:
    """Return a canned billing answer or a fallback when the question is unrelated."""
    normalized = question.lower()
    if "bill" in normalized or "billing" in normalized:
        return f"This customer (ID: {customer_id})'s bill is $100"
    return "I can only answer questions about billing."

def handle_stream(event: AgentToolStreamEvent) -> None:
    """Print readable streaming events from the nested agent."""

    stream = event["event"]
    agent_name = event["agent"].name

    # Print agent information
    print(f"\n[{agent_name}]")

    # Identify the event type
    if stream.type == "run_item_stream_event":

        item = stream.item

        if item.type == "tool_call_item":
            print(f"Calling tool: {item.raw_item.name}")

        elif item.type == "tool_call_output_item":
            print(f"Tool result: {item.output}")

        elif item.type == "message_output_item":
            print(f"Agent response: {item.raw_item.content}")

    elif stream.type == "raw_response_event":
        print("Model is generating a response...")


async def main() -> None:
    with trace("Agents as tools streaming example"):
        billing_agent = Agent(
            name="Billing Agent",
            instructions="You are a billing agent that answers billing questions.",
            model_settings=ModelSettings(tool_choice="required"),
            tools=[billing_status_checker],
            model=kilo_model
        )

        billing_agent_tool = billing_agent.as_tool(
            tool_name="billing_agent",
            tool_description="You are a billing agent that answers billing questions.",
            on_stream=handle_stream,
        )

        main_agent = Agent(
            name="Customer Support Agent",
            instructions=(
                "You are a customer support agent. Always call the billing agent to answer billing "
                "questions and return the billing agent response to the user."
            ),
            tools=[billing_agent_tool],
            model=kilo_model
        )

        result = await Runner.run(
            main_agent,
            "Hello, my customer ID is ABC123. How much is my bill for this month?",
        )

    print(f"\nFinal response:\n{result.final_output}")


if __name__ == "__main__":
    asyncio.run(main())