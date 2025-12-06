"""Main GitHub Issue Solver Agent implementation."""

import json
from typing import List, Optional
from models import IssueInput, IssueSolution, FileContext
from watsonx_client import WatsonXClient
from watsonx_orchestrate_agent import WatsonXOrchestrateAgent
from github_client import GitHubClient
from config import config


class GitHubIssueSolverAgent:
    """Main agent for solving GitHub issues automatically."""
    
    def __init__(self, use_orchestrate: bool = True):
        """
        Initialize the agent.
        
        Args:
            use_orchestrate: If True, uses WatsonX Orchestrate Agent Development Kit.
                           If False, uses basic WatsonX client.
        """
        # Validate configuration (GitHub not required for basic usage)
        config.validate(require_github=False)
        
        # Initialize clients
        self.use_orchestrate = use_orchestrate
        if use_orchestrate:
            print("🤖 Initializing WatsonX Orchestrate Agent Development Kit...")
            self.watsonx_client = WatsonXOrchestrateAgent()
        else:
            print("🤖 Initializing Basic WatsonX Client...")
            self.watsonx_client = WatsonXClient()
        
        # Only initialize GitHub client when needed (lazy initialization)
        self._github_client = None
    
    @property
    def github_client(self):
        """Lazy initialization of GitHub client."""
        if self._github_client is None:
            self._github_client = GitHubClient()
        return self._github_client
    
    def solve_issue_from_json(self, issue_json: dict) -> IssueSolution:
        """
        Solve an issue from JSON input.
        
        Args:
            issue_json: Dictionary with issue_title, issue_body, and file_contexts
            
        Returns:
            IssueSolution object with analysis, patch, commit message, and PR description
        """
        # Parse input
        issue_input = IssueInput(**issue_json)
        
        # Solve the issue using appropriate method
        if self.use_orchestrate:
            # Use orchestrate agent with step-by-step execution for better control
            solution = self.watsonx_client.solve_issue_step_by_step(issue_input)
        else:
            solution = self.watsonx_client.solve_issue(issue_input)
        
        return solution
    
    def solve_github_issue(
        self,
        issue_number: int,
        file_paths: Optional[List[str]] = None,
        create_pr: bool = False,
        branch_name: Optional[str] = None
    ) -> IssueSolution:
        """
        Solve a GitHub issue by issue number.
        
        Args:
            issue_number: GitHub issue number
            file_paths: List of file paths to include as context
            create_pr: Whether to automatically create a PR
            branch_name: Custom branch name (optional)
            
        Returns:
            IssueSolution object
        """
        # Validate GitHub credentials when using GitHub features
        config.validate(require_github=True)
        
        print(f"🎯 Fetching issue #{issue_number}...")
        
        # Fetch issue from GitHub
        issue_input = self.github_client.fetch_issue(issue_number)
        
        # Add file contexts if provided
        if file_paths:
            print(f"📁 Fetching {len(file_paths)} file(s) for context...")
            issue_input = self.github_client.add_file_contexts(
                issue_input,
                file_paths
            )
        
        # Solve the issue using appropriate method
        if self.use_orchestrate:
            solution = self.watsonx_client.solve_issue_step_by_step(issue_input)
        else:
            solution = self.watsonx_client.solve_issue(issue_input)
        
        # Create PR if requested
        if create_pr:
            print("\n🚀 Creating pull request...")
            pr_url = self.github_client.create_pr_from_solution(
                solution,
                issue_number,
                branch_name
            )
            
            # Add comment to issue
            comment = f"🤖 I've analyzed this issue and created a pull request with a fix: {pr_url}"
            self.github_client.add_comment_to_issue(issue_number, comment)
        
        return solution
    
    def solve_and_export_json(
        self,
        issue_json: dict,
        output_file: str = "solution.json"
    ) -> str:
        """
        Solve an issue and export solution to JSON file.
        
        Args:
            issue_json: Issue input as dictionary
            output_file: Output file path
            
        Returns:
            Path to output file
        """
        solution = self.solve_issue_from_json(issue_json)
        
        # Export to JSON
        with open(output_file, "w") as f:
            json.dump(solution.model_dump(), f, indent=2)
        
        print(f"💾 Solution exported to: {output_file}")
        return output_file
    
    def batch_solve_issues(
        self,
        issue_numbers: List[int],
        file_paths: Optional[List[str]] = None,
        create_prs: bool = False
    ) -> List[IssueSolution]:
        """
        Solve multiple GitHub issues in batch.
        
        Args:
            issue_numbers: List of issue numbers
            file_paths: Common file paths for context
            create_prs: Whether to create PRs automatically
            
        Returns:
            List of IssueSolution objects
        """
        solutions = []
        
        for issue_number in issue_numbers:
            try:
                print(f"\n{'='*60}")
                print(f"Processing Issue #{issue_number}")
                print(f"{'='*60}\n")
                
                solution = self.solve_github_issue(
                    issue_number,
                    file_paths,
                    create_prs
                )
                solutions.append(solution)
                
            except Exception as e:
                print(f"❌ Error processing issue #{issue_number}: {str(e)}")
                continue
        
        return solutions
    
    def interactive_solve(self):
        """Interactive mode for solving issues."""
        print("\n🤖 GitHub Issue Solver Agent - Interactive Mode")
        print("=" * 60)
        
        # Get issue number
        issue_number = int(input("\nEnter GitHub issue number: "))
        
        # Get file paths
        file_paths_input = input("\nEnter file paths (comma-separated, or press Enter to skip): ")
        file_paths = [f.strip() for f in file_paths_input.split(",")] if file_paths_input else None
        
        # Ask about PR creation
        create_pr_input = input("\nCreate pull request automatically? (y/n): ")
        create_pr = create_pr_input.lower() == "y"
        
        # Solve the issue
        print("\n" + "=" * 60)
        solution = self.solve_github_issue(issue_number, file_paths, create_pr)
        
        # Display solution
        print("\n" + "=" * 60)
        print("📊 SOLUTION SUMMARY")
        print("=" * 60)
        print(f"\n📋 Analysis:\n{solution.analysis}")
        print(f"\n💡 Fix Strategy:\n{solution.fix_strategy}")
        print(f"\n📝 Commit Message:\n{solution.commit_message}")
        print(f"\n🔧 Files Changed: {', '.join(solution.files_changed)}")
        print(f"\n✅ Confidence Score: {solution.confidence_score:.2%}")
        
        # Ask to save
        save_input = input("\n💾 Save solution to file? (y/n): ")
        if save_input.lower() == "y":
            filename = input("Enter filename (default: solution.json): ") or "solution.json"
            with open(filename, "w") as f:
                json.dump(solution.model_dump(), f, indent=2)
            print(f"✅ Solution saved to {filename}")


def main():
    """Main entry point."""
    import sys
    
    agent = GitHubIssueSolverAgent()
    
    if len(sys.argv) > 1:
        # Command-line mode
        issue_number = int(sys.argv[1])
        file_paths = sys.argv[2:] if len(sys.argv) > 2 else None
        
        solution = agent.solve_github_issue(issue_number, file_paths, create_pr=False)
        
        # Print solution as JSON
        print("\n" + "=" * 60)
        print("SOLUTION (JSON)")
        print("=" * 60)
        print(json.dumps(solution.model_dump(), indent=2))
    else:
        # Interactive mode
        agent.interactive_solve()


if __name__ == "__main__":
    main()


