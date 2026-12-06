import asyncio

from dotenv import load_dotenv

load_dotenv("state_agent/.env")  # adk web does this for you; a script must do it itself

from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from state_agent.agent import root_agent  # <- your existing agent

APP_NAME = "session_agent"
USER_ID = "alok"

# ---------------------------------------------------------------
# 1. SessionService: where sessions are stored
# ---------------------------------------------------------------
session_service = InMemorySessionService()

# ---------------------------------------------------------------
# 2. Runner: connects the agent to the session service
# ---------------------------------------------------------------
runner = Runner(agent=root_agent, 
                app_name=APP_NAME, 
                session_service=session_service
            )


# ---------------------------------------------------------------
# 3. Create a session (one conversation)
#    Session services are async, so we wrap the call in asyncio.run()
# ---------------------------------------------------------------
def create_session():
    session = asyncio.run(
        session_service.create_session(app_name=APP_NAME, # session id is automatically generated
                                       user_id=USER_ID,
                                       state= {"student_name": "alok"}  # initial state for the session
                                    )
    )
    print(f"Created session with id: {session.state}")
    return session


# ---------------------------------------------------------------
# 4. Send one message to a session through the Runner
# ---------------------------------------------------------------
# def ask(session_id: str, text: str):
    
#     print(f"User: {text}")
#     message = types.Content(role="user", 
#                             parts=[types.Part(text=text)]
#                         )

#     for event in runner.run(user_id=USER_ID, 
#                             session_id=session_id, 
#                             new_message=message
#                         ):
#         if event.is_final_response():
#             print(f"Agent: {event.content.parts[0].text}\n")


# # ---------------------------------------------------------------
# # Demo
# # ---------------------------------------------------------------
# print("=== Conversation 1 ===")
# chat_1 = create_session()
# ask(chat_1.id, "Hi, my name is alok")
# ask(chat_1.id, "What is my name?")        # same session -> remembers

# print("=== Conversation 2 ===")
# chat_2 = create_session()
# ask(chat_2.id, "What is my name?")        # new session -> doesn't know













## Code for method 4
def ask(session_id: str, text: str, state_delta: dict|None = None):
    
    print(f"User: {text}")
    message = types.Content(role="user", 
                            parts=[types.Part(text=text)]
                        )

    for event in runner.run(user_id=USER_ID, 
                            session_id=session_id, 
                            new_message=message,
                            state_delta=state_delta
                        ):
        if event.is_final_response():
            print(f"Agent: {event.content.parts[0].text}\n")


# ---------------------------------------------------------------
# Demo
# ---------------------------------------------------------------
print("=== Conversation 1 ===")
chat_1 = create_session()
ask(chat_1.id, "what is an AI Agent?", state_delta={"mode": "detailed"})
ask(chat_1.id, "What is an AI Agent?", state_delta={"mode": "brief"})        # same session -> remembers

## these method 4 is mostly for user and other from 1 to 3 is for agent to agent communication. so we will not use it in this demo.