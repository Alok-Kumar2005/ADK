from google.adk.agents.llm_agent import Agent
from google.adk.tools import load_memory, preload_memory

# root_agent = Agent(
#     model='gemini-3.5-flash',
#     name='root_agent',
#     description='A helpful assistant for user questions.',
#     instruction='Answer user questions to the best of your knowledge',
#     tools=[load_memory] ## work as long term memory, it will perform keyword matching and return the relevant memory to the agent.
# )

from google.adk.agents.callback_context import CallbackContext

async def save_to_memory(callback_context: CallbackContext)->None:
    """Save the session to memory after each event."""
    await callback_context.add_session_to_memory()  # save the session to memory after each event

root_agent = Agent(
    model='gemini-3.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
    tools=[load_memory],
    after_agent_callback=save_to_memory  # save the session to memory after each event
)
