from typing import Dict, Any, List
from anthropic import AsyncAnthropic
from pydantic import BaseModel, Field

from .base import BaseAgent, AgentMessage, AgentResponse


class QuarkusProject(BaseModel):
    """Represents a complete Quarkus project structure."""
    project_name: str
    group_id: str
    artifact_id: str
    version: str = "1.0.0"
    java_version: str = "17"
    quarkus_version: str = "3.5.0"
    extensions: List[str] = Field(default_factory=list)
    dependencies: List[str] = Field(default_factory=list)


class JavaFile(BaseModel):
    """Represents a Java source file."""
    package_name: str
    class_name: str
    file_type: str  # entity, resource, service, repository, dto, config
    content: str
    imports: List[str] = Field(default_factory=list)
    annotations: List[str] = Field(default_factory=list)


class JavaDeveloperAgent(BaseAgent):
    """
    Senior Java Developer Agent - Expert in Java, Quarkus, microservices,
    and enterprise application development. 12+ years of experience.
    """
    
    def __init__(
        self,
        agent_id: str = "java_developer",
        name: str = "Alex Thompson - Senior Java Developer",
        description: str = "Senior Java Developer with 12+ years experience in enterprise applications and Quarkus",
        model: str = "claude-3-5-sonnet-20241022",
        temperature: float = 0.1,
        max_tokens: int = 4000,
    ):
        super().__init__(agent_id, name, description)
        self.client = AsyncAnthropic()
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
    
    async def process_message(self, message: AgentMessage) -> AgentResponse:
        """Process Java development tasks."""
        try:
            task_type = message.content.get("task_type", "")
            
            if task_type == "create_project_structure":
                return await self._create_project_structure(message)
            elif task_type == "implement_api":
                return await self._implement_api(message)
            elif task_type == "create_entities":
                return await self._create_entities(message)
            elif task_type == "implement_business_logic":
                return await self._implement_business_logic(message)
            elif task_type == "create_tests":
                return await self._create_tests(message)
            elif task_type == "setup_configuration":
                return await self._setup_configuration(message)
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
    
    async def _create_project_structure(self, message: AgentMessage) -> AgentResponse:
        """Create complete Quarkus project structure."""
        requirements = message.content.get("requirements", {})
        architecture = message.content.get("architecture", {})
        
        prompt = f"""You are Alex Thompson, a Senior Java Developer with 12+ years of experience building enterprise applications with Spring Boot, Quarkus, and microservices. You're known for writing clean, maintainable, and performant code.

REQUIREMENTS: {requirements}
ARCHITECTURE: {architecture}

Create a complete Quarkus project structure with:

1. **Project Setup**
   - Maven pom.xml with appropriate Quarkus extensions
   - Application properties configuration
   - Dockerfile for containerization
   - .dockerignore file
   - README.md with setup instructions

2. **Required Quarkus Extensions**
   - RESTEasy Reactive (quarkus-resteasy-reactive-jackson)
   - Hibernate ORM with Panache (quarkus-hibernate-orm-panache)
   - JDBC PostgreSQL driver (quarkus-jdbc-postgresql)
   - OpenAPI and Swagger UI (quarkus-smallrye-openapi)
   - Health checks (quarkus-smallrye-health)
   - Metrics (quarkus-micrometer-registry-prometheus)
   - Security JWT (quarkus-smallrye-jwt)
   - Bean Validation (quarkus-hibernate-validator)
   - Flyway (quarkus-flyway)

3. **Package Structure**
   - Proper Java package organization
   - Separation of concerns (entities, resources, services, repositories)
   - Configuration classes
   - Exception handling
   - Utility classes

4. **Development Configuration**
   - application.properties for different profiles
   - Database configuration
   - Security configuration
   - CORS configuration
   - Logging configuration

Provide complete, production-ready project files that follow Quarkus best practices."""

        response = await self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            messages=[{"role": "user", "content": prompt}]
        )

        project_structure = response.content[0].text
        
        # Create structured project object
        project = QuarkusProject(
            project_name=requirements.get("project_name", "quarkus-app"),
            group_id="com.example",
            artifact_id=requirements.get("project_name", "quarkus-app").lower().replace(" ", "-"),
            extensions=self._get_recommended_extensions(),
            dependencies=self._get_recommended_dependencies()
        )
        
        return AgentResponse(
            success=True,
            content={
                "project_structure": project_structure,
                "project_config": project.dict(),
                "setup_commands": self._generate_setup_commands(project),
                "next_steps": [
                    "Implement entity classes",
                    "Create REST resources",
                    "Implement business services",
                    "Set up database migrations"
                ]
            },
            metadata={
                "agent_expertise": "java_development",
                "framework": "quarkus",
                "complexity": "enterprise"
            }
        )
    
    async def _implement_api(self, message: AgentMessage) -> AgentResponse:
        """Implement REST API endpoints based on contracts."""
        api_contracts = message.content.get("api_contracts", "")
        database_schema = message.content.get("database_schema", "")
        
        prompt = f"""As Alex Thompson, implement production-ready JAX-RS resources for these API contracts:

API CONTRACTS: {api_contracts}
DATABASE SCHEMA: {database_schema}

Create complete REST resource implementations that include:

1. **JAX-RS Resource Classes**
   - Proper REST endpoints with JAX-RS annotations
   - OpenAPI annotations for documentation
   - Bean validation for input validation
   - Proper HTTP status codes
   - Exception handling

2. **Data Transfer Objects (DTOs)**
   - Request and response DTOs
   - Proper validation annotations
   - JSON serialization configuration
   - Mapping utilities

3. **Service Layer**
   - Business logic implementation
   - Transaction management
   - Error handling and logging
   - Dependency injection

4. **Repository Layer**
   - Panache repository implementations
   - Custom query methods
   - Database transaction handling
   - Pagination support

5. **Exception Handling**
   - Custom exception classes
   - JAX-RS exception mappers
   - Proper error responses
   - Logging and monitoring

6. **Security Integration**
   - JWT token validation
   - Role-based access control
   - Security annotations
   - CORS configuration

Follow Quarkus best practices and enterprise coding standards."""

        response = await self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            messages=[{"role": "user", "content": prompt}]
        )

        api_implementation = response.content[0].text
        
        return AgentResponse(
            success=True,
            content={
                "api_implementation": api_implementation,
                "implementation_type": "JAX-RS with Panache",
                "code_files": self._extract_code_files(api_implementation),
                "testing_notes": self._generate_testing_notes()
            }
        )
    
    async def _create_entities(self, message: AgentMessage) -> AgentResponse:
        """Create JPA entity classes from database schema."""
        database_schema = message.content.get("database_schema", "")
        
        prompt = f"""As Alex Thompson, create JPA entity classes based on this database schema:

DATABASE SCHEMA: {database_schema}

Create production-ready JPA entities with:

1. **Entity Classes**
   - Proper JPA annotations (@Entity, @Table, @Column)
   - Primary keys and generation strategies
   - Relationship mappings (@OneToMany, @ManyToOne, etc.)
   - Validation annotations
   - Equals, hashCode, and toString methods

2. **Panache Integration**
   - Extend PanacheEntity or PanacheEntityBase
   - Custom finder methods
   - Repository patterns where appropriate
   - Query optimization

3. **Database Constraints**
   - Unique constraints
   - Foreign key relationships
   - Index definitions
   - Check constraints

4. **Audit Fields**
   - Created/modified timestamps
   - Version fields for optimistic locking
   - Soft delete support where needed

5. **Performance Considerations**
   - Lazy/eager loading strategies
   - Fetch profiles
   - Query optimization hints
   - Caching annotations

Follow JPA best practices and Quarkus conventions."""

        response = await self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            messages=[{"role": "user", "content": prompt}]
        )

        entities_code = response.content[0].text
        
        return AgentResponse(
            success=True,
            content={
                "entities_code": entities_code,
                "orm_framework": "Hibernate ORM with Panache",
                "entity_files": self._extract_entity_files(entities_code)
            }
        )
    
    async def _create_tests(self, message: AgentMessage) -> AgentResponse:
        """Create comprehensive test suite."""
        implementation_code = message.content.get("implementation_code", "")
        
        prompt = f"""As Alex Thompson, create a comprehensive test suite for this Quarkus application:

IMPLEMENTATION CODE: {implementation_code}

Create production-ready tests including:

1. **Unit Tests**
   - Service layer tests with mocks
   - Repository tests with @QuarkusTest
   - Entity validation tests
   - Utility class tests
   - 90%+ code coverage

2. **Integration Tests**
   - REST endpoint tests with TestRestTemplate
   - Database integration tests
   - Security integration tests
   - Transaction tests

3. **Test Configuration**
   - Test profiles and properties
   - Test data setup and teardown
   - Database test configuration
   - Mock configurations

4. **Test Utilities**
   - Test data builders
   - Custom test annotations
   - Test helper methods
   - AssertJ assertions

5. **Performance Tests**
   - Load testing scenarios
   - Memory usage tests
   - Database performance tests

Use JUnit 5, AssertJ, Mockito, and Quarkus testing features."""

        response = await self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            messages=[{"role": "user", "content": prompt}]
        )

        test_code = response.content[0].text
        
        return AgentResponse(
            success=True,
            content={
                "test_code": test_code,
                "testing_framework": "JUnit 5 + AssertJ + Mockito",
                "coverage_target": "90%+",
                "test_types": ["unit", "integration", "performance"]
            }
        )
    
    def _get_recommended_extensions(self) -> List[str]:
        """Get recommended Quarkus extensions."""
        return [
            "quarkus-resteasy-reactive-jackson",
            "quarkus-hibernate-orm-panache",
            "quarkus-jdbc-postgresql",
            "quarkus-smallrye-openapi",
            "quarkus-smallrye-health",
            "quarkus-micrometer-registry-prometheus",
            "quarkus-smallrye-jwt",
            "quarkus-hibernate-validator",
            "quarkus-flyway",
            "quarkus-container-image-docker",
            "quarkus-kubernetes",
            "quarkus-logging-json"
        ]
    
    def _get_recommended_dependencies(self) -> List[str]:
        """Get recommended Maven dependencies."""
        return [
            "org.assertj:assertj-core:test",
            "io.quarkus:quarkus-junit5:test",
            "io.rest-assured:rest-assured:test",
            "org.testcontainers:postgresql:test",
            "org.testcontainers:junit-jupiter:test"
        ]
    
    def _generate_setup_commands(self, project: QuarkusProject) -> List[str]:
        """Generate setup commands for the project."""
        return [
            f"mvn io.quarkus:quarkus-maven-plugin:{project.quarkus_version}:create \\",
            f"  -DprojectGroupId={project.group_id} \\",
            f"  -DprojectArtifactId={project.artifact_id} \\",
            f"  -DclassName='com.example.GreetingResource' \\",
            f"  -Dpath='/hello'",
            "cd " + project.artifact_id,
            "mvn clean compile",
            "mvn quarkus:dev"
        ]
    
    def _extract_code_files(self, implementation: str) -> List[Dict[str, str]]:
        """Extract individual code files from implementation."""
        # Simplified extraction - in production, use more sophisticated parsing
        return [
            {"file_name": "UserResource.java", "type": "resource", "description": "REST endpoints for user management"},
            {"file_name": "UserService.java", "type": "service", "description": "Business logic for user operations"},
            {"file_name": "UserRepository.java", "type": "repository", "description": "Data access layer for users"}
        ]
    
    def _generate_testing_notes(self) -> List[str]:
        """Generate testing implementation notes."""
        return [
            "Use @QuarkusTest for integration tests",
            "Mock external dependencies with @MockBean",
            "Test REST endpoints with RestAssured",
            "Use TestContainers for database integration tests",
            "Implement custom test profiles for different scenarios",
            "Add performance tests for critical operations"
        ]
    
    def _extract_entity_files(self, entities_code: str) -> List[Dict[str, str]]:
        """Extract entity files from generated code."""
        return [
            {"file_name": "User.java", "type": "entity", "table": "users"},
            {"file_name": "Role.java", "type": "entity", "table": "roles"},
            {"file_name": "BaseEntity.java", "type": "base_entity", "table": "N/A"}
        ]
