"""GitHub client for interacting with repositories and issues."""

import os
from typing import List, Optional, Tuple
from github import Github, GithubException
from git import Repo
import tempfile
import shutil

from config import config
from models import IssueInput, IssueSolution, FileContext


class GitHubClient:
    """Client for GitHub operations."""
    
    def __init__(self):
        """Initialize GitHub client."""
        self.github = Github(config.github.token)
        self.repo_owner = config.github.repo_owner
        self.repo_name = config.github.repo_name
        self.repo = self.github.get_repo(f"{self.repo_owner}/{self.repo_name}")
    
    def fetch_issue(self, issue_number: int) -> IssueInput:
        """Fetch issue details from GitHub."""
        try:
            issue = self.repo.get_issue(issue_number)
            
            return IssueInput(
                issue_title=issue.title,
                issue_body=issue.body or "",
                issue_number=issue_number,
                labels=[label.name for label in issue.labels],
                file_contexts=[]
            )
        except GithubException as e:
            raise Exception(f"Error fetching issue #{issue_number}: {str(e)}")
    
    def fetch_file_content(self, file_path: str, ref: str = "main") -> str:
        """Fetch file content from repository."""
        try:
            content = self.repo.get_contents(file_path, ref=ref)
            if isinstance(content, list):
                raise ValueError(f"{file_path} is a directory, not a file")
            return content.decoded_content.decode("utf-8")
        except GithubException as e:
            raise Exception(f"Error fetching file {file_path}: {str(e)}")
    
    def add_file_contexts(
        self,
        issue_input: IssueInput,
        file_paths: List[str],
        ref: str = "main"
    ) -> IssueInput:
        """Add file contexts to issue input."""
        file_contexts = []
        
        for file_path in file_paths:
            try:
                content = self.fetch_file_content(file_path, ref)
                
                # Determine language from extension
                ext = os.path.splitext(file_path)[1]
                language_map = {
                    ".py": "python",
                    ".js": "javascript",
                    ".ts": "typescript",
                    ".java": "java",
                    ".go": "go",
                    ".rs": "rust",
                    ".cpp": "cpp",
                    ".c": "c",
                }
                language = language_map.get(ext, "text")
                
                file_contexts.append(
                    FileContext(
                        filename=file_path,
                        content=content,
                        language=language
                    )
                )
            except Exception as e:
                print(f"Warning: Could not fetch {file_path}: {str(e)}")
        
        issue_input.file_contexts = file_contexts
        return issue_input
    
    def create_branch(self, branch_name: str, base_branch: str = "main") -> str:
        """Create a new branch in the repository."""
        try:
            base_ref = self.repo.get_git_ref(f"heads/{base_branch}")
            self.repo.create_git_ref(
                ref=f"refs/heads/{branch_name}",
                sha=base_ref.object.sha
            )
            return branch_name
        except GithubException as e:
            if e.status == 422:  # Branch already exists
                return branch_name
            raise Exception(f"Error creating branch {branch_name}: {str(e)}")
    
    def apply_patch_to_branch(
        self,
        branch_name: str,
        patch: str,
        commit_message: str
    ) -> bool:
        """Apply patch to a branch using local git operations."""
        temp_dir = None
        try:
            # Create temporary directory
            temp_dir = tempfile.mkdtemp()
            
            # Clone repository
            repo_url = f"https://{config.github.token}@github.com/{self.repo_owner}/{self.repo_name}.git"
            repo = Repo.clone_from(repo_url, temp_dir, branch=branch_name)
            
            # Write patch to file
            patch_file = os.path.join(temp_dir, "temp.patch")
            with open(patch_file, "w") as f:
                f.write(patch)
            
            # Apply patch
            repo.git.apply(patch_file)
            
            # Commit changes
            repo.git.add(A=True)
            repo.index.commit(commit_message)
            
            # Push changes
            origin = repo.remote(name="origin")
            origin.push()
            
            return True
            
        except Exception as e:
            raise Exception(f"Error applying patch: {str(e)}")
        finally:
            # Cleanup
            if temp_dir and os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)
    
    def create_pull_request(
        self,
        title: str,
        body: str,
        head_branch: str,
        base_branch: str = "main",
        issue_number: Optional[int] = None
    ) -> str:
        """Create a pull request."""
        try:
            pr = self.repo.create_pull(
                title=title,
                body=body,
                head=head_branch,
                base=base_branch
            )
            
            # Link to issue if provided
            if issue_number:
                issue = self.repo.get_issue(issue_number)
                pr.create_issue_comment(f"Fixes #{issue_number}")
            
            return pr.html_url
            
        except GithubException as e:
            raise Exception(f"Error creating pull request: {str(e)}")
    
    def create_pr_from_solution(
        self,
        solution: IssueSolution,
        issue_number: int,
        branch_name: Optional[str] = None
    ) -> str:
        """Create a complete PR from a solution."""
        try:
            # Generate branch name if not provided
            if not branch_name:
                branch_name = f"fix/issue-{issue_number}"
            
            print(f"🌿 Creating branch: {branch_name}")
            self.create_branch(branch_name)
            
            print(f"🔧 Applying patch to branch...")
            self.apply_patch_to_branch(
                branch_name,
                solution.patch,
                solution.commit_message
            )
            
            print(f"📤 Creating pull request...")
            pr_title = solution.commit_message.split("\n")[0]
            pr_url = self.create_pull_request(
                title=pr_title,
                body=solution.pr_description,
                head_branch=branch_name,
                issue_number=issue_number
            )
            
            print(f"✅ Pull request created: {pr_url}")
            return pr_url
            
        except Exception as e:
            raise Exception(f"Error creating PR from solution: {str(e)}")
    
    def add_comment_to_issue(self, issue_number: int, comment: str):
        """Add a comment to an issue."""
        try:
            issue = self.repo.get_issue(issue_number)
            issue.create_comment(comment)
        except GithubException as e:
            raise Exception(f"Error adding comment to issue: {str(e)}")


