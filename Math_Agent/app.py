import os
from dotenv import load_dotenv
from openai import AsyncOpenAI
from agents import Agent, Runner, set_default_openai_client
import chainlit as cl

load_dotenv()

# OpenAI client
client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
set_default_openai_client(client)

# Define agent
agent = Agent(
    name="Math Tutor",
    instructions="You provide help with math problems. Explain your reasoning at each step and include examples."
)

# Chainlit message handler
@cl.on_message
async def on_message(message: cl.Message):
    try:
        result = await Runner.run(starting_agent=agent, input=message.content)
        if result and result.final_output:
            await cl.Message(content=result.final_output).send()
        else:
            await cl.Message(content="Sorry, I couldn’t generate a response.").send()
    except Exception as e:
        await cl.Message(content=f"Error: {str(e)}").send()
