import asyncio
from typing import Dict, Any, List, Optional
from anthropic import AsyncAnthropic
from pydantic import BaseModel, Field

from ..agents.base import BaseAgent, AgentMessage, AgentResponse


class CodeSnippet(BaseModel):
    """Represents a piece of code with metadata."""
    language: str
    code: str
    description: str = ""
    dependencies: List[str] = Field(default_factory=list)
    tests: Optional[str] = None


class DevelopmentAgent(BaseAgent):
    """An agent specialized in software development tasks."""
    
    def __init__(
        self,
        agent_id: str,
        name: str,
        description: str = "A software development agent",
        model: str = "claude-3-opus-20240229",
        temperature: float = 0.7,
        max_tokens: int = 4000,
    ):
        super().__init__(agent_id, name, description)
        self.client = AsyncAnthropic()
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
    
    async def process_message(self, message: AgentMessage) -> AgentResponse:
        """Process development-related messages."""
        try:
            task_type = message.content.get("task_type", "")
            
            if task_type == "generate_code":
                return await self._handle_generate_code(message)
            elif task_type == "explain_code":
                return await self._handle_explain_code(message)
            elif task_type == "debug_code":
                return await self._handle_debug_code(message)
            else:
                return AgentResponse(
                    success=False,
                    content={"error": f"Unknown task type: {task_type}"}
                )
                
        except Exception as e:
            return AgentResponse(
                success=False,
                content={"error": f"Error processing message: {str(e)}"}
            )
    
    async def _handle_generate_code(self, message: AgentMessage) -> AgentResponse:
        """Handle code generation requests."""
        requirements = message.content.get("requirements", "")
        language = message.content.get("language", "python")
        
        prompt = f"""You are a senior software engineer. Generate high-quality, production-ready code based on the following requirements:
        
        Requirements: {requirements}
        
        Language: {language}
        
        Please provide:
        1. A complete implementation
        2. Clear documentation
        3. Type hints (if applicable)
        4. Unit tests
        5. A brief explanation of the solution
        """
        
        response = await self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            messages=[{"role": "user", "content": prompt}]
        )
        
        # Parse the response and extract code snippets
        # This is a simplified example - in a real implementation, you'd want to parse the response
        # to extract code blocks, documentation, and tests separately
        
        code_snippet = CodeSnippet(
            language=language,
            code=response.content[0].text,
            description=f"Generated code for: {requirements}"
        )
        
        return AgentResponse(
            success=True,
            content={
                "code_snippets": [code_snippet.dict()],
                "explanation": "Code generated successfully"
            }
        )
    
    async def _handle_explain_code(self, message: AgentMessage) -> AgentResponse:
        """Handle code explanation requests."""
        code = message.content.get("code", "")
        
        prompt = f"""Please explain the following code in detail:
        
        {code}
        
        Provide:
        1. A high-level overview of what the code does
        2. A line-by-line explanation of the important parts
        3. Any potential issues or improvements
        """
        
        response = await self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            temperature=0.3,
            messages=[{"role": "user", "content": prompt}]
        )
        
        return AgentResponse(
            success=True,
            content={"explanation": response.content[0].text}
        )
    
    async def _handle_debug_code(self, message: AgentMessage) -> AgentResponse:
        """Handle code debugging requests."""
        code = message.content.get("code", "")
        error = message.content.get("error", "")
        
        prompt = f"""The following code is producing an error. Please help debug it.
        
        Code:
        {code}
        
        Error:
        {error}
        
        Please provide:
        1. The root cause of the error
        2. The fixed code
        3. An explanation of the fix
        """
        
        response = await self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            temperature=0.3,
            messages=[{"role": "user", "content": prompt}]
        )
        
        return AgentResponse(
            success=True,
            content={
                "explanation": response.content[0].text,
                "fixed_code": ""  # This would be parsed from the response in a real implementation
            }
        )
