"""Example usage of GitHub Issue Solver Agent."""

import json
from agent import GitHubIssueSolverAgent
from models import IssueInput, FileContext


def example_1_json_input():
    """Example 1: Solve issue from JSON input."""
    print("\n" + "="*60)
    print("Example 1: Solving issue from JSON input")
    print("="*60 + "\n")
    
    # Create agent
    agent = GitHubIssueSolverAgent()
    
    # Define issue input
    issue_json = {
        "issue_title": "Bug: Application crashes on startup",
        "issue_body": """
        The application crashes immediately after startup with the following error:
        
        ```
        TypeError: Cannot read property 'config' of undefined
        ```
        
        This happens when trying to initialize the database connection.
        """,
        "file_contexts": [
            {
                "filename": "src/database.py",
                "content": """
import os
from sqlalchemy import create_engine

def init_database():
    config = None  # Bug: config is not loaded
    db_url = config['database_url']
    engine = create_engine(db_url)
    return engine
"""
            }
        ]
    }
    
    # Solve the issue
    solution = agent.solve_issue_from_json(issue_json)
    
    # Print solution
    print("✅ Solution generated!\n")
    print(json.dumps(solution.model_dump(), indent=2))


def example_2_github_issue():
    """Example 2: Solve GitHub issue by number."""
    print("\n" + "="*60)
    print("Example 2: Solving GitHub issue by number")
    print("="*60 + "\n")
    
    # Create agent
    agent = GitHubIssueSolverAgent()
    
    # Solve issue #42 with specific file contexts
    solution = agent.solve_github_issue(
        issue_number=42,
        file_paths=[
            "src/main.py",
            "src/utils.py"
        ],
        create_pr=False  # Set to True to automatically create PR
    )
    
    print("✅ Solution generated!\n")
    print(f"Analysis: {solution.analysis}\n")
    print(f"Fix Strategy: {solution.fix_strategy}\n")
    print(f"Commit Message: {solution.commit_message}\n")


def example_3_create_pr():
    """Example 3: Solve issue and create PR automatically."""
    print("\n" + "="*60)
    print("Example 3: Solving issue and creating PR")
    print("="*60 + "\n")
    
    # Create agent
    agent = GitHubIssueSolverAgent()
    
    # Solve issue and create PR
    solution = agent.solve_github_issue(
        issue_number=42,
        file_paths=["src/main.py"],
        create_pr=True,  # Automatically create PR
        branch_name="fix/issue-42-custom-branch"
    )
    
    print("✅ Solution generated and PR created!\n")


def example_4_batch_processing():
    """Example 4: Batch process multiple issues."""
    print("\n" + "="*60)
    print("Example 4: Batch processing multiple issues")
    print("="*60 + "\n")
    
    # Create agent
    agent = GitHubIssueSolverAgent()
    
    # Solve multiple issues
    solutions = agent.batch_solve_issues(
        issue_numbers=[42, 43, 44],
        file_paths=["src/main.py", "src/utils.py"],
        create_prs=False
    )
    
    print(f"\n✅ Processed {len(solutions)} issues!")


def example_5_export_to_json():
    """Example 5: Solve issue and export to JSON."""
    print("\n" + "="*60)
    print("Example 5: Solving issue and exporting to JSON")
    print("="*60 + "\n")
    
    # Create agent
    agent = GitHubIssueSolverAgent()
    
    # Define issue
    issue_json = {
        "issue_title": "Feature: Add logging to API endpoints",
        "issue_body": "We need to add proper logging to all API endpoints for debugging.",
        "file_contexts": [
            {
                "filename": "src/api.py",
                "content": """
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/api/users')
def get_users():
    users = fetch_users()
    return jsonify(users)
"""
            }
        ]
    }
    
    # Solve and export
    output_file = agent.solve_and_export_json(issue_json, "solution_output.json")
    print(f"✅ Solution exported to: {output_file}")


def example_6_custom_workflow():
    """Example 6: Custom workflow with manual steps."""
    print("\n" + "="*60)
    print("Example 6: Custom workflow")
    print("="*60 + "\n")
    
    from watsonx_client import WatsonXClient
    from github_client import GitHubClient
    
    # Initialize clients
    watsonx = WatsonXClient()
    github = GitHubClient()
    
    # Step 1: Fetch issue
    issue_input = github.fetch_issue(42)
    print(f"📋 Issue: {issue_input.issue_title}")
    
    # Step 2: Add file contexts
    issue_input = github.add_file_contexts(
        issue_input,
        ["src/main.py", "src/config.py"]
    )
    print(f"📁 Added {len(issue_input.file_contexts)} file contexts")
    
    # Step 3: Analyze issue
    analysis = watsonx.analyze_issue(issue_input)
    print(f"\n🔍 Analysis:\n{analysis}")
    
    # Step 4: Generate fix strategy
    fix_strategy = watsonx.generate_fix_strategy(issue_input, analysis)
    print(f"\n💡 Fix Strategy:\n{fix_strategy}")
    
    # Step 5: Generate patch
    patch = watsonx.generate_code_patch(issue_input, analysis, fix_strategy)
    print(f"\n🔧 Patch generated ({len(patch)} characters)")
    
    # Step 6: Create branch and apply patch
    branch_name = "fix/issue-42-manual"
    github.create_branch(branch_name)
    
    commit_message = watsonx.generate_commit_message(
        issue_input,
        fix_strategy,
        ["src/main.py"]
    )
    
    github.apply_patch_to_branch(branch_name, patch, commit_message)
    print(f"\n✅ Patch applied to branch: {branch_name}")


if __name__ == "__main__":
    # Run examples
    print("\n🤖 GitHub Issue Solver Agent - Examples\n")
    
    # Uncomment the example you want to run:
    
    example_1_json_input()
    # example_2_github_issue()
    # example_3_create_pr()
    # example_4_batch_processing()
    # example_5_export_to_json()
    # example_6_custom_workflow()


