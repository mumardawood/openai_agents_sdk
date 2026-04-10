from openai import AsyncOpenAI, OpenAI
from agents import OpenAIChatCompletionsModel
from agents.tracing import set_tracing_disabled
from agents import Agent, Runner, function_tool, ModelSettings


def get_ollama_model():
    client = AsyncOpenAI(base_url="http://localhost:1143/v1", api_key="ollama")
    local_model = OpenAIChatCompletionsModel(
        model="llama3.2:latest", openai_client=client
    )

    return local_model


MODEL = get_ollama_model

agent = Agent(
    name="xyz",
    instructions="you are helpful assistent",
    model=MODEL,
    model_settings=ModelSettings(temperature=0.7, max_tokens=1000),
    tools=[],
)

query = "Hi"
result = Runner.run_sync(agent, query)
print(result.final_output)





































