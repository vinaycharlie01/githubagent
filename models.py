"""Data models for GitHub Issue Solver Agent."""

from typing import List, Optional
from pydantic import BaseModel, Field


class FileContext(BaseModel):
    """Represents a file context for issue analysis."""
    
    filename: str = Field(..., description="Name of the file")
    content: str = Field(..., description="Content of the file")
    language: Optional[str] = Field(None, description="Programming language")


class IssueInput(BaseModel):
    """Input model for GitHub issue."""
    
    issue_title: str = Field(..., description="Title of the GitHub issue")
    issue_body: str = Field(..., description="Body/description of the issue")
    file_contexts: List[FileContext] = Field(
        default_factory=list,
        description="List of relevant file contexts"
    )
    issue_number: Optional[int] = Field(None, description="GitHub issue number")
    labels: Optional[List[str]] = Field(default_factory=list, description="Issue labels")


class IssueSolution(BaseModel):
    """Output model for issue solution."""
    
    analysis: str = Field(..., description="Root cause analysis")
    fix_strategy: str = Field(..., description="Strategy to fix the issue")
    patch: str = Field(..., description="Unified diff patch")
    commit_message: str = Field(..., description="Conventional commit message")
    pr_description: str = Field(..., description="Pull request description")
    confidence_score: Optional[float] = Field(
        None,
        description="Confidence score of the solution (0-1)"
    )
    files_changed: Optional[List[str]] = Field(
        default_factory=list,
        description="List of files that will be changed"
    )


class AgentState(BaseModel):
    """State management for the agent."""
    
    issue_input: Optional[IssueInput] = None
    analysis: Optional[str] = None
    fix_strategy: Optional[str] = None
    code_changes: Optional[str] = None
    solution: Optional[IssueSolution] = None
    error: Optional[str] = None


