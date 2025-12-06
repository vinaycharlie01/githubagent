# 🧪 Local Testing Guide

Complete guide to test the GitHub Issue Solver Agent locally on your machine.

## 📋 Prerequisites

Before testing, ensure you have:
- ✅ Python 3.9 or higher
- ✅ pip (Python package manager)
- ✅ Git installed
- ✅ IBM WatsonX account and API key
- ✅ GitHub account and Personal Access Token

## 🚀 Step-by-Step Setup

### Step 1: Clone and Setup Environment

```bash
# Navigate to the project directory
cd watsonxagent

# Create a virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
# venv\Scripts\activate

# Verify Python version
python --version  # Should be 3.9+
```

### Step 2: Install Dependencies

```bash
# Install all required packages
pip install -r requirements.txt

# Verify installation
pip list | grep ibm-watsonx-ai
pip list | grep langchain
pip list | grep PyGithub
```

### Step 3: Configure Credentials

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env with your credentials
nano .env  # or use any text editor
```

**Required credentials in `.env`:**

```env
# WatsonX Configuration
WATSONX_API_KEY=your_actual_api_key_here
WATSONX_PROJECT_ID=your_actual_project_id_here
WATSONX_URL=https://us-south.ml.cloud.ibm.com

# GitHub Configuration (for GitHub integration tests)
GITHUB_TOKEN=your_github_token_here
GITHUB_REPO_OWNER=your_github_username
GITHUB_REPO_NAME=your_test_repo_name

# Model Configuration
MODEL_ID=ibm/granite-13b-chat-v2
TEMPERATURE=0.1
MAX_TOKENS=4000
```

**How to get credentials:**

1. **WatsonX API Key:**
   - Go to [IBM Cloud](https://cloud.ibm.com)
   - Navigate to WatsonX.ai
   - Create or select a project
   - Go to "Manage" → "Access (IAM)" → "API keys"
   - Create new API key

2. **WatsonX Project ID:**
   - In WatsonX.ai, open your project
   - Click on "Manage" tab
   - Copy the Project ID

3. **GitHub Token:**
   - Go to [GitHub Settings](https://github.com/settings/tokens)
   - Click "Generate new token (classic)"
   - Select scopes: `repo`, `workflow`
   - Generate and copy token

### Step 4: Verify Configuration

```bash
# Test configuration
python -c "from config import config; config.validate(); print('✅ Configuration valid!')"
```

## 🧪 Test Methods

### Method 1: Simple JSON Test (No GitHub Required)

Create a test file `test_simple.py`:

```python
from agent import GitHubIssueSolverAgent

# Create agent
agent = GitHubIssueSolverAgent(use_orchestrate=True)

# Simple test issue
issue = {
    "issue_title": "Bug: Division by zero error",
    "issue_body": "The calculator crashes when dividing by zero",
    "file_contexts": [
        {
            "filename": "calculator.py",
            "content": """
def divide(a, b):
    return a / b

def main():
    result = divide(10, 0)
    print(result)
"""
        }
    ]
}

# Solve the issue
print("🔍 Solving issue...")
solution = agent.solve_issue_from_json(issue)

# Print results
print("\n✅ Solution Generated!\n")
print(f"📋 Analysis:\n{solution.analysis}\n")
print(f"💡 Fix Strategy:\n{solution.fix_strategy}\n")
print(f"🔧 Patch Preview:\n{solution.patch[:200]}...\n")
print(f"📝 Commit Message:\n{solution.commit_message}\n")
```

Run the test:
```bash
python test_simple.py
```

### Method 2: Using Example Scripts

```bash
# Test with orchestrate examples
python example_orchestrate_usage.py

# Test with basic examples
python example_usage.py
```

### Method 3: Interactive CLI Mode

```bash
# Start interactive mode
python agent.py

# Follow the prompts:
# 1. Enter issue number (or use test data)
# 2. Enter file paths (optional)
# 3. Choose whether to create PR
```

### Method 4: Direct Command Line

```bash
# Test with mock issue number (won't actually fetch from GitHub)
python agent.py 42 src/main.py
```

### Method 5: Unit Tests

```bash
# Run all tests
pytest tests/ -v

# Run specific test
pytest tests/test_agent.py::TestGitHubIssueSolverAgent::test_solve_issue_from_json -v

# Run with coverage
pytest --cov=. tests/
```

## 🎯 Quick Test Scenarios

### Scenario 1: Test Orchestrate Agent Only

```python
# test_orchestrate.py
from watsonx_orchestrate_agent import WatsonXOrchestrateAgent
from models import IssueInput, FileContext

agent = WatsonXOrchestrateAgent()

issue = IssueInput(
    issue_title="Test Issue",
    issue_body="This is a test",
    file_contexts=[
        FileContext(
            filename="test.py",
            content="print('hello')",
            language="python"
        )
    ]
)

# Test step-by-step execution
solution = agent.solve_issue_step_by_step(issue)
print(f"✅ Analysis: {solution.analysis[:100]}...")
```

Run:
```bash
python test_orchestrate.py
```

### Scenario 2: Test Without GitHub Integration

```python
# test_no_github.py
from agent import GitHubIssueSolverAgent

# Use orchestrate agent
agent = GitHubIssueSolverAgent(use_orchestrate=True)

# Test with simple issue
issue = {
    "issue_title": "Add error handling",
    "issue_body": "Need to add try-catch blocks",
    "file_contexts": [
        {
            "filename": "app.py",
            "content": "def process():\n    data = fetch_data()\n    return data"
        }
    ]
}

solution = agent.solve_issue_from_json(issue)
print(f"✅ Generated patch with {len(solution.patch)} characters")
```

Run:
```bash
python test_no_github.py
```

### Scenario 3: Test Basic vs Orchestrate

```python
# test_comparison.py
from agent import GitHubIssueSolverAgent
import time

issue = {
    "issue_title": "Fix bug",
    "issue_body": "There's a bug in the code",
    "file_contexts": [{"filename": "test.py", "content": "x = 1"}]
}

# Test Orchestrate
print("Testing Orchestrate Agent...")
start = time.time()
agent_orch = GitHubIssueSolverAgent(use_orchestrate=True)
solution_orch = agent_orch.solve_issue_from_json(issue)
time_orch = time.time() - start
print(f"✅ Orchestrate: {time_orch:.2f}s")

# Test Basic
print("\nTesting Basic Client...")
start = time.time()
agent_basic = GitHubIssueSolverAgent(use_orchestrate=False)
solution_basic = agent_basic.solve_issue_from_json(issue)
time_basic = time.time() - start
print(f"✅ Basic: {time_basic:.2f}s")

print(f"\nSpeed difference: {time_orch/time_basic:.2f}x")
```

Run:
```bash
python test_comparison.py
```

## 🐛 Troubleshooting

### Issue: "ModuleNotFoundError"

**Solution:**
```bash
# Ensure virtual environment is activated
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: "WATSONX_API_KEY is required"

**Solution:**
```bash
# Check .env file exists
ls -la .env

# Verify content
cat .env | grep WATSONX_API_KEY

# If missing, copy from example
cp .env.example .env
# Then edit with your credentials
```

### Issue: "Connection timeout" or "API error"

**Solution:**
```bash
# Test WatsonX connection
python -c "
from ibm_watsonx_ai import Credentials, APIClient
from config import config
creds = Credentials(url=config.watsonx.url, api_key=config.watsonx.api_key)
client = APIClient(creds)
print('✅ WatsonX connection successful!')
"
```

### Issue: "GitHub API rate limit"

**Solution:**
```bash
# Check rate limit
curl -H "Authorization: token YOUR_GITHUB_TOKEN" \
  https://api.github.com/rate_limit

# Use test mode without GitHub
python test_simple.py  # Uses JSON input only
```

### Issue: "LangChain import error"

**Solution:**
```bash
# Update LangChain
pip install --upgrade langchain langchain-ibm

# Verify version
python -c "import langchain; print(langchain.__version__)"
```

## 📊 Validation Checklist

Before considering testing complete, verify:

- [ ] Configuration loads without errors
- [ ] Simple JSON test works
- [ ] Orchestrate agent initializes
- [ ] Basic client works
- [ ] Solution contains all required fields
- [ ] Patch is in unified diff format
- [ ] Commit message follows conventions
- [ ] No API errors in logs

## 🎓 Testing Best Practices

### 1. Start Simple
```bash
# Begin with the simplest test
python test_simple.py
```

### 2. Test Incrementally
```bash
# Test each component separately
python -c "from config import config; print('Config OK')"
python -c "from models import IssueInput; print('Models OK')"
python -c "from watsonx_orchestrate_agent import WatsonXOrchestrateAgent; print('Agent OK')"
```

### 3. Use Mock Data
```python
# Don't rely on real GitHub issues for initial testing
# Use hardcoded test data instead
test_issue = {
    "issue_title": "Test",
    "issue_body": "Test body",
    "file_contexts": [...]
}
```

### 4. Check Logs
```bash
# Enable verbose logging
export PYTHONUNBUFFERED=1
python agent.py 2>&1 | tee test.log
```

### 5. Test Both Modes
```python
# Always test both orchestrate and basic
for use_orchestrate in [True, False]:
    agent = GitHubIssueSolverAgent(use_orchestrate=use_orchestrate)
    # ... test code
```

## 🚀 Quick Test Commands

```bash
# Full test suite
pytest tests/ -v

# Quick smoke test
python -c "from agent import GitHubIssueSolverAgent; agent = GitHubIssueSolverAgent(); print('✅ Agent initialized')"

# Test configuration
python -c "from config import config; config.validate(); print('✅ Config valid')"

# Test orchestrate agent
python example_orchestrate_usage.py

# Interactive test
python agent.py
```

## 📝 Sample Test Output

Expected output from successful test:

```
🤖 Initializing WatsonX Orchestrate Agent Development Kit...
🔍 Step 1: Analyzing issue...
💡 Step 2: Generating fix strategy...
🔧 Step 3: Generating code patch...
📝 Step 4: Generating commit message...
📄 Step 5: Generating PR description...
✅ Solution generated successfully!

📋 Analysis:
The issue is caused by division by zero without proper error handling...

💡 Fix Strategy:
Add input validation to check for zero divisor before performing division...

🔧 Patch:
--- a/calculator.py
+++ b/calculator.py
@@ -1,2 +1,5 @@
 def divide(a, b):
+    if b == 0:
+        raise ValueError("Cannot divide by zero")
     return a / b
```

## 🎯 Next Steps After Testing

Once local testing is successful:

1. **Test with Real GitHub Issues**
   ```bash
   # Set up GitHub credentials in .env
   # Then test with actual issue
   python agent.py 42
   ```

2. **Deploy to Production**
   ```bash
   # Build Docker image
   docker build -t github-issue-solver .
   
   # Run container
   docker-compose up
   ```

3. **Set Up CI/CD**
   - Add GitHub Actions workflow
   - Automate testing
   - Deploy automatically

## 📚 Additional Resources

- [WatsonX Documentation](https://www.ibm.com/docs/en/watsonx)
- [LangChain Docs](https://python.langchain.com/)
- [PyGithub Docs](https://pygithub.readthedocs.io/)
- [ORCHESTRATE_GUIDE.md](ORCHESTRATE_GUIDE.md)
- [QUICKSTART.md](QUICKSTART.md)

---

**Happy Testing! 🧪**


