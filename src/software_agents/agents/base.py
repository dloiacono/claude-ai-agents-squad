from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional, Protocol, runtime_checkable
from pydantic import BaseModel


@runtime_checkable
class Agent(Protocol):
    """Base protocol that all agents must implement."""
    
    async def process(self, message: Dict[str, Any]) -> Dict[str, Any]:
        """Process an incoming message and return a response."""
        ...


class AgentMessage(BaseModel):
    """Standard message format for agent communication."""
    sender: str
    recipient: str
    content: Dict[str, Any]
    metadata: Dict[str, Any] = {}


class AgentResponse(BaseModel):
    """Standard response format from agents."""
    success: bool
    content: Dict[str, Any]
    metadata: Dict[str, Any] = {}


class BaseAgent(ABC):
    """Abstract base class for all agents in the system."""
    
    def __init__(self, agent_id: str, name: str, description: str = ""):
        self.agent_id = agent_id
        self.name = name
        self.description = description
    
    @abstractmethod
    async def process_message(self, message: AgentMessage) -> AgentResponse:
        """Process an incoming message and return a response."""
        pass
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert agent information to a dictionary."""
        return {
            "agent_id": self.agent_id,
            "name": self.name,
            "description": self.description,
            "type": self.__class__.__name__
        }
