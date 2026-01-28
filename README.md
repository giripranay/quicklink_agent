# Quicklink Agent

An AI-powered agent framework for automating appointment scheduling and web interactions using the Strands agents library. I built this project as a proof of concept. Showcase capabilities of AI agent and AWS Strands agentic framework usage. 


Note: Readme File Created using Github Copilot.
## Overview

Quicklink Agent is a Python project that demonstrates the capabilities of building intelligent agents using the Strands framework. The project includes multiple implementations showing different approaches to agent-based automation:

- **Basic Agent**: Simple agent implementation with OpenAI models
- **Appointment Agent**: Browser-based agent for automated appointment scheduling
- **MCP Tool Usage**: Model Context Protocol (MCP) integration for advanced tool usage
- **Dynamic User Information**: Agents that handle dynamic user data
- **Interactive Sessions**: API and interactive appointment scheduling implementations

## Features

- **Strands Agents Framework**: Leverages the Strands library for building AI agents
- **OpenAI Integration**: Uses GPT-4o models for intelligent decision-making
- **Browser Automation**: Local Chromium browser control for web-based tasks
- **MCP Support**: Model Context Protocol integration for extended tool capabilities
- **FastAPI Backend**: RESTful API endpoints for agent interactions
- **Streamlit UI**: Interactive user interface for agent interactions

## Requirements

- Python >= 3.11
- Dependencies (see `pyproject.toml`):
  - `strands-agents[openai]>=1.19.0`
  - `strands-agents-tools[local-chromium-browser]>=0.2.17`
  - `fastapi>=0.124.2`
  - `google-genai>=1.56.0`
  - `openpyxl>=3.1.5`
  - `streamlit>=1.52.2`

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd quicklink_agent
```

2. Install dependencies:
```bash
pip install -e .
```

Or with optional dependencies:
```bash
pip install -e ".[openai]"
```

## Project Structure

```
quicklink_agent/
├── 1_agent.py                        # Basic agent implementation
├── 2_appiontment_agent.py            # Appointment scheduling agent with browser
├── 3_mcp_tool_usage.py               # MCP tool integration example
├── 4_dynamic_user_info.py            # Dynamic user information handling
├── 5_dynamic_agetic_interaction.py   # Advanced agent interactions
├── 6_interactive_appointment_agent.py # Interactive appointment agent
├── 7_interactive_api_session.py      # API-based agent sessions
├── main.py                           # Entry point
├── pyproject.toml                    # Project configuration
└── README.md                         # This file
```

## Usage

### 1. Basic Agent (`1_agent.py`)
Demonstrates a simple agent setup with OpenAI GPT-4o model:
```bash
python 1_agent.py
```

### 2. Appointment Agent with Browser (`2_appiontment_agent.py`)
Automates appointment scheduling through a web browser:
```bash
python 2_appiontment_agent.py
```

### 3. MCP Tool Usage (`3_mcp_tool_usage.py`)
Demonstrates integration with Model Context Protocol tools (e.g., Playwright):
```bash
python 3_mcp_tool_usage.py
```

### 4. Dynamic User Information (`4_dynamic_user_info.py`)
Shows how agents handle dynamic user data:
```bash
python 4_dynamic_user_info.py
```

### 5. Dynamic Agent Interaction (`5_dynamic_agetic_interaction.py`)
Demonstrates advanced agent interaction patterns:
```bash
python 5_dynamic_agetic_interaction.py
```

### 6. Interactive Appointment Agent (`6_interactive_appointment_agent.py`)
Interactive interface for appointment scheduling:
```bash
python 6_interactive_appointment_agent.py
```

### 7. Interactive API Session (`7_interactive_api_session.py`)
API-based agent interaction:
```bash
python 7_interactive_api_session.py
```

### Main Entry Point (`main.py`)
Run the main entry point:
```bash
python main.py
```

## Configuration

### Environment Variables
Before running the agents, ensure you have the following environment variables set:

- `OPENAI_API_KEY`: Your OpenAI API key for GPT-4o access
- `FASTAPI_HOST`: (Optional) FastAPI server host (default: localhost)
- `FASTAPI_PORT`: (Optional) FastAPI server port (default: 8000)

### API Keys
Update the API keys in the respective Python files:
- Replace `"api_key": "xxx"` with your actual OpenAI API key

## Development

### Running Tests
(Add test commands if applicable)

### Building
```bash
pip install build
python -m build
```

## API Endpoints (if using FastAPI)

The project includes FastAPI integration for creating REST endpoints. Refer to `7_interactive_api_session.py` for API endpoint definitions.

## UI (Streamlit)

The project includes Streamlit support for creating interactive web interfaces. Launch the Streamlit app with:
```bash
streamlit run <script_name>.py
```

## Common Use Cases

1. **Automated Appointment Booking**: Use the appointment agent to automatically schedule appointments on web forms
2. **Web Automation**: Leverage the browser tools for automating web-based workflows
3. **Dynamic Interactions**: Handle complex user data and preferences in agent decisions
4. **API Integration**: Build REST APIs around agent capabilities

## Troubleshooting

### Browser Launch Issues
- Ensure Chromium is installed or available
- Check that the browser tool has proper permissions

### API Key Issues
- Verify your OpenAI API key is correct and has valid permissions
- Check that your API key has GPT-4o model access

### Dependency Issues
- Ensure Python >= 3.11 is being used
- Try reinstalling dependencies: `pip install --upgrade --force-reinstall -e .`

## Contributing

1. Create a feature branch
2. Make your changes
3. Test thoroughly
4. Submit a pull request

## License

[Add license information here]

## Support

For issues, questions, or contributions, please refer to the project repository or contact the development team.

## Additional Resources

- [Strands Documentation](https://docs.strands.com)
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [Streamlit Documentation](https://docs.streamlit.io)
- [Model Context Protocol](https://modelcontextprotocol.io)

## Changelog

### Version 0.1.0
- Initial release
- Basic agent implementation
- Appointment scheduling capabilities
- Browser automation support
- MCP tool integration
- API and UI support
