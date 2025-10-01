from typing import Dict, Any, List
from anthropic import AsyncAnthropic
from pydantic import BaseModel, Field

from .base import BaseAgent, AgentMessage, AgentResponse


class SystemComponent(BaseModel):
    """Represents a system component in the architecture."""
    name: str
    type: str  # service, database, frontend, gateway, etc.
    description: str
    technology: str
    dependencies: List[str] = Field(default_factory=list)
    apis: List[str] = Field(default_factory=list)


class ArchitecturalDecision(BaseModel):
    """Represents an architectural decision with rationale."""
    decision: str
    rationale: str
    alternatives: List[str] = Field(default_factory=list)
    trade_offs: str = ""
    impact: str = "medium"  # low, medium, high


class SystemArchitecture(BaseModel):
    """Complete system architecture specification."""
    architecture_style: str
    components: List[SystemComponent] = Field(default_factory=list)
    data_flow: List[str] = Field(default_factory=list)
    security_considerations: List[str] = Field(default_factory=list)
    scalability_plan: List[str] = Field(default_factory=list)
    deployment_strategy: str = ""
    architectural_decisions: List[ArchitecturalDecision] = Field(default_factory=list)


class ArchitectAgent(BaseAgent):
    """
    Senior Solution Architect Agent - Expert in system design, architecture patterns,
    and technology selection. 20+ years experience in enterprise architecture.
    """
    
    def __init__(
        self,
        agent_id: str = "solution_architect",
        name: str = "Dr. Marcus Rodriguez - Principal Architect",
        description: str = "Principal Solution Architect with 20+ years experience in enterprise systems and microservices",
        model: str = "claude-3-5-sonnet-20241022",
        temperature: float = 0.2,
        max_tokens: int = 4000,
    ):
        super().__init__(agent_id, name, description)
        self.client = AsyncAnthropic()
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
    
    async def process_message(self, message: AgentMessage) -> AgentResponse:
        """Process architecture design tasks."""
        try:
            task_type = message.content.get("task_type", "")
            
            if task_type == "design_architecture":
                return await self._design_architecture(message)
            elif task_type == "create_api_contracts":
                return await self._create_api_contracts(message)
            elif task_type == "design_database_schema":
                return await self._design_database_schema(message)
            elif task_type == "security_analysis":
                return await self._security_analysis(message)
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
    
    async def _design_architecture(self, message: AgentMessage) -> AgentResponse:
        """Design comprehensive system architecture."""
        requirements = message.content.get("requirements", {})
        user_stories = message.content.get("user_stories", [])
        
        prompt = f"""You are Dr. Marcus Rodriguez, a Principal Solution Architect with 20+ years of experience designing enterprise systems at companies like Netflix, Amazon, and Microsoft. You're known for creating scalable, maintainable architectures.

REQUIREMENTS: {requirements}
USER STORIES: {user_stories}

TECHNOLOGY STACK CONSTRAINTS:
- Backend: Java with Quarkus framework
- Frontend: Angular
- Architecture: Microservices preferred
- Deployment: Cloud-native (containerized)

As an expert architect, design a comprehensive system architecture that includes:

1. **Architecture Overview**
   - High-level architecture diagram (describe in text/ASCII)
   - Architecture style (microservices, layered, event-driven, etc.)
   - Key architectural patterns used
   - Technology stack rationale

2. **System Components**
   - Detailed breakdown of all services/components
   - Component responsibilities and boundaries
   - Inter-service communication patterns
   - Data persistence strategy

3. **API Design**
   - RESTful API structure
   - Service contracts and interfaces
   - API versioning strategy
   - Authentication/authorization approach

4. **Data Architecture**
   - Database design approach
   - Data modeling strategy
   - Caching strategy
   - Data consistency patterns

5. **Non-Functional Requirements**
   - Scalability considerations
   - Performance requirements
   - Security architecture
   - Monitoring and observability
   - Disaster recovery plan

6. **Quarkus-Specific Considerations**
   - Native compilation strategy
   - Extension recommendations
   - Configuration management
   - Development/production profiles

7. **Angular Frontend Architecture**
   - Component architecture
   - State management approach
   - Routing strategy
   - Build and deployment process

8. **DevOps & Deployment**
   - CI/CD pipeline design
   - Container strategy
   - Environment management
   - Infrastructure as code approach

Provide detailed architectural decisions with rationale for each choice."""

        response = await self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            messages=[{"role": "user", "content": prompt}]
        )

        architecture_text = response.content[0].text
        
        # Create structured architecture object
        architecture = SystemArchitecture(
            architecture_style="Microservices with Event-Driven Architecture",
            components=self._extract_components(architecture_text),
            data_flow=self._extract_data_flow(architecture_text),
            security_considerations=self._extract_security_considerations(),
            scalability_plan=self._extract_scalability_plan(),
            deployment_strategy="Cloud-native with Kubernetes",
            architectural_decisions=self._extract_architectural_decisions(architecture_text)
        )
        
        return AgentResponse(
            success=True,
            content={
                "architecture_document": architecture_text,
                "architecture": architecture.dict(),
                "next_steps": [
                    "Define detailed API contracts",
                    "Design database schemas",
                    "Create deployment manifests",
                    "Set up development environment"
                ]
            },
            metadata={
                "agent_expertise": "solution_architecture",
                "architecture_complexity": "enterprise_grade"
            }
        )
    
    async def _create_api_contracts(self, message: AgentMessage) -> AgentResponse:
        """Create detailed API contracts using OpenAPI specification."""
        architecture = message.content.get("architecture", {})
        
        prompt = f"""As Dr. Marcus Rodriguez, create comprehensive OpenAPI 3.0 specifications for the system architecture.

ARCHITECTURE: {architecture}

Create detailed API contracts that include:

1. **OpenAPI Specifications**
   - Complete OpenAPI 3.0 YAML definitions
   - All endpoints with proper HTTP methods
   - Request/response schemas
   - Error response definitions
   - Authentication schemes

2. **API Design Principles**
   - RESTful design patterns
   - Resource naming conventions
   - HTTP status code usage
   - Pagination strategies
   - Versioning approach

3. **Quarkus Integration**
   - JAX-RS annotations
   - Bean validation
   - Exception mappers
   - CORS configuration
   - Health check endpoints

4. **Security Specifications**
   - JWT token structure
   - OAuth2/OIDC integration
   - Rate limiting definitions
   - Input validation rules

Provide production-ready API contracts that developers can implement directly."""

        response = await self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            messages=[{"role": "user", "content": prompt}]
        )

        api_contracts = response.content[0].text
        
        return AgentResponse(
            success=True,
            content={
                "api_contracts": api_contracts,
                "contract_format": "OpenAPI 3.0",
                "implementation_notes": self._generate_implementation_notes()
            }
        )
    
    async def _design_database_schema(self, message: AgentMessage) -> AgentResponse:
        """Design comprehensive database schema."""
        requirements = message.content.get("requirements", {})
        architecture = message.content.get("architecture", {})
        
        prompt = f"""As Dr. Marcus Rodriguez, design a comprehensive database schema for this system.

REQUIREMENTS: {requirements}
ARCHITECTURE: {architecture}

Design database schemas considering:

1. **Data Modeling**
   - Entity relationship design
   - Normalization vs. denormalization decisions
   - Data integrity constraints
   - Indexing strategy

2. **Multi-Service Data Strategy**
   - Database per service pattern
   - Shared data considerations
   - Event sourcing where appropriate
   - CQRS pattern implementation

3. **Schema Design**
   - Complete DDL scripts
   - Migration scripts
   - Seed data definitions
   - Database constraints

4. **Performance Considerations**
   - Query optimization
   - Caching strategy
   - Connection pooling
   - Read replicas strategy

5. **Quarkus Integration**
   - Hibernate ORM configuration
   - Panache repository patterns
   - Database migration with Flyway
   - Connection configuration

Provide production-ready database schemas with migration scripts."""

        response = await self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            messages=[{"role": "user", "content": prompt}]
        )

        schema_design = response.content[0].text
        
        return AgentResponse(
            success=True,
            content={
                "database_schema": schema_design,
                "migration_strategy": "Flyway-based versioned migrations",
                "orm_approach": "Hibernate with Panache"
            }
        )
    
    def _extract_components(self, architecture_text: str) -> List[SystemComponent]:
        """Extract system components from architecture description."""
        # Simplified extraction - in production, use more sophisticated parsing
        components = [
            SystemComponent(
                name="User Service",
                type="microservice",
                description="Handles user authentication and profile management",
                technology="Quarkus",
                apis=["GET /users", "POST /users", "PUT /users/{id}"]
            ),
            SystemComponent(
                name="API Gateway",
                type="gateway",
                description="Routes requests and handles cross-cutting concerns",
                technology="Quarkus + RESTEasy",
                dependencies=["User Service"]
            ),
            SystemComponent(
                name="Angular Frontend",
                type="frontend",
                description="Single-page application with responsive design",
                technology="Angular 17+",
                dependencies=["API Gateway"]
            )
        ]
        return components
    
    def _extract_data_flow(self, architecture_text: str) -> List[str]:
        """Extract data flow patterns from architecture."""
        return [
            "User request → API Gateway → Microservice",
            "Service → Database → Cache",
            "Service → Event Bus → Other Services",
            "Frontend → API Gateway → Backend Services"
        ]
    
    def _extract_security_considerations(self) -> List[str]:
        """Define security considerations for the architecture."""
        return [
            "JWT-based authentication",
            "OAuth2/OIDC integration",
            "API rate limiting",
            "Input validation and sanitization",
            "HTTPS/TLS encryption",
            "SQL injection prevention",
            "XSS protection",
            "CORS configuration"
        ]
    
    def _extract_scalability_plan(self) -> List[str]:
        """Define scalability strategies."""
        return [
            "Horizontal service scaling",
            "Database read replicas",
            "CDN for static assets",
            "Caching layers (Redis/Hazelcast)",
            "Load balancing",
            "Auto-scaling based on metrics"
        ]
    
    def _extract_architectural_decisions(self, architecture_text: str) -> List[ArchitecturalDecision]:
        """Extract key architectural decisions."""
        return [
            ArchitecturalDecision(
                decision="Use Quarkus for microservices",
                rationale="Fast startup time, low memory footprint, native compilation support",
                alternatives=["Spring Boot", "Micronaut"],
                trade_offs="Smaller ecosystem compared to Spring",
                impact="high"
            ),
            ArchitecturalDecision(
                decision="Microservices architecture",
                rationale="Enables independent scaling, deployment, and technology choices",
                alternatives=["Monolithic", "Modular monolith"],
                trade_offs="Increased complexity in service coordination",
                impact="high"
            )
        ]
    
    def _generate_implementation_notes(self) -> List[str]:
        """Generate implementation notes for API contracts."""
        return [
            "Use JAX-RS annotations for endpoint definitions",
            "Implement OpenAPI annotations for documentation",
            "Use Bean Validation for input validation",
            "Implement proper exception handling with mappers",
            "Add comprehensive logging and metrics",
            "Include health check and readiness probes"
        ]
