from strands import Agent
from strands_tools.browser import LocalChromiumBrowser
from strands.models.openai import OpenAIModel

browser_tool = LocalChromiumBrowser()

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

agent = Agent(model=model,tools=[browser_tool.browser])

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
