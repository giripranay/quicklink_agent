# interactive_appointment_agent.py
from typing import Optional, Dict, Any, List
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
import traceback

# Keep your original imports for MCP/Agent/OpenAI/Tools
from mcp import stdio_client, StdioServerParameters
from strands import Agent, tool
from strands.tools.mcp import MCPClient
from strands.models.openai import OpenAIModel

# --- Pydantic model for the API ---
class AppointmentInfo(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    dob: Optional[str] = None
    reason: Optional[str] = None
    appointment_date: Optional[str] = None
    appointment_time: Optional[str] = None

# --- FastAPI app ---
app = FastAPI(title="Appointment Booking API (MCP Agent)")

REQUIRED_FIELDS = [
    "first_name",
    "last_name",
    "email",
    "phone",
    "dob",
    "reason",
    "appointment_date",
    "appointment_time",
]

def missing_fields_from_payload(payload: Dict[str, Any]) -> List[str]:
    missing = []
    for f in REQUIRED_FIELDS:
        v = payload.get(f)
        if v is None or (isinstance(v, str) and v.strip() == ""):
            missing.append(f)
    return missing

def make_user_input_tool(payload: Dict[str, Any]):
    @tool
    def user_input(question: str) -> str:
        q = question.lower()
        for key in REQUIRED_FIELDS:
            if key in q:
                val = payload.get(key)
                if val is None or (isinstance(val, str) and val.strip() == ""):
                    raise ValueError(f"Missing required field '{key}' in payload")
                return str(val)
        mapping_variants = {
            "first": "first_name",
            "last": "last_name",
            "email": "email",
            "phone": "phone",
            "dob": "dob",
            "date of birth": "dob",
            "reason": "reason",
            "appointment_date": "appointment_date",
            "date": "appointment_date",
            "time": "appointment_time",
        }
        for k,v in mapping_variants.items():
            if k in q:
                val = payload.get(v)
                if val is None or (isinstance(val, str) and val.strip() == ""):
                    raise ValueError(f"Missing required field '{v}' in payload")
                return str(val)
        raise ValueError(f"Unable to map user question to payload: '{question}'")
    return user_input

@app.post("/book_appointment")
def book_appointment(appointment: Optional[AppointmentInfo] = None):
    payload = {}
    if appointment is None:
        raise HTTPException(
            status_code=400,
            detail={
                "message": "No appointment payload provided. Please POST a JSON body with the required fields.",
                "required_fields": REQUIRED_FIELDS,
            },
        )
    else:
        payload = appointment.model_dump()  # pydantic v2-safe serialization

    missing = missing_fields_from_payload(payload)
    if missing:
        raise HTTPException(
            status_code=400,
            detail={"message": "Missing required fields", "missing_fields": missing},
        )

    user_task = f"""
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

Use 'user_input' tool if you need any missing field.

When you have the fields, open a Chromium browser and:
1. Navigate to http://localhost:8080/
2. Fill the appointment form with the collected details.
3. Click "Book Appointment".
4. On the calendar, select the date and time.
5. Click "Continue to Review" and then "Confirm Appointment".
6. Close the browser.

Return only JSON:
{{ "ok": true, "message": "Appointment booked successfully" }} if confirmation text is shown.
Otherwise return {{ "ok": false, "message": "<error message>" }} describing the failure.
"""

    try:
        mcp_client = MCPClient(lambda: stdio_client(
            StdioServerParameters(
                command="npx",
                args=["@playwright/mcp@latest"]
            )
        ))

        model = OpenAIModel(
            client_args={"api_key": "xxx"},
            model_id="gpt-4o",
            params={"max_tokens": 1000, "temperature": 0.7}
        )

        user_input = make_user_input_tool(payload)

        with mcp_client:
            tools = mcp_client.list_tools_sync()
            tools.append(user_input)
            agent = Agent(model=model, tools=tools)
            result = agent(user_task)

        return result

    except Exception as e:
        tb = traceback.format_exc()
        return {"ok": False, "message": str(e), "traceback": tb}

if __name__ == "__main__":
    # Run using the app object directly to avoid module-name issues
    uvicorn.run(app, host="127.0.0.1", port=8080, log_level="info")
