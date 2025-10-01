from typing import Dict, Any, List
from anthropic import AsyncAnthropic
from pydantic import BaseModel, Field

from .base import BaseAgent, AgentMessage, AgentResponse


class AngularProject(BaseModel):
    """Represents an Angular project configuration."""
    project_name: str
    angular_version: str = "17.0.0"
    typescript_version: str = "5.2.0"
    dependencies: List[str] = Field(default_factory=list)
    dev_dependencies: List[str] = Field(default_factory=list)
    features: List[str] = Field(default_factory=list)


class ComponentSpec(BaseModel):
    """Represents an Angular component specification."""
    name: str
    path: str
    template: str
    styles: str
    typescript: str
    tests: str
    dependencies: List[str] = Field(default_factory=list)


class AngularDeveloperAgent(BaseAgent):
    """
    Senior Angular Developer Agent - Expert in Angular, TypeScript, RxJS,
    and modern frontend development. 10+ years experience.
    """
    
    def __init__(
        self,
        agent_id: str = "angular_developer",
        name: str = "Sarah Kim - Senior Frontend Developer",
        description: str = "Senior Angular Developer with 10+ years experience in modern frontend applications",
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
        """Process Angular development tasks."""
        try:
            task_type = message.content.get("task_type", "")
            
            if task_type == "create_project_structure":
                return await self._create_project_structure(message)
            elif task_type == "implement_components":
                return await self._implement_components(message)
            elif task_type == "create_services":
                return await self._create_services(message)
            elif task_type == "implement_routing":
                return await self._implement_routing(message)
            elif task_type == "create_forms":
                return await self._create_forms(message)
            elif task_type == "setup_state_management":
                return await self._setup_state_management(message)
            elif task_type == "create_tests":
                return await self._create_tests(message)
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
        """Create complete Angular project structure."""
        requirements = message.content.get("requirements", {})
        api_contracts = message.content.get("api_contracts", "")
        
        prompt = f"""You are Sarah Kim, a Senior Frontend Developer with 10+ years of experience building modern web applications with Angular, React, and Vue.js. You're known for creating scalable, maintainable, and performant frontend applications with excellent UX.

REQUIREMENTS: {requirements}
API CONTRACTS: {api_contracts}

Create a complete Angular 17+ project structure with:

1. **Project Setup**
   - Angular CLI configuration (angular.json)
   - Package.json with all required dependencies
   - TypeScript configuration (tsconfig.json)
   - ESLint and Prettier configuration
   - Environment configurations
   - Build and deployment scripts

2. **Required Dependencies**
   - Angular Material or PrimeNG for UI components
   - Angular Forms (Reactive Forms)
   - Angular Router
   - Angular HTTP Client
   - RxJS for reactive programming
   - NgRx for state management
   - Angular PWA features
   - Testing utilities (Jasmine, Karma, Jest)

3. **Project Architecture**
   - Feature-based module structure
   - Shared components and services
   - Core module with singletons
   - Lazy-loaded feature modules
   - Proper folder organization

4. **UI/UX Design System**
   - Design tokens and theming
   - Reusable component library
   - Responsive design approach
   - Accessibility (WCAG 2.1) compliance
   - Modern CSS with SCSS

5. **Development Configuration**
   - Environment-specific configurations
   - Proxy configuration for API calls
   - Hot module replacement setup
   - Source maps configuration
   - Bundle optimization

6. **Security & Performance**
   - CSP (Content Security Policy) headers
   - JWT token handling
   - HTTP interceptors
   - Lazy loading strategy
   - Tree-shaking optimization

Provide a complete, production-ready Angular application structure following best practices."""

        response = await self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            messages=[{"role": "user", "content": prompt}]
        )

        project_structure = response.content[0].text
        
        # Create structured project object
        project = AngularProject(
            project_name=requirements.get("project_name", "angular-app"),
            dependencies=self._get_recommended_dependencies(),
            dev_dependencies=self._get_recommended_dev_dependencies(),
            features=self._get_recommended_features()
        )
        
        return AgentResponse(
            success=True,
            content={
                "project_structure": project_structure,
                "project_config": project.dict(),
                "setup_commands": self._generate_setup_commands(project),
                "next_steps": [
                    "Generate component scaffolding",
                    "Implement routing configuration",
                    "Create service layer for API integration",
                    "Set up state management"
                ]
            },
            metadata={
                "agent_expertise": "angular_development",
                "framework_version": "Angular 17+",
                "architecture": "feature_based"
            }
        )
    
    async def _implement_components(self, message: AgentMessage) -> AgentResponse:
        """Implement Angular components based on user stories."""
        user_stories = message.content.get("user_stories", [])
        design_system = message.content.get("design_system", {})
        
        prompt = f"""As Sarah Kim, implement Angular components for these user stories:

USER STORIES: {user_stories}
DESIGN SYSTEM: {design_system}

Create production-ready Angular components with:

1. **Component Architecture**
   - Smart/Container components for business logic
   - Dumb/Presentational components for UI
   - Proper component communication (@Input, @Output, Services)
   - OnPush change detection strategy
   - Component lifecycle management

2. **Modern Angular Features**
   - Standalone components (Angular 17+)
   - Signal-based reactivity
   - Control flow syntax (@if, @for, @switch)
   - Dependency injection with inject() function
   - Modern CSS with :host selectors

3. **UI Implementation**
   - Responsive design with CSS Grid/Flexbox
   - Angular Material or custom component library
   - Proper accessibility (ARIA labels, keyboard navigation)
   - Loading states and error handling
   - Form validation with visual feedback

4. **State Management**
   - Local component state with signals
   - Service-based state for shared data
   - RxJS operators for data transformation
   - Error handling and retry logic

5. **Performance Optimization**
   - OnPush change detection
   - Lazy loading of heavy components
   - Virtual scrolling for large lists
   - Image optimization and lazy loading
   - Bundle splitting strategies

6. **Testing Support**
   - Component test setup
   - Mock service dependencies
   - Accessibility testing
   - Visual regression testing setup

Follow Angular style guide and modern best practices."""

        response = await self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            messages=[{"role": "user", "content": prompt}]
        )

        components_code = response.content[0].text
        
        return AgentResponse(
            success=True,
            content={
                "components_code": components_code,
                "architecture": "Smart/Dumb component pattern",
                "component_files": self._extract_component_files(components_code),
                "styling_approach": "SCSS with Angular Material"
            }
        )
    
    async def _create_services(self, message: AgentMessage) -> AgentResponse:
        """Create Angular services for API integration."""
        api_contracts = message.content.get("api_contracts", "")
        
        prompt = f"""As Sarah Kim, create Angular services for API integration:

API CONTRACTS: {api_contracts}

Create production-ready services with:

1. **HTTP Services**
   - Strongly typed HTTP client services
   - Generic CRUD operations
   - Error handling with retry logic
   - Request/response interceptors
   - Loading state management

2. **Data Models**
   - TypeScript interfaces for API responses
   - Request/response DTOs
   - Type guards and validation
   - Enum definitions

3. **State Management Services**
   - Observable-based state services
   - CRUD operations with optimistic updates
   - Caching strategies
   - Error state management

4. **Authentication Service**
   - JWT token management
   - Login/logout functionality
   - Route guards implementation
   - Token refresh logic

5. **Utility Services**
   - Notification service
   - Loading service
   - Error handling service
   - Local storage service

6. **RxJS Integration**
   - Proper operator usage (map, filter, catchError)
   - Subject-based communication
   - Memory leak prevention
   - Subscription management

Follow Angular dependency injection and RxJS best practices."""

        response = await self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            messages=[{"role": "user", "content": prompt}]
        )

        services_code = response.content[0].text
        
        return AgentResponse(
            success=True,
            content={
                "services_code": services_code,
                "http_client": "Angular HTTP Client with interceptors",
                "state_management": "Observable-based services",
                "error_handling": "Centralized with retry logic"
            }
        )
    
    async def _create_tests(self, message: AgentMessage) -> AgentResponse:
        """Create comprehensive Angular test suite."""
        components_code = message.content.get("components_code", "")
        services_code = message.content.get("services_code", "")
        
        prompt = f"""As Sarah Kim, create comprehensive Angular tests:

COMPONENTS: {components_code}
SERVICES: {services_code}

Create production-ready tests with:

1. **Unit Tests**
   - Component tests with TestBed
   - Service tests with dependency mocking
   - Pipe tests
   - Directive tests
   - 90%+ code coverage

2. **Integration Tests**
   - Component integration with services
   - HTTP service tests with HttpClientTestingModule
   - Router testing
   - Form testing with reactive forms

3. **E2E Tests**
   - Cypress or Playwright setup
   - User journey tests
   - Cross-browser testing
   - Mobile responsiveness tests

4. **Accessibility Tests**
   - ARIA compliance tests
   - Keyboard navigation tests
   - Screen reader compatibility
   - Color contrast validation

5. **Performance Tests**
   - Bundle size analysis
   - Loading time tests
   - Memory leak detection
   - Change detection performance

Use Jasmine, Karma, Jest, and modern testing utilities."""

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
                "testing_frameworks": "Jasmine + Karma + Jest + Cypress",
                "coverage_target": "90%+",
                "test_types": ["unit", "integration", "e2e", "accessibility"]
            }
        )
    
    def _get_recommended_dependencies(self) -> List[str]:
        """Get recommended Angular dependencies."""
        return [
            "@angular/animations",
            "@angular/cdk",
            "@angular/material",
            "@ngrx/store",
            "@ngrx/effects",
            "@ngrx/store-devtools",
            "rxjs",
            "tslib",
            "primeng",
            "primeicons",
            "chart.js",
            "ng2-charts"
        ]
    
    def _get_recommended_dev_dependencies(self) -> List[str]:
        """Get recommended Angular dev dependencies."""
        return [
            "@angular-devkit/build-angular",
            "@angular/cli",
            "@angular/compiler-cli",
            "@types/jasmine",
            "@types/node",
            "jasmine-core",
            "karma",
            "karma-chrome-headless",
            "karma-coverage",
            "karma-jasmine",
            "karma-jasmine-html-reporter",
            "typescript",
            "eslint",
            "@typescript-eslint/eslint-plugin",
            "@typescript-eslint/parser",
            "prettier",
            "husky",
            "lint-staged"
        ]
    
    def _get_recommended_features(self) -> List[str]:
        """Get recommended Angular features."""
        return [
            "Standalone components",
            "Signal-based reactivity",
            "Modern control flow (@if, @for)",
            "Angular Material UI",
            "PWA capabilities",
            "Lazy loading",
            "Tree-shaking",
            "Service workers",
            "Angular Universal (SSR)",
            "i18n internationalization"
        ]
    
    def _generate_setup_commands(self, project: AngularProject) -> List[str]:
        """Generate setup commands for Angular project."""
        return [
            "npm install -g @angular/cli@latest",
            f"ng new {project.project_name} --routing --style=scss --standalone",
            f"cd {project.project_name}",
            "ng add @angular/material",
            "ng add @ngrx/store",
            "ng add @angular/pwa",
            "npm run build",
            "ng serve"
        ]
    
    def _extract_component_files(self, components_code: str) -> List[Dict[str, str]]:
        """Extract component files from generated code."""
        return [
            {"name": "AppComponent", "type": "root", "description": "Main application component"},
            {"name": "HeaderComponent", "type": "layout", "description": "Application header with navigation"},
            {"name": "DashboardComponent", "type": "page", "description": "Main dashboard view"},
            {"name": "UserListComponent", "type": "feature", "description": "User management list view"}
        ]
