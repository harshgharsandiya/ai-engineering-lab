# OPEN AI SDK

1. Create Agents + Other LLM use with openai library (here i used nvidia)
2. Structured Output
3. Tool Calling (Create web search tool using langsearch api)
4. Handoff

- capability of agent to invoke other agents

5. Tracing - just tracking agents flow

**OpenAI Tracing Dashboard**
![Tracing Dashboard](./traces%20openai/agent-workflow.png)
![Token Usage](./traces%20openai/token.png)
![Multi Agent](./traces%20openai/multi-agent.png)

6. Streaming

7. Gaurdrails - validate input & output for agents for fair usage

- usage:

```py
agent = Agent(
    name="Customer support agent",
    instructions="You are a customer support agent.",
    input_guardrails=[cheat_detection_guardrail],
    output_guardrails=[forbidden_words_guardrail],
    model=model,
)
```

- input gaurdrail

```py
@input_guardrail
async def cheat_detection_guardrail(
        ctx: RunContextWrapper[None],
        agent: Agent,
        input: str | list[TResponseInputItem]
) -> GuardrailFunctionOutput:
```

- input gaurdial error: `InputGuardrailTripwireTriggered`

- output gaurdial

```py
@output_guardrail
async def forbidden_words_guardrail(
    ctx: RunContextWrapper,
    agent: Agent,
    output: str) -> GuardrailFunctionOutput:
```

- output garudial error: `OutputGuardrailTripwireTriggered`

8. Multi turn conversation

9. Context Management -- pass data b/w agents

10. Visualize Agents

- ![Agent Flow](./traces%20openai/visualize.png)

11. Common Agentic [Pattern](https://github.com/openai/openai-agents-python/tree/main/examples/agent_patterns) by Open AI Agent

## Concepts

1. Decorator in python

- A decorator is a function that takes another function as input, adds or modifies its behavior, and returns a function.

```python
@decorator_name
def fun_name():
    // instruction
```

2. Kwars vs Args

- args collects positional arguments into a tuple.
- kwargs collects keyword arguments into a dictionary.
- * unpacks a tuple/list.
- ** unpacks a dictionary.

3. `from __future__ import annotations` always use at beginning of py file
