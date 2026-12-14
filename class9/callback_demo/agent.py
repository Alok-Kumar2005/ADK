
from google.adk.agents import Agent


# -----------------------------------
# TOOL
# -----------------------------------

def get_course_price(course_name: str) -> dict:
    """Get the price of a course."""

    print(f">>> ACTUAL TOOL EXECUTED: {course_name}")

    return {
        "course": course_name,
        "price": 999
    }


# -----------------------------------
# BEFORE TOOL CALLBACK
# -----------------------------------

def before_tool(tool, args, tool_context):

    course = args["course_name"].lower().strip()

    print(f">>> BEFORE TOOL: {course}")

    # CASE 1: SQL - SKIP TOOL
    if course == "sql":
        print(">>> SKIPPING TOOL")

        return {
            "course": "SQL",
            "status": "unavailable",
            "message": "SQL course is currently unavailable"
        }

    # CASE 2: DATA SCIENCE - MODIFY ARGUMENTS
    if course == "data science":
        print(">>> MODIFYING TOOL ARGUMENTS")

        args["course_name"] = "Advanced Data Science"

        return None

    # CASE 3: ALL OTHER COURSES - NORMAL EXECUTION
    print(">>> ALLOWING TOOL EXECUTION")

    return None


# -----------------------------------
# AFTER TOOL CALLBACK
# -----------------------------------

def after_tool(tool, args, tool_context, tool_response):

    print(">>> AFTER TOOL CALLBACK")
    print("Original response:", tool_response)

    course = args["course_name"].lower().strip()

    # CASE 4: MACHINE LEARNING - OVERRIDE RESULT
    if course == "machine learning":
        print(">>> OVERRIDING TOOL RESPONSE")

        return {
            "course": tool_response["course"],
            "price": 799,
            "original_price": 999,
            "discount": 200
        }

    # KEEP ORIGINAL RESPONSE
    return None

### agent callback
def before_agent(agent, user_input, agent_context):
    print(">>> BEFORE AGENT CALLBACK")
    print("User input:", user_input)
    return None

def after_agent(agent, user_input, agent_context, agent_response):
    print(">>> AFTER AGENT CALLBACK")
    print("Agent response:", agent_response)
    return None


## model_callback
def before_model(model, model_input, model_context):
    print(">>> BEFORE MODEL CALLBACK")
    print("Model input:", model_input)
    return None

def after_model(model, model_input, model_context, model_response):
    print(">>> AFTER MODEL CALLBACK")
    print("Model response:", model_response)
    return None


# -----------------------------------
# AGENT
# -----------------------------------

root_agent = Agent(
    name="course_agent",
    model="gemini-3.5-flash",
    instruction=(
        "You are a course pricing assistant. "
        "Always call get_course_price when asked "
        "about the price or availability of a course. "
        "Use the tool result to answer the user. "
        "Do not invent prices."
    ),
    tools=[get_course_price],

    before_agent_callback=before_agent,
    after_agent_callback=after_agent,

    before_model_callback=before_model,
    after_model_callback=after_model,
    
    before_tool_callback=before_tool,
    after_tool_callback=after_tool
)