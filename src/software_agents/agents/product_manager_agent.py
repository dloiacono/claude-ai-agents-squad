from typing import Dict, Any, List
from anthropic import AsyncAnthropic
from pydantic import BaseModel, Field

from .base import BaseAgent, AgentMessage, AgentResponse


class UserStory(BaseModel):
    """Represents a user story with acceptance criteria."""
    title: str
    description: str
    acceptance_criteria: List[str] = Field(default_factory=list)
    priority: str = "medium"  # high, medium, low
    story_points: int = 3
    epic: str = ""


class ProductRequirements(BaseModel):
    """Complete product requirements specification."""
    project_name: str
    description: str
    target_audience: str
    key_features: List[str] = Field(default_factory=list)
    user_stories: List[UserStory] = Field(default_factory=list)
    technical_constraints: List[str] = Field(default_factory=list)
    business_goals: List[str] = Field(default_factory=list)
    mvp_features: List[str] = Field(default_factory=list)


class ProductManagerAgent(BaseAgent):
    """
    Senior Product Manager Agent - Expert in requirement analysis, user story creation,
    and product strategy. 15+ years experience in product management.
    """
    
    def __init__(
        self,
        agent_id: str = "product_manager",
        name: str = "Sarah Chen - Senior Product Manager",
        description: str = "Expert Product Manager with 15+ years experience in defining requirements and user stories",
        model: str = "claude-3-5-sonnet-20241022",
        temperature: float = 0.3,
        max_tokens: int = 4000,
    ):
        super().__init__(agent_id, name, description)
        self.client = AsyncAnthropic()
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
    
    async def process_message(self, message: AgentMessage) -> AgentResponse:
        """Process product management tasks."""
        try:
            task_type = message.content.get("task_type", "")
            
            if task_type == "analyze_idea":
                return await self._analyze_idea(message)
            elif task_type == "create_user_stories":
                return await self._create_user_stories(message)
            elif task_type == "define_mvp":
                return await self._define_mvp(message)
            elif task_type == "prioritize_features":
                return await self._prioritize_features(message)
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
    
    async def _analyze_idea(self, message: AgentMessage) -> AgentResponse:
        """Analyze a business idea and create comprehensive product requirements."""
        idea = message.content.get("idea", "")
        
        prompt = f"""You are Sarah Chen, a Senior Product Manager with 15+ years of experience at companies like Google, Microsoft, and successful startups. You're known for your analytical approach and ability to transform vague ideas into clear product requirements.

BUSINESS IDEA: {idea}

As an expert Product Manager, analyze this idea and provide:

1. **Product Vision & Strategy**
   - Clear product vision statement
   - Target market analysis
   - Competitive landscape overview
   - Business model recommendations

2. **User Research & Personas**
   - Primary user personas (3-4 detailed personas)
   - User pain points and needs
   - User journey mapping

3. **Feature Analysis**
   - Core features for MVP
   - Nice-to-have features for future releases
   - Feature prioritization using MoSCoW method
   - Technical feasibility assessment

4. **Business Requirements**
   - Key business objectives
   - Success metrics and KPIs
   - Revenue model
   - Go-to-market strategy

5. **Technical Constraints & Considerations**
   - Scalability requirements
   - Security considerations
   - Integration needs
   - Platform requirements (given Java/Quarkus backend, Angular frontend)

Please provide a comprehensive product requirements document that a development team can use to build this solution."""

        response = await self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            messages=[{"role": "user", "content": prompt}]
        )

        # Parse the response to extract structured data
        analysis_text = response.content[0].text
        
        # Create a structured requirements object
        requirements = ProductRequirements(
            project_name=self._extract_project_name(analysis_text),
            description=idea,
            target_audience=self._extract_target_audience(analysis_text),
            key_features=self._extract_features(analysis_text),
            technical_constraints=["Java/Quarkus backend", "Angular frontend", "RESTful APIs", "Microservices architecture"],
            business_goals=self._extract_business_goals(analysis_text),
            mvp_features=self._extract_mvp_features(analysis_text)
        )
        
        return AgentResponse(
            success=True,
            content={
                "analysis": analysis_text,
                "requirements": requirements.dict(),
                "next_steps": [
                    "Create detailed user stories",
                    "Define technical architecture",
                    "Plan development sprints",
                    "Design API contracts"
                ]
            },
            metadata={"agent_expertise": "product_management", "analysis_depth": "comprehensive"}
        )
    
    async def _create_user_stories(self, message: AgentMessage) -> AgentResponse:
        """Create detailed user stories from requirements."""
        requirements = message.content.get("requirements", {})
        
        prompt = f"""As Sarah Chen, Senior Product Manager, create detailed user stories for this product:

REQUIREMENTS: {requirements}

Create user stories following these professional standards:
- Format: "As a [user type], I want [functionality] so that [benefit]"
- Include detailed acceptance criteria
- Assign story points (1-8 scale)
- Prioritize using MoSCoW method
- Group into logical epics
- Include edge cases and error scenarios

Provide 15-20 comprehensive user stories that cover the entire product scope."""

        response = await self.client.messages.create(
            model=self.model,
            max_tokens=self.max_tokens,
            temperature=self.temperature,
            messages=[{"role": "user", "content": prompt}]
        )

        user_stories_text = response.content[0].text
        user_stories = self._parse_user_stories(user_stories_text)
        
        return AgentResponse(
            success=True,
            content={
                "user_stories": [story.dict() for story in user_stories],
                "user_stories_text": user_stories_text,
                "epic_breakdown": self._group_stories_by_epic(user_stories)
            }
        )
    
    def _extract_project_name(self, text: str) -> str:
        """Extract project name from analysis text."""
        lines = text.split('\n')
        for line in lines:
            if 'project' in line.lower() and ('name' in line.lower() or 'title' in line.lower()):
                return line.split(':')[-1].strip() if ':' in line else "New Project"
        return "New Project"
    
    def _extract_target_audience(self, text: str) -> str:
        """Extract target audience from analysis text."""
        if "target" in text.lower() and "audience" in text.lower():
            start = text.lower().find("target audience")
            if start != -1:
                segment = text[start:start+500]
                return segment.split('\n')[0]
        return "General users"
    
    def _extract_features(self, text: str) -> List[str]:
        """Extract key features from analysis text."""
        features = []
        lines = text.split('\n')
        in_features_section = False
        
        for line in lines:
            if 'feature' in line.lower() and any(word in line.lower() for word in ['core', 'key', 'main']):
                in_features_section = True
                continue
            if in_features_section and line.strip().startswith('-'):
                feature = line.strip()[1:].strip()
                if feature:
                    features.append(feature)
            elif in_features_section and line.strip() == '':
                continue
            elif in_features_section and not line.strip().startswith('-'):
                break
        
        return features[:8] if features else ["User management", "Core functionality", "Data persistence"]
    
    def _extract_business_goals(self, text: str) -> List[str]:
        """Extract business goals from analysis text."""
        return ["Increase user engagement", "Generate revenue", "Improve user experience", "Scale efficiently"]
    
    def _extract_mvp_features(self, text: str) -> List[str]:
        """Extract MVP features from analysis text."""
        return ["User authentication", "Core functionality", "Basic UI", "Data storage"]
    
    def _parse_user_stories(self, text: str) -> List[UserStory]:
        """Parse user stories from text response."""
        # This is a simplified parser - in production, you'd want more sophisticated parsing
        stories = []
        lines = text.split('\n')
        
        current_story = None
        for line in lines:
            line = line.strip()
            if line.startswith("As a") or line.startswith("**As a"):
                if current_story:
                    stories.append(current_story)
                
                title = line.replace("**", "").strip()
                current_story = UserStory(
                    title=title,
                    description=title,
                    priority="medium",
                    story_points=3
                )
            elif line.startswith("-") and current_story:
                if not current_story.acceptance_criteria:
                    current_story.acceptance_criteria = []
                current_story.acceptance_criteria.append(line[1:].strip())
        
        if current_story:
            stories.append(current_story)
        
        return stories
    
    def _group_stories_by_epic(self, user_stories: List[UserStory]) -> Dict[str, List[str]]:
        """Group user stories by epic."""
        epics = {}
        for story in user_stories:
            epic = story.epic if story.epic else "Core Features"
            if epic not in epics:
                epics[epic] = []
            epics[epic].append(story.title)
        return epics
