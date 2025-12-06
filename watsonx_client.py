"""WatsonX AI client for GitHub Issue Solver Agent."""

import json
from typing import Optional
from ibm_watsonx_ai import APIClient, Credentials
from ibm_watsonx_ai.foundation_models import ModelInference
from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams

from config import config
from models import IssueInput, IssueSolution
from prompts import (
    SYSTEM_PROMPT,
    ANALYSIS_PROMPT,
    FIX_STRATEGY_PROMPT,
    CODE_GENERATION_PROMPT,
    COMMIT_MESSAGE_PROMPT,
    PR_DESCRIPTION_PROMPT,
    format_file_contexts,
    format_files_changed,
)


class WatsonXClient:
    """Client for interacting with WatsonX AI."""
    
    def __init__(self):
        """Initialize WatsonX client."""
        self.credentials = Credentials(
            url=config.watsonx.url,
            api_key=config.watsonx.api_key,
        )
        self.client = APIClient(self.credentials)
        self.project_id = config.watsonx.project_id
        self.model_id = config.watsonx.model_id
        
        # Initialize model
        self.model = ModelInference(
            model_id=self.model_id,
            api_client=self.client,
            project_id=self.project_id,
            params={
                GenParams.DECODING_METHOD: "greedy",
                GenParams.TEMPERATURE: config.watsonx.temperature,
                GenParams.MAX_NEW_TOKENS: config.watsonx.max_tokens,
                GenParams.MIN_NEW_TOKENS: 50,
                GenParams.STOP_SEQUENCES: ["Human:", "User:"],
            }
        )
    
    def _generate_text(self, prompt: str, system_prompt: str = SYSTEM_PROMPT) -> str:
        """Generate text using WatsonX model."""
        try:
            full_prompt = f"{system_prompt}\n\n{prompt}"
            
            response = self.model.generate_text(prompt=full_prompt)
            
            if isinstance(response, dict):
                return response.get("generated_text", "").strip()
            return str(response).strip()
            
        except Exception as e:
            raise Exception(f"Error generating text: {str(e)}")
    
    def analyze_issue(self, issue_input: IssueInput) -> str:
        """Analyze the GitHub issue to identify root cause."""
        prompt = ANALYSIS_PROMPT.format(
            issue_title=issue_input.issue_title,
            issue_body=issue_input.issue_body,
            file_contexts=format_file_contexts(issue_input.file_contexts),
        )
        
        analysis = self._generate_text(prompt)
        return analysis
    
    def generate_fix_strategy(
        self,
        issue_input: IssueInput,
        analysis: str
    ) -> str:
        """Generate a strategy to fix the issue."""
        prompt = FIX_STRATEGY_PROMPT.format(
            issue_title=issue_input.issue_title,
            analysis=analysis,
            file_contexts=format_file_contexts(issue_input.file_contexts),
        )
        
        fix_strategy = self._generate_text(prompt)
        return fix_strategy
    
    def generate_code_patch(
        self,
        issue_input: IssueInput,
        analysis: str,
        fix_strategy: str
    ) -> str:
        """Generate unified diff patch for the fix."""
        prompt = CODE_GENERATION_PROMPT.format(
            issue_title=issue_input.issue_title,
            analysis=analysis,
            fix_strategy=fix_strategy,
            file_contexts=format_file_contexts(issue_input.file_contexts),
        )
        
        patch = self._generate_text(prompt)
        return patch
    
    def generate_commit_message(
        self,
        issue_input: IssueInput,
        fix_strategy: str,
        files_changed: list
    ) -> str:
        """Generate conventional commit message."""
        prompt = COMMIT_MESSAGE_PROMPT.format(
            issue_title=issue_input.issue_title,
            fix_strategy=fix_strategy,
            files_changed=format_files_changed(files_changed),
        )
        
        commit_message = self._generate_text(prompt)
        return commit_message
    
    def generate_pr_description(
        self,
        issue_input: IssueInput,
        analysis: str,
        fix_strategy: str,
        patch: str
    ) -> str:
        """Generate pull request description."""
        # Create patch summary
        patch_lines = patch.split("\n")
        patch_summary = f"Modified {len([l for l in patch_lines if l.startswith('+++')])} file(s)"
        
        prompt = PR_DESCRIPTION_PROMPT.format(
            issue_title=issue_input.issue_title,
            analysis=analysis,
            fix_strategy=fix_strategy,
            patch_summary=patch_summary,
        )
        
        pr_description = self._generate_text(prompt)
        return pr_description
    
    def solve_issue(self, issue_input: IssueInput) -> IssueSolution:
        """Complete pipeline to solve a GitHub issue."""
        try:
            # Step 1: Analyze the issue
            print("🔍 Analyzing issue...")
            analysis = self.analyze_issue(issue_input)
            
            # Step 2: Generate fix strategy
            print("💡 Generating fix strategy...")
            fix_strategy = self.generate_fix_strategy(issue_input, analysis)
            
            # Step 3: Generate code patch
            print("🔧 Generating code patch...")
            patch = self.generate_code_patch(issue_input, analysis, fix_strategy)
            
            # Extract files changed from patch
            files_changed = []
            for line in patch.split("\n"):
                if line.startswith("+++"):
                    file_path = line.split(" ")[1].replace("b/", "")
                    files_changed.append(file_path)
            
            # Step 4: Generate commit message
            print("📝 Generating commit message...")
            commit_message = self.generate_commit_message(
                issue_input,
                fix_strategy,
                files_changed
            )
            
            # Step 5: Generate PR description
            print("📄 Generating PR description...")
            pr_description = self.generate_pr_description(
                issue_input,
                analysis,
                fix_strategy,
                patch
            )
            
            # Create solution
            solution = IssueSolution(
                analysis=analysis,
                fix_strategy=fix_strategy,
                patch=patch,
                commit_message=commit_message,
                pr_description=pr_description,
                files_changed=files_changed,
                confidence_score=0.85  # Can be enhanced with validation
            )
            
            print("✅ Solution generated successfully!")
            return solution
            
        except Exception as e:
            raise Exception(f"Error solving issue: {str(e)}")


