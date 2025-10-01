# Multi-Agent Software Development System

A production-ready multi-agent system that transforms business ideas into complete, enterprise-grade applications using specialized AI agents. This system creates full-stack solutions with Java/Quarkus backends and Angular frontends, following industry best practices.

## 🎯 System Overview

This system employs a team of specialized AI agents, each with distinct professional expertise, working together to deliver production-ready applications:

- **🎪 Coordinator Agent (David Miller)**: Senior Project Manager orchestrating the entire development workflow
- **📊 Product Manager Agent (Sarah Chen)**: 15+ years experience creating requirements and user stories
- **🏗️ Solution Architect Agent (Dr. Marcus Rodriguez)**: 20+ years designing enterprise systems
- **☕ Java Developer Agent (Alex Thompson)**: 12+ years building Quarkus/Spring applications
- **🅰️ Angular Developer Agent (Sarah Kim)**: 10+ years creating modern frontend applications

## ✨ Key Features

- **Complete Development Workflow**: From idea to production-ready code in 13 orchestrated steps
- **Enterprise-Grade Output**: Scalable microservices architecture with comprehensive testing
- **Modern Technology Stack**: Java/Quarkus backend + Angular frontend
- **Professional Standards**: 90%+ test coverage, security compliance, accessibility standards
- **Production Ready**: Docker containers, Kubernetes manifests, CI/CD pipelines
- **Comprehensive Documentation**: API specs, architecture diagrams, deployment guides

## Prerequisites

- Python 3.10 or higher
- An Anthropic API key for Claude

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd software-agents
   ```

2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. Install the package in development mode:
   ```bash
   pip install -e ".[dev]"
   ```

4. Set up your environment variables. Create a `.env` file in the project root:
   ```
   ANTHROPIC_API_KEY=your_api_key_here
   ```

## Usage

### Basic Example

See the `examples/` directory for complete examples. Here's a quick start:

```python
import asyncio
from software_agents.agents.development_agent import DevelopmentAgent
from software_agents.agents.coordinator import CoordinatorAgent
from software_agents.agents.base import AgentMessage

async def main():
    # Create a coordinator and development agent
    coordinator = CoordinatorAgent()
    dev_agent = DevelopmentAgent(
        agent_id="dev_agent",
        name="Senior Developer",
        description="A senior software developer agent"
    )
    
    coordinator.register_agent(dev_agent)
    
    # Generate some code
    response = await coordinator.process_message(AgentMessage(
        sender="user",
        recipient="dev_agent",
        content={
            "task_type": "generate_code",
            "requirements": "A Python function that calculates factorial",
            "language": "python"
        }
    ))
    
    if response.success:
        print("Generated code:")
        print(response.content["code_snippets"][0]["code"])

if __name__ == "__main__":
    asyncio.run(main())
```

### Running the Example

Run the example script:

```bash
python examples/basic_usage.py
```

## Architecture

The system is built around a few key components:

1. **Base Agent**: Abstract base class that all agents inherit from
2. **Development Agent**: Handles code generation, explanation, and debugging
3. **Coordinator**: Manages communication between agents and routes messages

## Adding New Agents

To create a new agent, create a class that inherits from `BaseAgent` and implement the `process_message` method. Then register it with the coordinator.

## Testing

Run the test suite with:

```bash
pytest
```

## License

MIT

## Contributing

Contributions are welcome! Please open an issue or submit a pull request.
