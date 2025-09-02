import os
from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	SerplyWebSearchTool
)
from ux_ui_creative_crew.tools.enhanced_hugging_face_wireframe_tool import EnhancedHuggingFaceWireframeTool



@CrewBase
class UxUiCreativeCrewCrew:
    """UxUiCreativeCrew crew"""

    
    @agent
    def ux_researcher(self) -> Agent:
        
        return Agent(
            config=self.agents_config["ux_researcher"],
            tools=[
				SerplyWebSearchTool()
            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="sambanova/DeepSeek-R1",
                temperature=0.7,
            ),
        )
    
    @agent
    def wireframe_designer(self) -> Agent:
        
        return Agent(
            config=self.agents_config["wireframe_designer"],
            tools=[
				EnhancedHuggingFaceWireframeTool()
            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="gemini/gemini-2.5-flash",
                temperature=0.7,
            ),
        )
    
    @agent
    def ux_copywriter(self) -> Agent:
        
        return Agent(
            config=self.agents_config["ux_copywriter"],
            tools=[

            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="gemini/gemini-2.5-pro",
                temperature=0.7,
            ),
        )
    
    @agent
    def design_critic(self) -> Agent:
        
        return Agent(
            config=self.agents_config["design_critic"],
            tools=[

            ],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            max_execution_time=None,
            llm=LLM(
                model="gemini/gemini-2.5-pro",
                temperature=0.7,
            ),
        )
    

    
    @task
    def research_ux_ui_trends_and_standards(self) -> Task:
        return Task(
            config=self.tasks_config["research_ux_ui_trends_and_standards"],
            markdown=False,
        )
    
    @task
    def create_wireframes_and_layout_proposals(self) -> Task:
        return Task(
            config=self.tasks_config["create_wireframes_and_layout_proposals"],
            markdown=False,
        )
    
    @task
    def write_ui_copy_and_content(self) -> Task:
        return Task(
            config=self.tasks_config["write_ui_copy_and_content"],
            markdown=False,
            output_file= 'ui_output/ui_content.md'
        )
    
    @task
    def final_design_review_and_quality_assessment(self) -> Task:
        return Task(
            config=self.tasks_config["final_design_review_and_quality_assessment"],
            markdown=False,
            output_file= 'ui_output/ui_design_review.md'
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the UxUiCreativeCrew crew"""
        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
        )
