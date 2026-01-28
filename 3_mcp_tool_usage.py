from mcp import stdio_client, StdioServerParameters
from strands import Agent
from strands.tools.mcp import MCPClient
from strands.models.openai import OpenAIModel

# Create MCP client with stdio transport
mcp_client = MCPClient(lambda: stdio_client(
    StdioServerParameters(
        command="npx",
        args=["@playwright/mcp@latest"]
    )
))

model = OpenAIModel(
    client_args={
        "api_key": "xxx",
    },
    # **model_config
    model_id="gpt-4o",
    params={
        "max_tokens": 1000,
        "temperature": 0.7,
    }
)

# Use with context manager for lifecycle management
with mcp_client:
    tools = mcp_client.list_tools_sync()
    agent = Agent(model=model, tools=tools)
    user_task = """
Launch a Chromium browser 

Navigate to: http://localhost:8080/.

Fill the appointment form with the following details:

First Name: Giri

Last Name: Kona

Email Address: giri@gmail.com

Phone Number: 4695839601

Date of Birth: 1998-04-02

Reason for Visit: “I have cold and fever.”

Click the “Book Appointment” button.

On the calendar view:

Select the date 25.

Choose the time 2:30 PM.

Click “Continue to Review”.

Click “Confirm Appointment” to finalize the booking.

Close the browser.

Return the response:

{ ok: true, message: "Appointment booked successfully" } if everything works.

{ ok: false, message: <error message> } if any step fails.
"""

    result = agent(user_task)
    print(result)
