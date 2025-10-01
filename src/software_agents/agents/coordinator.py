from typing import Dict, Any, List, Optional, cast
from anthropic import AsyncAnthropic
from pydantic import BaseModel, Field

from .base import BaseAgent, Agent, AgentMessage, AgentResponse


class WorkflowStep(BaseModel):
    """Represents a step in the development workflow."""
    step_id: str
    agent_id: str
    task_type: str
    description: str
    dependencies: List[str] = Field(default_factory=list)
    inputs: Dict[str, Any] = Field(default_factory=dict)
    outputs: Dict[str, Any] = Field(default_factory=dict)
    status: str = "pending"  # pending, in_progress, completed, failed
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    error_message: Optional[str] = None


class DevelopmentWorkflow(BaseModel):
    """Represents the complete development workflow."""
    workflow_id: str
    project_name: str
    idea: str
    steps: List[WorkflowStep] = Field(default_factory=list)
    current_step: int = 0
    status: str = "initialized"  # initialized, in_progress, completed, failed
    artifacts: Dict[str, Any] = Field(default_factory=dict)


class CoordinatorAgent(BaseAgent):
    """Senior Project Manager and Coordinator - Orchestrates the entire development process."""
    
    def __init__(
        self,
        agent_id: str = "coordinator",
        name: str = "David Miller - Senior Project Manager",
        description: str = "Senior Project Manager with 15+ years orchestrating enterprise software development",
        model: str = "claude-3-5-sonnet-20241022",
        temperature: float = 0.3,
        max_tokens: int = 4000,
    ):
        super().__init__(agent_id, name, description)
        self.agents: Dict[str, Agent] = {}
        self.workflows: Dict[str, DevelopmentWorkflow] = {}
        self.client = AsyncAnthropic()
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
    
    def register_agent(self, agent: Agent) -> None:
        """Register a new agent with the coordinator."""
        if not isinstance(agent, BaseAgent):
            raise ValueError("Agent must be an instance of BaseAgent")
        
        base_agent = cast(BaseAgent, agent)
        self.agents[base_agent.agent_id] = agent
    
    async def process_message(self, message: AgentMessage) -> AgentResponse:
        """Process coordination tasks and manage development workflows."""
        try:
            task_type = message.content.get("task_type", "")
            
            if task_type == "start_development":
                return await self._start_development_workflow(message)
            elif task_type == "execute_workflow":
                return await self._execute_workflow(message)
            elif task_type == "get_workflow_status":
                return await self._get_workflow_status(message)
                return await self._route_message_to_agent(message)
            else:
                # Default routing behavior
                return await self._route_message_to_agent(message)
                
        except Exception as e:
            return AgentResponse(
                success=False,
                content={"error": f"Error processing message: {str(e)}"}
            )  
    async def _start_development_workflow(self, message: AgentMessage) -> AgentResponse:
        """Start a complete development workflow from an idea."""
        idea = message.content.get("idea", "")
        project_name = message.content.get("project_name", "new-project")
        
        # Create development workflow
        workflow = DevelopmentWorkflow(
            workflow_id=f"workflow_{len(self.workflows) + 1}",
            project_name=project_name,
            idea=idea,
            steps=self._create_development_steps()
        )
        
        self.workflows[workflow.workflow_id] = workflow
        
        return AgentResponse(
            success=True,
            content={
                "workflow_id": workflow.workflow_id,
                "workflow": workflow.dict(),
                "message": "Development workflow created successfully",
                "next_action": "Execute workflow to start development process"
            }
        )
    
    async def _execute_workflow(self, message: AgentMessage) -> AgentResponse:
        """Execute the development workflow step by step."""
        workflow_id = message.content.get("workflow_id", "")
        
        if workflow_id not in self.workflows:
            return AgentResponse(
                success=False,
                content={"error": f"Workflow {workflow_id} not found"}
            )
        
        workflow = self.workflows[workflow_id]
        workflow.status = "in_progress"
        
        # Execute each step in sequence
        results = {}
        
        for i, step in enumerate(workflow.steps):
            if step.status != "pending":
                continue
                
            # Check if dependencies are met
            if not self._check_dependencies(step, workflow):
                continue
            
            step.status = "in_progress"
            workflow.current_step = i
            
            # Execute the step
            step_result = await self._execute_workflow_step(step, workflow)
            
            if step_result.success:
                step.status = "completed"
                step.outputs = step_result.content
                workflow.artifacts[step.step_id] = step_result.content
                results[step.step_id] = step_result.content
            else:
                step.status = "failed"
                step.error_message = step_result.content.get("error", "Unknown error")
                workflow.status = "failed"
                break
        
        # Check if workflow is complete
        if all(step.status == "completed" for step in workflow.steps):
            workflow.status = "completed"
        
        return AgentResponse(
            success=workflow.status != "failed",
            content={
                "workflow_status": workflow.status,
                "completed_steps": len([s for s in workflow.steps if s.status == "completed"]),
                "total_steps": len(workflow.steps),
                "results": results,
                "artifacts": workflow.artifacts
            }
        )
    
    async def _execute_workflow_step(self, step: WorkflowStep, workflow: DevelopmentWorkflow) -> AgentResponse:
        """Execute a single workflow step."""
        if step.agent_id not in self.agents:
            return AgentResponse(
                success=False,
                content={"error": f"Agent {step.agent_id} not found"}
            )
        
        # Prepare inputs for the step
        step_inputs = step.inputs.copy()
        step_inputs.update({
            "task_type": step.task_type,
            "workflow_id": workflow.workflow_id,
            "project_name": workflow.project_name,
            "idea": workflow.idea
        })
        
        # Add artifacts from previous steps
        for dep_step_id in step.dependencies:
            if dep_step_id in workflow.artifacts:
                step_inputs[dep_step_id] = workflow.artifacts[dep_step_id]
        
        # Create message for the agent
        agent_message = AgentMessage(
            sender="coordinator",
            recipient=step.agent_id,
            content=step_inputs
        )
        
        # Execute the step
        agent = self.agents[step.agent_id]
        return await agent.process_message(agent_message)
    
    def _create_development_steps(self) -> List[WorkflowStep]:
        """Create the standard development workflow steps."""
        return [
            # Step 1: Product Analysis
            WorkflowStep(
                step_id="product_analysis",
                agent_id="product_manager",
                task_type="analyze_idea",
                description="Analyze business idea and create product requirements"
            ),
            
            # Step 2: Create User Stories
            WorkflowStep(
                step_id="user_stories",
                agent_id="product_manager",
                task_type="create_user_stories",
                description="Create detailed user stories from requirements",
                dependencies=["product_analysis"]
            ),
            
            # Step 3: System Architecture Design
            WorkflowStep(
                step_id="system_architecture",
                agent_id="solution_architect",
                task_type="design_architecture",
                description="Design comprehensive system architecture",
                dependencies=["product_analysis", "user_stories"]
            ),
            
            # Step 4: API Contract Design
            WorkflowStep(
                step_id="api_contracts",
                agent_id="solution_architect",
                task_type="create_api_contracts",
                description="Create detailed API contracts",
                dependencies=["system_architecture"]
            ),
            
            # Step 5: Database Schema Design
            WorkflowStep(
                step_id="database_schema",
                agent_id="solution_architect",
                task_type="design_database_schema",
                description="Design database schemas",
                dependencies=["system_architecture"]
            ),
            
            # Step 6: Backend Project Setup
            WorkflowStep(
                step_id="backend_project",
                agent_id="java_developer",
                task_type="create_project_structure",
                description="Create Quarkus project structure",
                dependencies=["system_architecture"]
            ),
            
            # Step 7: Backend Entity Implementation
            WorkflowStep(
                step_id="backend_entities",
                agent_id="java_developer",
                task_type="create_entities",
                description="Implement JPA entities",
                dependencies=["database_schema", "backend_project"]
            ),
            
            # Step 8: Backend API Implementation
            WorkflowStep(
                step_id="backend_api",
                agent_id="java_developer",
                task_type="implement_api",
                description="Implement REST API endpoints",
                dependencies=["api_contracts", "backend_entities"]
            ),
            
            # Step 9: Frontend Project Setup
            WorkflowStep(
                step_id="frontend_project",
                agent_id="angular_developer",
                task_type="create_project_structure",
                description="Create Angular project structure",
                dependencies=["api_contracts"]
            ),
            
            # Step 10: Frontend Components
            WorkflowStep(
                step_id="frontend_components",
                agent_id="angular_developer",
                task_type="implement_components",
                description="Implement Angular components",
                dependencies=["user_stories", "frontend_project"]
            ),
            
            # Step 11: Frontend Services
            WorkflowStep(
                step_id="frontend_services",
                agent_id="angular_developer",
                task_type="create_services",
                description="Create Angular services for API integration",
                dependencies=["api_contracts", "frontend_project"]
            ),
            
            # Step 12: Backend Tests
            WorkflowStep(
                step_id="backend_tests",
                agent_id="java_developer",
                task_type="create_tests",
                description="Create comprehensive backend tests",
                dependencies=["backend_api"]
            ),
            
            # Step 13: Frontend Tests
            WorkflowStep(
                step_id="frontend_tests",
                agent_id="angular_developer",
                task_type="create_tests",
                description="Create comprehensive frontend tests",
                dependencies=["frontend_components", "frontend_services"]
            )
        ]
    
    def _check_dependencies(self, step: WorkflowStep, workflow: DevelopmentWorkflow) -> bool:
        """Check if all dependencies for a step are completed."""
        for dep_step_id in step.dependencies:
            dep_step = next((s for s in workflow.steps if s.step_id == dep_step_id), None)
            if not dep_step or dep_step.status != "completed":
                return False
        return True
    
    async def _route_message_to_agent(self, message: AgentMessage) -> AgentResponse:
        """Route a message to a specific agent."""
        if message.recipient not in self.agents:
            return AgentResponse(
                success=False,
                content={"error": f"No agent found with ID: {message.recipient}"}
            )
        
        agent = self.agents[message.recipient]
        return await agent.process_message(message)
    
    async def _get_workflow_status(self, message: AgentMessage) -> AgentResponse:
        """Get the status of a workflow."""
        workflow_id = message.content.get("workflow_id", "")
        
        if workflow_id not in self.workflows:
            return AgentResponse(
                success=False,
                content={"error": f"Workflow {workflow_id} not found"}
            )
        
        workflow = self.workflows[workflow_id]
        
        return AgentResponse(
            success=True,
            content={
                "workflow": workflow.dict(),
                "progress": {
                    "completed_steps": len([s for s in workflow.steps if s.status == "completed"]),
                    "total_steps": len(workflow.steps),
                    "current_step": workflow.current_step,
                    "status": workflow.status
                }
            }
        )
    
    def get_agent_info(self) -> List[Dict[str, Any]]:
        """Get information about all registered agents."""
        agent_info = []
        
        for agent_id, agent in self.agents.items():
            if isinstance(agent, BaseAgent):
                agent_info.append(agent.to_dict())
            else:
                agent_info.append({
                    "agent_id": agent_id,
                    "type": agent.__class__.__name__,
                    "description": "[External agent]"
                })
        
        return agent_info
    
    def get_workflow_summary(self, workflow_id: str) -> Dict[str, Any]:
        """Get a summary of a workflow."""
        if workflow_id not in self.workflows:
            return {"error": f"Workflow {workflow_id} not found"}
        
        workflow = self.workflows[workflow_id]
        
        return {
            "workflow_id": workflow.workflow_id,
            "project_name": workflow.project_name,
            "status": workflow.status,
            "progress": {
                "completed": len([s for s in workflow.steps if s.status == "completed"]),
                "in_progress": len([s for s in workflow.steps if s.status == "in_progress"]),
                "pending": len([s for s in workflow.steps if s.status == "pending"]),
                "failed": len([s for s in workflow.steps if s.status == "failed"]),
                "total": len(workflow.steps)
            },
            "current_step": workflow.current_step,
            "artifacts_count": len(workflow.artifacts)
        }
