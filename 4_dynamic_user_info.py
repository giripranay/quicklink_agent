from mcp import stdio_client, StdioServerParameters
from strands import Agent
from strands.tools.mcp import MCPClient
from strands.models.openai import OpenAIModel

def book_appointment(user_info: dict):
    """
    Book an appointment dynamically using Strands Agent + MCP.
    
    user_info: dictionary containing keys:
        - first_name
        - last_name
        - email
        - phone
        - dob
        - reason
        - appointment_date
        - appointment_time
    """
    
    # Define required fields
    required_fields = [
        "first_name", "last_name", "email",
        "phone", "dob", "reason",
        "appointment_date", "appointment_time"
    ]
    
    # Ask user for missing fields
    for field in required_fields:
        if field not in user_info or not user_info[field]:
            user_info[field] = input(f"Please enter {field.replace('_',' ')}: ")

    # Initialize MCP client
    mcp_client = MCPClient(lambda: stdio_client(
        StdioServerParameters(
            command="npx",
            args=["@playwright/mcp@latest"]
        )
    ))

    # Initialize model
    model = OpenAIModel(
        client_args={
            "api_key": "xxx",
        },
        model_id="gpt-4o",
        params={
            "max_tokens": 1000,
            "temperature": 0.7,
        }
    )

    # Build user task dynamically
    user_task = f"""
Launch a Chromium browser.

Navigate to: http://localhost:8080/.

Fill the appointment form with the following details:

First Name: {user_info['first_name']}
Last Name: {user_info['last_name']}
Email Address: {user_info['email']}
Phone Number: {user_info['phone']}
Date of Birth: {user_info['dob']}
Reason for Visit: "{user_info['reason']}"

Click the "Book Appointment" button.

On the calendar view:
Select the date {user_info['appointment_date']}.
Choose the time {user_info['appointment_time']}.

Click "Continue to Review".
Click "Confirm Appointment" to finalize the booking.

Close the browser.

Return the response:
{{ ok: true, message: "Appointment booked successfully" }} if everything works.
{{ ok: false, message: <error message> }} if any step fails.
"""

    # Run agent
    with mcp_client:
        tools = mcp_client.list_tools_sync()
        agent = Agent(model=model, tools=tools)
        result = agent(user_task)
        return result


if __name__ == "__main__":
    # Example call with some info missing
    user_info = {
        "first_name": "Giri",
        "last_name": "Kona",
        "email": "giri@gmail.com",
        "phone": "4695839601",
        # missing dob, reason, date, time
    }
    result = book_appointment(user_info)
    print(result)
