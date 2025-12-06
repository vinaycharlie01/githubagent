"""Configuration management for GitHub Issue Solver Agent."""

import os
from typing import Optional
from pydantic import BaseModel, Field
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class WatsonXConfig(BaseModel):
    """WatsonX AI configuration."""
    
    api_key: str = Field(default_factory=lambda: os.getenv("WATSONX_API_KEY", ""))
    project_id: str = Field(default_factory=lambda: os.getenv("WATSONX_PROJECT_ID", ""))
    url: str = Field(default_factory=lambda: os.getenv("WATSONX_URL", "https://us-south.ml.cloud.ibm.com"))
    model_id: str = Field(default_factory=lambda: os.getenv("MODEL_ID", "meta-llama/llama-3-3-70b-instruct"))
    temperature: float = Field(default_factory=lambda: float(os.getenv("TEMPERATURE", "0.1")))
    max_tokens: int = Field(default_factory=lambda: int(os.getenv("MAX_TOKENS", "4000")))


class GitHubConfig(BaseModel):
    """GitHub configuration."""
    
    token: str = Field(default_factory=lambda: os.getenv("GITHUB_TOKEN", ""))
    repo_owner: str = Field(default_factory=lambda: os.getenv("GITHUB_REPO_OWNER", ""))
    repo_name: str = Field(default_factory=lambda: os.getenv("GITHUB_REPO_NAME", ""))


class AgentConfig(BaseModel):
    """Main agent configuration."""
    
    watsonx: WatsonXConfig = Field(default_factory=WatsonXConfig)
    github: GitHubConfig = Field(default_factory=GitHubConfig)
    
    def validate(self, require_github: bool = False) -> bool:
        """Validate configuration."""
        if not self.watsonx.api_key:
            raise ValueError("WATSONX_API_KEY is required")
        if not self.watsonx.project_id:
            raise ValueError("WATSONX_PROJECT_ID is required")
        if require_github and not self.github.token:
            raise ValueError("GITHUB_TOKEN is required")
        return True


# Global configuration instance
config = AgentConfig()


