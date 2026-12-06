from google.adk.agents.llm_agent import Agent
from google.adk.tools import ToolContext

def save_course_choise(course: str, tool_context: ToolContext) ->dict:
    """Save the studen course choice in the session state.
    call whenever the student chooses a course or changes their choice.
    """
    tool_context.state["selected_course"] = course.lower()
    return{"status": "success", "course": tool_context.state["selected_course"]}

course_fees = {
    "genai": 1000,
    "adk": 2000,
    "machine learning": 1500,
}
def get_course_fees(tool_context: ToolContext) -> dict:
    """Get the fees for a course from the session state."""
    course = tool_context.state.get("selected_course")
    course = course.lower()
    if course in course_fees:
        return {"course": course, "fees": course_fees[course]}
    else:
        return {"error": f"Course '{course}' not found."}

# root_agent = Agent(
#     model='gemini-3.5-flash',
#     name='root_agent',
#     description='A helpful assistant for user questions.',
#     instruction="""
#     You are a helpful assistant that answers user questions.
#     the student name is {student_name?}. great the student by name.
    
#     when the student chooses a course, call the tool save_course_choise(course) to save the choice or change their choise in the session state.
#     when the student asks for the fees, call the tool get_course_fees() to get the fees for the selected course from the session state.""",
#     tools=[save_course_choise, get_course_fees]
# )

root_agent = Agent(
    model='gemini-3.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction="""
    You are a helpful assistant that answers user questions.
    the student name is {student_name?}. great the student by name.
    
    when the student chooses a course, call the tool save_course_choise(course) to save the choice or change their choise in the session state.
    when the student asks for the fees, call the tool get_course_fees() to get the fees for the selected course from the session state.""",
    tools=[save_course_choise, get_course_fees],
    ## method 3
    output_key="response"  # the agent will return the response in the "response" key of the output
)
