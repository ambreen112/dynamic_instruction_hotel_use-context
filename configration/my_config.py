from decouple import config
from agents import AsyncOpenAI, OpenAIChatCompletionsModel

api_key = config("GEMINI_API_KEY")
Base_url = config("base_url")


client =AsyncOpenAI(
    api_key= api_key,
    base_url=Base_url
)


model= OpenAIChatCompletionsModel(
    model= "gemini-2.5-flash" ,
    openai_client= client
)