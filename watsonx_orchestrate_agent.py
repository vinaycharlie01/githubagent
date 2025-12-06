"""WatsonX Orchestrate Agent Development Kit implementation for GitHub Issue Solver."""

import json
from typing import Optional, List, Dict, Any
from dataclasses import dataclass

from ibm_watsonx_ai import APIClient, Credentials
from ibm_watsonx_ai.foundation_models import ModelInference
from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams
try:
    from langchain.agents import AgentExecutor, create_react_agent
except ImportError:
    # Fallback for newer LangChain versions
    AgentExecutor = None
    create_react_agent = None

from langchain_core.tools import Tool
from langchain_ibm import WatsonxLLM
from langchain_core.prompts import PromptTemplate

try:
    from langchain.memory import ConversationBufferMemory
except ImportError:
    from langchain_community.chat_message_histories import ChatMessageHistory
    ConversationBufferMemory = None

from config import config
from models import IssueInput, IssueSolution, FileContext
from prompts import (
    SYSTEM_PROMPT,
    ANALYSIS_PROMPT,
    FIX_STRATEGY_PROMPT,
    CODE_GENERATION_PROMPT,
    COMMIT_MESSAGE_PROMPT,
    PR_DESCRIPTION_PROMPT,
    format_file_contexts,
)


@dataclass
class AgentState:
    """State management for the orchestrate agent."""
    issue_input: Optional[IssueInput] = None
    analysis: Optional[str] = None
    fix_strategy: Optional[str] = None
    patch: Optional[str] = None
    commit_message: Optional[str] = None
    pr_description: Optional[str] = None
    files_changed: List[str] = None
    
    def __post_init__(self):
        if self.files_changed is None:
            self.files_changed = []


class WatsonXOrchestrateAgent:
    """
    GitHub Issue Solver Agent using IBM WatsonX Orchestrate Agent Development Kit.
    
    This agent uses the Orchestrate framework to create a multi-step reasoning agent
    that can analyze issues, generate fixes, and create pull requests.
    """
    
    def __init__(self):
        """Initialize the WatsonX Orchestrate Agent."""
        self.credentials = Credentials(
            url=config.watsonx.url,
            api_key=config.watsonx.api_key,
        )
        self.client = APIClient(self.credentials)
        self.project_id = config.watsonx.project_id
        
        # Initialize WatsonX LLM for LangChain
        self.llm = WatsonxLLM(
            model_id=config.watsonx.model_id,
            url=config.watsonx.url,
            apikey=config.watsonx.api_key,
            project_id=self.project_id,
            params={
                "decoding_method": "greedy",
                "temperature": config.watsonx.temperature,
                "max_new_tokens": config.watsonx.max_tokens,
                "min_new_tokens": 50,
            }
        )
        
        # Initialize agent state
        self.state = AgentState()
        
        # Initialize memory for conversation (if available)
        if ConversationBufferMemory:
            self.memory = ConversationBufferMemory(
                memory_key="chat_history",
                return_messages=True
            )
        else:
            self.memory = None
        
        # Create tools for the agent
        self.tools = self._create_tools()
        
        # Create the agent (if AgentExecutor is available)
        if AgentExecutor and create_react_agent:
            self.agent = self._create_agent()
        else:
            self.agent = None
            print("⚠️  LangChain AgentExecutor not available. Using step-by-step execution only.")
    
    def _create_tools(self) -> List[Tool]:
        """Create tools for the agent to use."""
        return [
            Tool(
                name="analyze_issue",
                func=self._analyze_issue_tool,
                description="""
                Analyzes a GitHub issue to identify the root cause.
                Input: JSON string with issue_title, issue_body, and file_contexts.
                Output: Analysis of the root cause.
                """
            ),
            Tool(
                name="generate_fix_strategy",
                func=self._generate_fix_strategy_tool,
                description="""
                Generates a strategy to fix the identified issue.
                Input: JSON string with analysis and issue details.
                Output: Fix strategy explaining how to resolve the issue.
                """
            ),
            Tool(
                name="generate_code_patch",
                func=self._generate_code_patch_tool,
                description="""
                Generates a unified diff patch to fix the issue.
                Input: JSON string with analysis, fix_strategy, and file_contexts.
                Output: Unified diff patch that can be applied with git apply.
                """
            ),
            Tool(
                name="generate_commit_message",
                func=self._generate_commit_message_tool,
                description="""
                Generates a conventional commit message for the fix.
                Input: JSON string with fix_strategy and files_changed.
                Output: Conventional commit message.
                """
            ),
            Tool(
                name="generate_pr_description",
                func=self._generate_pr_description_tool,
                description="""
                Generates a professional pull request description.
                Input: JSON string with analysis, fix_strategy, and patch.
                Output: Markdown-formatted PR description.
                """
            ),
        ]
    
    def _create_agent(self):
        """Create the ReAct agent with tools."""
        if not AgentExecutor or not create_react_agent:
            return None
            
        # Define the agent prompt
        agent_prompt = PromptTemplate.from_template(
            """You are an expert GitHub Issue Solver Agent. Your goal is to analyze issues,
            generate fixes, and create professional pull requests.
            
            You have access to the following tools:
            {tools}
            
            Tool Names: {tool_names}
            
            Use the following format:
            
            Question: the input question you must answer
            Thought: you should always think about what to do
            Action: the action to take, should be one of [{tool_names}]
            Action Input: the input to the action
            Observation: the result of the action
            ... (this Thought/Action/Action Input/Observation can repeat N times)
            Thought: I now know the final answer
            Final Answer: the final answer to the original input question
            
            Begin!
            
            Question: {input}
            Thought: {agent_scratchpad}
            """
        )
        
        # Create the agent
        agent = create_react_agent(
            llm=self.llm,
            tools=self.tools,
            prompt=agent_prompt
        )
        
        # Create agent executor
        agent_executor = AgentExecutor(
            agent=agent,
            tools=self.tools,
            memory=self.memory,
            verbose=True,
            max_iterations=10,
            handle_parsing_errors=True
        )
        
        return agent_executor
    
    def _analyze_issue_tool(self, input_str: str) -> str:
        """Tool function to analyze an issue."""
        try:
            input_data = json.loads(input_str)
            issue_input = IssueInput(**input_data)
            
            prompt = ANALYSIS_PROMPT.format(
                issue_title=issue_input.issue_title,
                issue_body=issue_input.issue_body,
                file_contexts=format_file_contexts(issue_input.file_contexts),
            )
            
            analysis = self.llm.invoke(prompt)
            self.state.analysis = analysis
            return analysis
            
        except Exception as e:
            return f"Error analyzing issue: {str(e)}"
    
    def _generate_fix_strategy_tool(self, input_str: str) -> str:
        """Tool function to generate fix strategy."""
        try:
            input_data = json.loads(input_str)
            
            prompt = FIX_STRATEGY_PROMPT.format(
                issue_title=input_data.get("issue_title", ""),
                analysis=input_data.get("analysis", self.state.analysis),
                file_contexts=input_data.get("file_contexts", ""),
            )
            
            fix_strategy = self.llm.invoke(prompt)
            self.state.fix_strategy = fix_strategy
            return fix_strategy
            
        except Exception as e:
            return f"Error generating fix strategy: {str(e)}"
    
    def _generate_code_patch_tool(self, input_str: str) -> str:
        """Tool function to generate code patch."""
        try:
            input_data = json.loads(input_str)
            
            prompt = CODE_GENERATION_PROMPT.format(
                issue_title=input_data.get("issue_title", ""),
                analysis=input_data.get("analysis", self.state.analysis),
                fix_strategy=input_data.get("fix_strategy", self.state.fix_strategy),
                file_contexts=input_data.get("file_contexts", ""),
            )
            
            patch = self.llm.invoke(prompt)
            self.state.patch = patch
            
            # Extract files changed
            files_changed = []
            for line in patch.split("\n"):
                if line.startswith("+++"):
                    file_path = line.split(" ")[1].replace("b/", "")
                    files_changed.append(file_path)
            self.state.files_changed = files_changed
            
            return patch
            
        except Exception as e:
            return f"Error generating code patch: {str(e)}"
    
    def _generate_commit_message_tool(self, input_str: str) -> str:
        """Tool function to generate commit message."""
        try:
            input_data = json.loads(input_str)
            
            prompt = COMMIT_MESSAGE_PROMPT.format(
                issue_title=input_data.get("issue_title", ""),
                fix_strategy=input_data.get("fix_strategy", self.state.fix_strategy),
                files_changed="\n".join(f"- {f}" for f in self.state.files_changed),
            )
            
            commit_message = self.llm.invoke(prompt)
            self.state.commit_message = commit_message
            return commit_message
            
        except Exception as e:
            return f"Error generating commit message: {str(e)}"
    
    def _generate_pr_description_tool(self, input_str: str) -> str:
        """Tool function to generate PR description."""
        try:
            input_data = json.loads(input_str)
            
            patch_summary = f"Modified {len(self.state.files_changed)} file(s)"
            
            prompt = PR_DESCRIPTION_PROMPT.format(
                issue_title=input_data.get("issue_title", ""),
                analysis=input_data.get("analysis", self.state.analysis),
                fix_strategy=input_data.get("fix_strategy", self.state.fix_strategy),
                patch_summary=patch_summary,
            )
            
            pr_description = self.llm.invoke(prompt)
            self.state.pr_description = pr_description
            return pr_description
            
        except Exception as e:
            return f"Error generating PR description: {str(e)}"
    
    def solve_issue(self, issue_input: IssueInput) -> IssueSolution:
        """
        Solve a GitHub issue using the orchestrate agent.
        
        Args:
            issue_input: IssueInput object with issue details
            
        Returns:
            IssueSolution object with complete solution
        """
        # If agent is not available, fall back to step-by-step
        if not self.agent:
            print("ℹ️  Using step-by-step execution (AgentExecutor not available)")
            return self.solve_issue_step_by_step(issue_input)
            
        try:
            # Store issue input in state
            self.state.issue_input = issue_input
            
            # Create the agent task
            task = f"""
            Solve the following GitHub issue by:
            1. Analyzing the root cause
            2. Generating a fix strategy
            3. Creating a code patch
            4. Writing a commit message
            5. Creating a PR description
            
            Issue Title: {issue_input.issue_title}
            Issue Body: {issue_input.issue_body}
            File Contexts: {len(issue_input.file_contexts)} files provided
            
            Use the available tools to complete each step and provide a comprehensive solution.
            """
            
            print("🤖 Starting WatsonX Orchestrate Agent...")
            
            # Execute the agent
            result = self.agent.invoke({"input": task})
            
            print("✅ Agent execution completed!")
            
            # Create solution from state
            solution = IssueSolution(
                analysis=self.state.analysis or "Analysis not generated",
                fix_strategy=self.state.fix_strategy or "Fix strategy not generated",
                patch=self.state.patch or "Patch not generated",
                commit_message=self.state.commit_message or "Commit message not generated",
                pr_description=self.state.pr_description or "PR description not generated",
                files_changed=self.state.files_changed,
                confidence_score=0.85  # Can be enhanced with validation
            )
            
            return solution
            
        except Exception as e:
            raise Exception(f"Error solving issue with orchestrate agent: {str(e)}")
    
    def solve_issue_step_by_step(self, issue_input: IssueInput) -> IssueSolution:
        """
        Solve issue with explicit step-by-step execution (alternative to agent).
        
        This method provides more control over the execution flow.
        """
        try:
            print("🔍 Step 1: Analyzing issue...")
            analysis_input = json.dumps({
                "issue_title": issue_input.issue_title,
                "issue_body": issue_input.issue_body,
                "file_contexts": [fc.model_dump() for fc in issue_input.file_contexts]
            })
            analysis = self._analyze_issue_tool(analysis_input)
            
            print("💡 Step 2: Generating fix strategy...")
            strategy_input = json.dumps({
                "issue_title": issue_input.issue_title,
                "analysis": analysis,
                "file_contexts": format_file_contexts(issue_input.file_contexts)
            })
            fix_strategy = self._generate_fix_strategy_tool(strategy_input)
            
            print("🔧 Step 3: Generating code patch...")
            patch_input = json.dumps({
                "issue_title": issue_input.issue_title,
                "analysis": analysis,
                "fix_strategy": fix_strategy,
                "file_contexts": format_file_contexts(issue_input.file_contexts)
            })
            patch = self._generate_code_patch_tool(patch_input)
            
            print("📝 Step 4: Generating commit message...")
            commit_input = json.dumps({
                "issue_title": issue_input.issue_title,
                "fix_strategy": fix_strategy
            })
            commit_message = self._generate_commit_message_tool(commit_input)
            
            print("📄 Step 5: Generating PR description...")
            pr_input = json.dumps({
                "issue_title": issue_input.issue_title,
                "analysis": analysis,
                "fix_strategy": fix_strategy
            })
            pr_description = self._generate_pr_description_tool(pr_input)
            
            solution = IssueSolution(
                analysis=analysis,
                fix_strategy=fix_strategy,
                patch=patch,
                commit_message=commit_message,
                pr_description=pr_description,
                files_changed=self.state.files_changed,
                confidence_score=0.85
            )
            
            print("✅ Solution generated successfully!")
            return solution
            
        except Exception as e:
            raise Exception(f"Error in step-by-step solving: {str(e)}")


