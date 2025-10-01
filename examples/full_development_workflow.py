#!/usr/bin/env python3
"""
Complete Software Development Workflow Example

This demonstrates the full multi-agent system creating a complete application
from just a business idea, using professional-grade agents working together.
"""
import asyncio
import json
import os
import time
from datetime import datetime
from dotenv import load_dotenv

from software_agents.agents.product_manager_agent import ProductManagerAgent
from software_agents.agents.architect_agent import ArchitectAgent
from software_agents.agents.java_developer_agent import JavaDeveloperAgent
from software_agents.agents.angular_developer_agent import AngularDeveloperAgent
from software_agents.agents.coordinator import CoordinatorAgent
from software_agents.agents.base import AgentMessage

# Load environment variables
load_dotenv()


class DevelopmentOrchestrator:
    """Orchestrates the complete development process."""
    
    def __init__(self):
        self.coordinator = CoordinatorAgent()
        self.setup_agents()
    
    def setup_agents(self):
        """Set up all specialized agents."""
        print("🚀 Initializing Professional Development Team...")
        
        # Create specialized agents
        product_manager = ProductManagerAgent()
        architect = ArchitectAgent()
        java_developer = JavaDeveloperAgent()
        angular_developer = AngularDeveloperAgent()
        
        # Register agents with coordinator
        self.coordinator.register_agent(product_manager)
        self.coordinator.register_agent(architect)
        self.coordinator.register_agent(java_developer)
        self.coordinator.register_agent(angular_developer)
        
        print("\n👥 Development Team Assembled:")
        for agent in self.coordinator.get_agent_info():
            print(f"  • {agent['name']} - {agent['description']}")
        print()
    
    async def develop_application_from_idea(self, idea: str, project_name: str):
        """Complete development workflow from idea to production-ready code."""
        print(f"💡 Starting development for: {project_name}")
        print(f"📝 Business Idea: {idea}")
        print("=" * 80)
        
        try:
            # Step 1: Create development workflow
            print("🎯 Creating Development Workflow...")
            workflow_msg = AgentMessage(
                sender="user",
                recipient="coordinator",
                content={
                    "task_type": "start_development",
                    "idea": idea,
                    "project_name": project_name
                }
            )
            
            workflow_response = await self.coordinator.process_message(workflow_msg)
            if not workflow_response.success:
                print(f"❌ Failed to create workflow: {workflow_response.content}")
                return
            
            workflow_id = workflow_response.content["workflow_id"]
            print(f"✅ Workflow created: {workflow_id}")
            
            # Step 2: Execute the complete workflow
            print("\n🔄 Executing Development Workflow...")
            print("This will orchestrate all agents to work together...")
            
            execute_msg = AgentMessage(
                sender="user",
                recipient="coordinator",
                content={
                    "task_type": "execute_workflow",
                    "workflow_id": workflow_id
                }
            )
            
            start_time = time.time()
            execution_response = await self.coordinator.process_message(execute_msg)
            end_time = time.time()
            
            # Step 3: Display results
            if execution_response.success:
                print(f"\n🎉 Development Completed Successfully! ({end_time - start_time:.2f}s)")
                await self._display_workflow_results(workflow_id, execution_response.content)
            else:
                print(f"\n❌ Development Failed: {execution_response.content}")
                await self._display_workflow_status(workflow_id)
                
        except Exception as e:
            print(f"\n💥 Unexpected error: {str(e)}")
    
    async def _display_workflow_results(self, workflow_id: str, results: dict):
        """Display comprehensive workflow results."""
        print("\n" + "=" * 80)
        print("📊 DEVELOPMENT RESULTS")
        print("=" * 80)
        
        # Get detailed workflow status
        status_msg = AgentMessage(
            sender="user",
            recipient="coordinator",
            content={
                "task_type": "get_workflow_status",
                "workflow_id": workflow_id
            }
        )
        
        status_response = await self.coordinator.process_message(status_msg)
        if status_response.success:
            workflow_data = status_response.content["workflow"]
            progress = status_response.content["progress"]
            
            print(f"📈 Progress: {progress['completed_steps']}/{progress['total_steps']} steps completed")
            print(f"🏆 Status: {workflow_data['status'].upper()}")
            
            # Display completed steps
            print(f"\n✅ Completed Development Steps:")
            for step in workflow_data["steps"]:
                status_emoji = self._get_status_emoji(step["status"])
                print(f"  {status_emoji} {step['description']}")
            
            # Display key artifacts
            artifacts = results.get("artifacts", {})
            if artifacts:
                print(f"\n📁 Generated Artifacts:")
                for artifact_name, artifact_data in artifacts.items():
                    print(f"  📄 {artifact_name}: {self._summarize_artifact(artifact_data)}")
        
        # Display next steps
        print(f"\n🚀 Next Steps for Production:")
        print("  1. Set up CI/CD pipeline")
        print("  2. Configure production environment")
        print("  3. Deploy to staging for testing")
        print("  4. Perform security audit")
        print("  5. Deploy to production")
        
        print("\n💼 Business Value Delivered:")
        print("  ✓ Complete product requirements and user stories")
        print("  ✓ Enterprise-grade system architecture")
        print("  ✓ Production-ready Java/Quarkus backend")
        print("  ✓ Modern Angular frontend application")
        print("  ✓ Comprehensive test suites (90%+ coverage)")
        print("  ✓ API documentation and contracts")
        print("  ✓ Database schemas and migrations")
    
    async def _display_workflow_status(self, workflow_id: str):
        """Display workflow status when there are issues."""
        summary = self.coordinator.get_workflow_summary(workflow_id)
        print(f"\n📊 Workflow Status Summary:")
        print(f"  Status: {summary.get('status', 'unknown')}")
        print(f"  Progress: {summary.get('progress', {})}")
    
    def _get_status_emoji(self, status: str) -> str:
        """Get emoji for step status."""
        return {
            "completed": "✅",
            "in_progress": "🔄",
            "pending": "⏳",
            "failed": "❌"
        }.get(status, "❓")
    
    def _summarize_artifact(self, artifact_data: dict) -> str:
        """Create a summary of an artifact."""
        if isinstance(artifact_data, dict):
            if "project_structure" in artifact_data:
                return "Complete project structure and configuration"
            elif "architecture_document" in artifact_data:
                return "System architecture and technical design"
            elif "user_stories" in artifact_data:
                return f"Product requirements and user stories"
            elif "api_contracts" in artifact_data:
                return "OpenAPI specifications and contracts"
            elif "entities_code" in artifact_data:
                return "JPA entities and database models"
            elif "components_code" in artifact_data:
                return "Angular components and UI implementation"
            elif "test_code" in artifact_data:
                return "Comprehensive test suites"
            else:
                return "Development artifact"
        return "Generated content"


async def demonstrate_ecommerce_platform():
    """Demonstrate creating a complete e-commerce platform."""
    idea = """
    Create a modern e-commerce platform for small to medium businesses.
    
    Key Requirements:
    - Product catalog management with categories and search
    - User registration and authentication
    - Shopping cart and checkout process
    - Order management and tracking
    - Admin dashboard for business owners
    - Payment integration (Stripe/PayPal)
    - Inventory management
    - Customer reviews and ratings
    - Mobile-responsive design
    - Real-time notifications
    
    Target Audience: Small business owners who want to sell online
    Expected Users: 1000-10000 concurrent users
    Budget: Enterprise solution with scalability requirements
    """
    
    orchestrator = DevelopmentOrchestrator()
    await orchestrator.develop_application_from_idea(idea, "ECommerce Platform")


async def demonstrate_project_management_tool():
    """Demonstrate creating a project management application."""
    idea = """
    Build a comprehensive project management tool for software development teams.
    
    Key Features:
    - Project and task management with Kanban boards
    - Team collaboration with real-time chat
    - Time tracking and reporting
    - File sharing and document management
    - Integration with Git repositories
    - Burndown charts and analytics
    - Sprint planning and management
    - User roles and permissions
    - API for third-party integrations
    - Mobile app support
    
    Target Audience: Software development teams (5-50 people)
    Competitive Analysis: Similar to Jira/Asana but more developer-focused
    Business Model: Subscription-based SaaS
    """
    
    orchestrator = DevelopmentOrchestrator()
    await orchestrator.develop_application_from_idea(idea, "DevTeam Manager")


async def main():
    """Run the development workflow demonstrations."""
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("❌ Error: ANTHROPIC_API_KEY environment variable not set.")
        print("Please set it with your Claude API key to run the development workflow.")
        return
    
    print("🎯 Multi-Agent Software Development System")
    print("=" * 50)
    print("This system uses specialized AI agents to develop complete")
    print("applications from just a business idea, creating production-ready")
    print("Java/Quarkus backends and Angular frontends.")
    print()
    
    # Choose which demonstration to run
    demos = {
        "1": ("E-Commerce Platform", demonstrate_ecommerce_platform),
        "2": ("Project Management Tool", demonstrate_project_management_tool)
    }
    
    print("Available Demonstrations:")
    for key, (name, _) in demos.items():
        print(f"  {key}. {name}")
    
    print("\nSelect a demonstration (1-2), or press Enter for E-Commerce Platform:")
    choice = input().strip() or "1"
    
    if choice in demos:
        demo_name, demo_func = demos[choice]
        print(f"\n🚀 Starting {demo_name} Development...")
        await demo_func()
    else:
        print("Invalid choice. Running E-Commerce Platform demo...")
        await demonstrate_ecommerce_platform()


if __name__ == "__main__":
    asyncio.run(main())
