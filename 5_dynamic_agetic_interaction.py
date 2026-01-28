from mcp import stdio_client, StdioServerParameters
from strands import Agent, tool
from strands.tools.mcp import MCPClient
from strands.models.openai import OpenAIModel

# --- Step 1: Create a custom user input tool ---
@tool
def user_input(question: str) -> str:
    """
    Ask the user for missing information and return their response.

    Args:
        question: The question to ask the user
    Returns:
        The user's answer as a string
    """
    return input(f"{question}: ")

# --- Step 2: Initialize MCP client ---
mcp_client = MCPClient(lambda: stdio_client(
    StdioServerParameters(
        command="npx",
        args=["@playwright/mcp@latest"]
    )
))

# --- Step 3: Initialize OpenAI model ---
model = OpenAIModel(
    client_args={"api_key": "xxx"},
    model_id="gpt-4o",
    params={"max_tokens": 1000, "temperature": 0.7}
)

# --- Step 4: Run agent with fully interactive flow ---
with mcp_client:
    tools = mcp_client.list_tools_sync()  # existing tools from MCP
    tools.append(user_input)        # add our interactive tool

    agent = Agent(model=model, tools=tools)

    # --- Step 5: Dynamic agent task ---
    user_task = """
You are an appointment booking agent.

Required fields:
- first_name
- last_name
- email
- phone
- dob
- reason
- appointment_date
- appointment_time

"first_name": "Giri",
"last_name": "Kona",
"email": "giri@gmail.com",
"phone": "342349601",
"dob": "1998-04-02",
"appointment_date": "25"

If any required field is missing, ask the user for it using the 'user_input' tool.

Once you have all fields, launch a Chromium browser and:
1. Navigate to http://localhost:8080/
2. Fill the appointment form with the collected details.
3. Click "Book Appointment".
4. On the calendar, select the date and time.
5. Click "Continue to Review" and then "Confirm Appointment".
6. Close the browser.

Return a response:
{ ok: true, message: "Appointment booked successfully" } if Appointment Confirmed! is shown on screen.,
{ ok: false, message: <error message> } if any step fails.
"""

    # --- Step 6: Execute agent ---
    result = agent(user_task)
    print(result)
