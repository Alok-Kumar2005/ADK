from google.adk.agents.llm_agent import Agent

# root_agent = Agent(
#     model='gemini-3.5-flash',
#     name='root_agent',
#     description='A helpful assistant for user questions.',
#     instruction="""
#     You are a helpful assistant that answers user questions.
#     the student name is {student_name?}. great the student by name.""",
# )


## for method 4
root_agent = Agent(
    model='gemini-3.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction="""
    You are a helpful assistant that answers user questions.
    the student name is {student_name?}. great the student by name.
    
   explanation level : {mode?}
   if an explanation level is provided, give the answer at that level of detail. if not, give a brief answer.""",
)
