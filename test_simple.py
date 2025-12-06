"""Simple local test without GitHub integration."""

from agent import GitHubIssueSolverAgent
import json

def test_basic_issue():
    """Test with a simple division by zero bug."""
    print("\n" + "="*60)
    print("🧪 Testing GitHub Issue Solver Agent Locally")
    print("="*60 + "\n")
    
    # Create agent with Orchestrate
    print("🤖 Initializing WatsonX Orchestrate Agent...")
    agent = GitHubIssueSolverAgent(use_orchestrate=True)
    print("✅ Agent initialized!\n")
    
    # Define a simple test issue
    issue = {
        "issue_title": "Bug: Division by zero error",
        "issue_body": """
        The calculator application crashes when attempting to divide by zero.
        
        **Steps to reproduce:**
        1. Open calculator
        2. Enter: 10 / 0
        3. Application crashes
        
        **Expected behavior:**
        Should display an error message: "Cannot divide by zero"
        
        **Actual behavior:**
        Application crashes with ZeroDivisionError
        """,
        "file_contexts": [
            {
                "filename": "calculator.py",
                "content": """
def divide(a, b):
    \"\"\"Divide two numbers.\"\"\"
    return a / b

def calculate(operation, a, b):
    \"\"\"Perform calculation based on operation.\"\"\"
    if operation == 'divide':
        return divide(a, b)
    elif operation == 'add':
        return a + b
    elif operation == 'subtract':
        return a - b
    elif operation == 'multiply':
        return a * b
    else:
        raise ValueError(f"Unknown operation: {operation}")

def main():
    # Example usage
    result = calculate('divide', 10, 0)  # This will crash!
    print(f"Result: {result}")

if __name__ == "__main__":
    main()
"""
            }
        ]
    }
    
    # Solve the issue
    print("🔍 Analyzing issue and generating solution...")
    print("This may take 30-60 seconds...\n")
    
    try:
        solution = agent.solve_issue_from_json(issue)
        
        # Display results
        print("\n" + "="*60)
        print("✅ SOLUTION GENERATED SUCCESSFULLY!")
        print("="*60 + "\n")
        
        print("📋 ROOT CAUSE ANALYSIS:")
        print("-" * 60)
        print(solution.analysis)
        print()
        
        print("💡 FIX STRATEGY:")
        print("-" * 60)
        print(solution.fix_strategy)
        print()
        
        print("🔧 CODE PATCH:")
        print("-" * 60)
        print(solution.patch)
        print()
        
        print("📝 COMMIT MESSAGE:")
        print("-" * 60)
        print(solution.commit_message)
        print()
        
        print("📄 PR DESCRIPTION (Preview):")
        print("-" * 60)
        print(solution.pr_description[:300] + "...")
        print()
        
        print("📊 METADATA:")
        print("-" * 60)
        print(f"Files Changed: {', '.join(solution.files_changed)}")
        print(f"Confidence Score: {solution.confidence_score:.2%}")
        print()
        
        # Save to file
        output_file = "test_solution.json"
        with open(output_file, "w") as f:
            json.dump(solution.model_dump(), f, indent=2)
        
        print(f"💾 Full solution saved to: {output_file}")
        print()
        print("="*60)
        print("🎉 LOCAL TEST COMPLETED SUCCESSFULLY!")
        print("="*60)
        
        return True
        
    except Exception as e:
        print("\n" + "="*60)
        print("❌ ERROR OCCURRED")
        print("="*60)
        print(f"\nError: {str(e)}")
        print("\nTroubleshooting tips:")
        print("1. Check that .env file exists with valid credentials")
        print("2. Verify WatsonX API key is correct")
        print("3. Ensure internet connection is active")
        print("4. Check that all dependencies are installed")
        print("\nRun: python -c 'from config import config; config.validate()'")
        return False


if __name__ == "__main__":
    success = test_basic_issue()
    exit(0 if success else 1)


