
import os
from dotenv import load_dotenv
from openai import AsyncOpenAI
from agents import OpenAIChatCompletionsModel

load_dotenv()

# Kilo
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


# NVIDIA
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
