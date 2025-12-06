"""Example usage of WatsonX Orchestrate Agent Development Kit."""

import json
from agent import GitHubIssueSolverAgent
from watsonx_orchestrate_agent import WatsonXOrchestrateAgent
from models import IssueInput, FileContext


def example_1_orchestrate_basic():
    """Example 1: Basic usage with Orchestrate Agent."""
    print("\n" + "="*60)
    print("Example 1: Using WatsonX Orchestrate Agent")
    print("="*60 + "\n")
    
    # Create agent with Orchestrate enabled (default)
    agent = GitHubIssueSolverAgent(use_orchestrate=True)
    
    # Define issue
    issue_json = {
        "issue_title": "Bug: Division by zero error",
        "issue_body": """
        The calculator crashes when trying to divide by zero.
        
        Steps to reproduce:
        1. Open calculator
        2. Enter: 10 / 0
        3. App crashes
        
        Expected: Should show error message
        Actual: Application crashes
        """,
        "file_contexts": [
            {
                "filename": "calculator.py",
                "content": """
def divide(a, b):
    \"\"\"Divide two numbers.\"\"\"
    return a / b

def calculate(operation, a, b):
    if operation == 'divide':
        return divide(a, b)
    # other operations...
"""
            }
        ]
    }
    
    # Solve the issue
    solution = agent.solve_issue_from_json(issue_json)
    
    # Print solution
    print("\n✅ Solution Generated!\n")
    print(f"📋 Analysis:\n{solution.analysis}\n")
    print(f"💡 Fix Strategy:\n{solution.fix_strategy}\n")
    print(f"🔧 Patch:\n{solution.patch}\n")
    print(f"📝 Commit Message:\n{solution.commit_message}\n")


def example_2_orchestrate_vs_basic():
    """Example 2: Compare Orchestrate vs Basic client."""
    print("\n" + "="*60)
    print("Example 2: Orchestrate vs Basic Comparison")
    print("="*60 + "\n")
    
    issue_json = {
        "issue_title": "Feature: Add input validation",
        "issue_body": "Need to add validation for user inputs",
        "file_contexts": [
            {
                "filename": "app.py",
                "content": "def process_input(data):\n    return data.upper()"
            }
        ]
    }
    
    # Using Orchestrate Agent
    print("🤖 Using WatsonX Orchestrate Agent...")
    agent_orchestrate = GitHubIssueSolverAgent(use_orchestrate=True)
    solution_orchestrate = agent_orchestrate.solve_issue_from_json(issue_json)
    print(f"✅ Orchestrate Solution: {len(solution_orchestrate.patch)} chars\n")
    
    # Using Basic Client
    print("🔧 Using Basic WatsonX Client...")
    agent_basic = GitHubIssueSolverAgent(use_orchestrate=False)
    solution_basic = agent_basic.solve_issue_from_json(issue_json)
    print(f"✅ Basic Solution: {len(solution_basic.patch)} chars\n")


def example_3_orchestrate_agent_direct():
    """Example 3: Direct usage of Orchestrate Agent."""
    print("\n" + "="*60)
    print("Example 3: Direct Orchestrate Agent Usage")
    print("="*60 + "\n")
    
    # Create orchestrate agent directly
    orchestrate_agent = WatsonXOrchestrateAgent()
    
    # Define issue
    issue_input = IssueInput(
        issue_title="Bug: Memory leak in loop",
        issue_body="Application memory grows indefinitely in the main loop",
        file_contexts=[
            FileContext(
                filename="main.py",
                content="""
def main_loop():
    data = []
    while True:
        item = fetch_data()
        data.append(item)  # Never cleared!
        process(item)
""",
                language="python"
            )
        ]
    )
    
    # Solve using step-by-step method
    print("🔍 Solving with step-by-step execution...\n")
    solution = orchestrate_agent.solve_issue_step_by_step(issue_input)
    
    print("\n✅ Solution Generated!")
    print(f"Files Changed: {', '.join(solution.files_changed)}")
    print(f"Confidence: {solution.confidence_score:.2%}")


def example_4_orchestrate_with_github():
    """Example 4: Orchestrate Agent with GitHub integration."""
    print("\n" + "="*60)
    print("Example 4: Orchestrate Agent + GitHub")
    print("="*60 + "\n")
    
    # Create agent with orchestrate
    agent = GitHubIssueSolverAgent(use_orchestrate=True)
    
    # Solve GitHub issue
    try:
        solution = agent.solve_github_issue(
            issue_number=42,
            file_paths=["src/main.py", "src/utils.py"],
            create_pr=False  # Set to True to create PR
        )
        
        print("\n✅ GitHub Issue Solved!")
        print(f"Analysis: {solution.analysis[:100]}...")
        print(f"Files Changed: {len(solution.files_changed)}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Note: Make sure GitHub credentials are configured")


def example_5_orchestrate_tools():
    """Example 5: Understanding Orchestrate Agent Tools."""
    print("\n" + "="*60)
    print("Example 5: Orchestrate Agent Tools")
    print("="*60 + "\n")
    
    # Create orchestrate agent
    orchestrate_agent = WatsonXOrchestrateAgent()
    
    # List available tools
    print("🛠️  Available Tools in Orchestrate Agent:\n")
    for i, tool in enumerate(orchestrate_agent.tools, 1):
        print(f"{i}. {tool.name}")
        print(f"   Description: {tool.description.strip()[:80]}...")
        print()
    
    print(f"Total Tools: {len(orchestrate_agent.tools)}")
    print("\nThese tools are used by the agent to solve issues step-by-step.")


def example_6_orchestrate_custom_workflow():
    """Example 6: Custom workflow with Orchestrate Agent."""
    print("\n" + "="*60)
    print("Example 6: Custom Orchestrate Workflow")
    print("="*60 + "\n")
    
    orchestrate_agent = WatsonXOrchestrateAgent()
    
    # Step 1: Analyze only
    print("Step 1: Analysis Phase")
    analysis_input = json.dumps({
        "issue_title": "Performance issue in API",
        "issue_body": "API response time is too slow",
        "file_contexts": [{
            "filename": "api.py",
            "content": "def get_data():\n    return fetch_all_records()"
        }]
    })
    
    analysis = orchestrate_agent._analyze_issue_tool(analysis_input)
    print(f"✅ Analysis: {analysis[:100]}...\n")
    
    # Step 2: Generate strategy
    print("Step 2: Strategy Phase")
    strategy_input = json.dumps({
        "issue_title": "Performance issue in API",
        "analysis": analysis,
        "file_contexts": "api.py with fetch_all_records()"
    })
    
    strategy = orchestrate_agent._generate_fix_strategy_tool(strategy_input)
    print(f"✅ Strategy: {strategy[:100]}...\n")
    
    print("Custom workflow completed!")


def example_7_orchestrate_batch():
    """Example 7: Batch processing with Orchestrate."""
    print("\n" + "="*60)
    print("Example 7: Batch Processing with Orchestrate")
    print("="*60 + "\n")
    
    agent = GitHubIssueSolverAgent(use_orchestrate=True)
    
    issues = [
        {
            "issue_title": "Bug 1: Null pointer",
            "issue_body": "App crashes on null",
            "file_contexts": []
        },
        {
            "issue_title": "Bug 2: Memory leak",
            "issue_body": "Memory grows over time",
            "file_contexts": []
        },
        {
            "issue_title": "Feature: Add logging",
            "issue_body": "Need better logging",
            "file_contexts": []
        }
    ]
    
    solutions = []
    for i, issue in enumerate(issues, 1):
        print(f"\n🔄 Processing issue {i}/{len(issues)}...")
        try:
            solution = agent.solve_issue_from_json(issue)
            solutions.append(solution)
            print(f"✅ Issue {i} solved!")
        except Exception as e:
            print(f"❌ Issue {i} failed: {e}")
    
    print(f"\n✅ Batch complete! Solved {len(solutions)}/{len(issues)} issues")


if __name__ == "__main__":
    print("\n🤖 WatsonX Orchestrate Agent Development Kit - Examples\n")
    
    # Run examples (uncomment the ones you want to try)
    
    example_1_orchestrate_basic()
    # example_2_orchestrate_vs_basic()
    # example_3_orchestrate_agent_direct()
    # example_4_orchestrate_with_github()
    # example_5_orchestrate_tools()
    # example_6_orchestrate_custom_workflow()
    # example_7_orchestrate_batch()
    
    print("\n" + "="*60)
    print("Examples completed!")
    print("="*60 + "\n")


