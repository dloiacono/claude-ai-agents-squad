import pytest
import asyncio
from unittest.mock import AsyncMock, MagicMock

from software_agents.agents.base import AgentMessage, AgentResponse, BaseAgent
from software_agents.agents.development_agent import DevelopmentAgent, CodeSnippet
from software_agents.agents.coordinator import CoordinatorAgent


class TestDevelopmentAgent:
    @pytest.fixture
    def dev_agent(self):
        return DevelopmentAgent(
            agent_id="test_dev_agent",
            name="Test Developer",
            description="A test development agent"
        )
    
    @pytest.fixture
    def mock_anthropic(self, monkeypatch):
        mock_client = AsyncMock()
        mock_response = MagicMock()
        mock_response.content = [MagicMock(text="mock response")]
        mock_client.messages.create.return_value = mock_response
        
        monkeypatch.setattr("anthropic.AsyncAnthropic", MagicMock(return_value=mock_client))
        return mock_client
    
    @pytest.mark.asyncio
    async def test_process_message_generate_code(self, dev_agent, mock_anthropic):
        message = AgentMessage(
            sender="test_sender",
            recipient="test_dev_agent",
            content={
                "task_type": "generate_code",
                "requirements": "test requirements",
                "language": "python"
            }
        )
        
        response = await dev_agent.process_message(message)
        
        assert response.success is True
        assert "code_snippets" in response.content
        assert len(response.content["code_snippets"]) > 0
        assert "explanation" in response.content
        
        # Verify the API was called with the right parameters
        mock_anthropic.messages.create.assert_called_once()
        _, kwargs = mock_anthropic.messages.create.call_args
        assert kwargs["model"] == "claude-3-opus-20240229"
        assert "test requirements" in kwargs["messages"][0]["content"]
    
    @pytest.mark.asyncio
    async def test_process_message_unknown_task(self, dev_agent):
        message = AgentMessage(
            sender="test_sender",
            recipient="test_dev_agent",
            content={"task_type": "unknown_task"}
        )
        
        response = await dev_agent.process_message(message)
        
        assert response.success is False
        assert "Unknown task type" in response.content["error"]


class TestCoordinatorAgent:
    @pytest.fixture
    def coordinator(self):
        return CoordinatorAgent()
    
    @pytest.fixture
    def mock_agent(self):
        agent = MagicMock(spec=BaseAgent)
        agent.agent_id = "test_agent"
        agent.name = "Test Agent"
        agent.description = "A test agent"
        agent.process_message.return_value = AgentResponse(
            success=True,
            content={"message": "test response"}
        )
        return agent
    
    @pytest.mark.asyncio
    async def test_register_agent(self, coordinator, mock_agent):
        coordinator.register_agent(mock_agent)
        
        assert len(coordinator.agents) == 1
        assert "test_agent" in coordinator.agents
        assert coordinator.agents["test_agent"] == mock_agent
    
    @pytest.mark.asyncio
    async def test_process_message_routing(self, coordinator, mock_agent):
        coordinator.register_agent(mock_agent)
        
        message = AgentMessage(
            sender="test_sender",
            recipient="test_agent",
            content={"test": "test"}
        )
        
        response = await coordinator.process_message(message)
        
        assert response.success is True
        mock_agent.process_message.assert_called_once()
        
        # Verify the message was passed correctly
        called_message = mock_agent.process_message.call_args[0][0]
        assert called_message.sender == "test_sender"
        assert called_message.recipient == "test_agent"
    
    @pytest.mark.asyncio
    async def test_process_message_unknown_agent(self, coordinator):
        message = AgentMessage(
            sender="test_sender",
            recipient="nonexistent_agent",
            content={"test": "test"}
        )
        
        response = await coordinator.process_message(message)
        
        assert response.success is False
        assert "No agent found" in response.content["error"]
    
    @pytest.mark.asyncio
    async def test_broadcast_message(self, coordinator, mock_agent):
        coordinator.register_agent(mock_agent)
        
        message = AgentMessage(
            sender="test_sender",
            recipient="all",
            content={"test": "broadcast"}
        )
        
        response = await coordinator.process_message(message)
        
        assert response.success is True
        assert "responses" in response.content
        assert "test_agent" in response.content["responses"]
        assert response.content["responses"]["test_agent"]["success"] is True
