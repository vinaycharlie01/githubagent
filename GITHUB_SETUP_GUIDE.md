# 🐙 GitHub Setup Guide

Complete guide to set up GitHub for testing the GitHub Issue Solver Agent.

## 🎯 What You Need

To test the agent with real GitHub issues, you need:

1. **A GitHub account** (free)
2. **A test repository** (to create issues and PRs)
3. **A Personal Access Token** (for API access)

## 📋 Two Setup Options

### Option A: Test Without GitHub (Recommended for Beginners)

You can test the agent **without any GitHub setup** using JSON input:

```python
# No GitHub required!
from agent import GitHubIssueSolverAgent

agent = GitHubIssueSolverAgent()
solution = agent.solve_issue_from_json({
    "issue_title": "Bug: Division by zero",
    "issue_body": "App crashes when dividing by zero",
    "file_contexts": [...]
})
```

**Run:** `python test_simple.py` (no GitHub needed)

### Option B: Test With GitHub Integration

For full functionality (fetching issues, creating PRs), you need GitHub setup.

## 🚀 Step-by-Step GitHub Setup

### Step 1: Create a Test Repository

1. **Go to GitHub:** [https://github.com](https://github.com)
2. **Sign in** to your account (or create one)
3. **Click the "+" icon** in top-right corner
4. **Select "New repository"**

**Repository Settings:**
```
Repository name: test-issue-solver
Description: Test repository for GitHub Issue Solver Agent
Visibility: ✅ Public (or Private if you prefer)
Initialize with:
  ✅ Add a README file
  ✅ Add .gitignore (choose Python)
  ⬜ Choose a license (optional)
```

5. **Click "Create repository"**

### Step 2: Add Sample Code Files

Create some sample files to test with:

1. **Go to your repository**
2. **Click "Add file" → "Create new file"**

**File 1: `calculator.py`**
```python
def divide(a, b):
    """Divide two numbers."""
    return a / b

def calculate(operation, a, b):
    """Perform calculation."""
    if operation == 'divide':
        return divide(a, b)
    elif operation == 'add':
        return a + b
    return None

def main():
    result = calculate('divide', 10, 0)  # Bug: will crash!
    print(f"Result: {result}")

if __name__ == "__main__":
    main()
```

**File 2: `utils.py`**
```python
def fetch_data():
    """Fetch data from source."""
    data = []
    # TODO: Add error handling
    return data

def process_data(data):
    """Process the data."""
    # TODO: Add validation
    return data
```

**File 3: `app.py`**
```python
from calculator import calculate
from utils import fetch_data, process_data

def main():
    """Main application."""
    data = fetch_data()
    processed = process_data(data)
    result = calculate('divide', 10, 2)
    print(f"Result: {result}")

if __name__ == "__main__":
    main()
```

### Step 3: Create Test Issues

Create some sample issues to test the agent:

1. **Go to "Issues" tab** in your repository
2. **Click "New issue"**

**Issue 1: Bug Report**
```
Title: Bug: Division by zero error

Description:
The calculator crashes when attempting to divide by zero.

**Steps to reproduce:**
1. Run the calculator
2. Try to divide any number by 0
3. Application crashes

**Expected behavior:**
Should display error message: "Cannot divide by zero"

**Actual behavior:**
Application crashes with ZeroDivisionError

**File:** calculator.py
**Line:** 3

Labels: bug, high-priority
```

**Issue 2: Feature Request**
```
Title: Feature: Add input validation

Description:
Need to add input validation to prevent invalid operations.

**Requirements:**
- Validate inputs are numbers
- Check for division by zero
- Handle edge cases

**Files affected:**
- calculator.py
- utils.py

Labels: enhancement
```

**Issue 3: Code Quality**
```
Title: Add error handling to data processing

Description:
The data processing functions lack proper error handling.

**Tasks:**
- [ ] Add try-catch blocks
- [ ] Validate input data
- [ ] Add logging

**File:** utils.py

Labels: code-quality
```

3. **Click "Submit new issue"** for each

### Step 4: Create Personal Access Token

1. **Go to GitHub Settings:**
   - Click your profile picture (top-right)
   - Select **"Settings"**

2. **Navigate to Developer Settings:**
   - Scroll down to **"Developer settings"** (bottom of left sidebar)
   - Click **"Personal access tokens"**
   - Select **"Tokens (classic)"**

3. **Generate New Token:**
   - Click **"Generate new token"** → **"Generate new token (classic)"**
   
4. **Configure Token:**
   ```
   Note: GitHub Issue Solver Agent
   Expiration: 90 days (or custom)
   
   Select scopes:
   ✅ repo (Full control of private repositories)
      ✅ repo:status
      ✅ repo_deployment
      ✅ public_repo
      ✅ repo:invite
      ✅ security_events
   ✅ workflow (Update GitHub Action workflows)
   ```

5. **Generate and Copy:**
   - Click **"Generate token"**
   - **Copy the token immediately** (you won't see it again!)
   - Token looks like: `ghp_1234567890abcdefghijklmnopqrstuvwxyz`

### Step 5: Configure .env File

Update your `.env` file with GitHub credentials:

```env
# WatsonX Configuration
WATSONX_API_KEY=your_watsonx_api_key
WATSONX_PROJECT_ID=your_project_id
WATSONX_URL=https://us-south.ml.cloud.ibm.com

# GitHub Configuration
GITHUB_TOKEN=ghp_your_actual_token_here
GITHUB_REPO_OWNER=your_github_username
GITHUB_REPO_NAME=test-issue-solver

# Model Configuration
MODEL_ID=ibm/granite-13b-chat-v2
TEMPERATURE=0.1
MAX_TOKENS=4000
```

**Example:**
```env
GITHUB_TOKEN=ghp_1234567890abcdefghijklmnopqrstuvwxyz
GITHUB_REPO_OWNER=johndoe
GITHUB_REPO_NAME=test-issue-solver
```

## 🧪 Test GitHub Integration

### Test 1: Fetch Issue

```python
from agent import GitHubIssueSolverAgent

agent = GitHubIssueSolverAgent(use_orchestrate=True)

# Fetch and solve issue #1
solution = agent.solve_github_issue(
    issue_number=1,
    file_paths=["calculator.py"],
    create_pr=False  # Don't create PR yet
)

print(f"Analysis: {solution.analysis}")
print(f"Patch: {solution.patch}")
```

### Test 2: Create Pull Request

```python
from agent import GitHubIssueSolverAgent

agent = GitHubIssueSolverAgent(use_orchestrate=True)

# Solve issue and create PR automatically
solution = agent.solve_github_issue(
    issue_number=1,
    file_paths=["calculator.py"],
    create_pr=True  # ✅ Creates PR automatically
)

print("PR created! Check your repository.")
```

### Test 3: Batch Processing

```python
from agent import GitHubIssueSolverAgent

agent = GitHubIssueSolverAgent(use_orchestrate=True)

# Solve multiple issues
solutions = agent.batch_solve_issues(
    issue_numbers=[1, 2, 3],
    file_paths=["calculator.py", "utils.py"],
    create_prs=False
)

print(f"Solved {len(solutions)} issues!")
```

## 📊 Repository Structure

Your test repository should look like:

```
test-issue-solver/
├── README.md
├── .gitignore
├── calculator.py
├── utils.py
├── app.py
└── Issues:
    ├── #1: Bug: Division by zero error
    ├── #2: Feature: Add input validation
    └── #3: Add error handling
```

## 🎯 What the Agent Does

When you run the agent with GitHub integration:

1. **Fetches issue** from your repository
2. **Reads file contents** from the repository
3. **Analyzes** the issue and code
4. **Generates** a fix
5. **Creates a branch** (e.g., `fix/issue-1`)
6. **Applies the patch** to the branch
7. **Creates a Pull Request** with:
   - Professional title
   - Detailed description
   - Link to original issue
   - Code changes

## 🔒 Security Best Practices

### DO:
✅ Use a test repository (not production)
✅ Keep token secret
✅ Set token expiration
✅ Use minimal required scopes
✅ Revoke tokens when done testing

### DON'T:
❌ Use production repositories for testing
❌ Commit tokens to Git
❌ Share tokens publicly
❌ Use tokens with excessive permissions
❌ Leave unused tokens active

## 🐛 Troubleshooting

### Issue: "Repository not found"

**Solution:**
```bash
# Verify repository exists
curl -H "Authorization: token YOUR_TOKEN" \
  https://api.github.com/repos/USERNAME/REPO_NAME

# Check .env values
cat .env | grep GITHUB
```

### Issue: "Permission denied"

**Solution:**
- Verify token has `repo` scope
- Check repository visibility (public vs private)
- Ensure token hasn't expired

### Issue: "Rate limit exceeded"

**Solution:**
- Wait for rate limit to reset (1 hour)
- Check rate limit status:
```bash
curl -H "Authorization: token YOUR_TOKEN" \
  https://api.github.com/rate_limit
```

### Issue: "Branch already exists"

**Solution:**
- Delete the branch in GitHub
- Or use a different branch name:
```python
solution = agent.solve_github_issue(
    issue_number=1,
    branch_name="fix/issue-1-v2"
)
```

## 📝 Example Workflow

### Complete Test Workflow:

```bash
# 1. Create test repository on GitHub
# 2. Add sample files (calculator.py, utils.py)
# 3. Create test issues (#1, #2, #3)
# 4. Generate Personal Access Token
# 5. Configure .env file

# 6. Test without PR creation
python -c "
from agent import GitHubIssueSolverAgent
agent = GitHubIssueSolverAgent()
solution = agent.solve_github_issue(1, ['calculator.py'], False)
print('✅ Issue analyzed!')
"

# 7. Test with PR creation
python -c "
from agent import GitHubIssueSolverAgent
agent = GitHubIssueSolverAgent()
solution = agent.solve_github_issue(1, ['calculator.py'], True)
print('✅ PR created!')
"

# 8. Check your repository for the new PR!
```

## 🎓 Learning Path

### Beginner:
1. ✅ Test without GitHub (`python test_simple.py`)
2. ✅ Create test repository
3. ✅ Create sample issues
4. ✅ Test fetching issues (no PR)

### Intermediate:
1. ✅ Generate Personal Access Token
2. ✅ Configure GitHub integration
3. ✅ Test creating PRs
4. ✅ Review generated PRs

### Advanced:
1. ✅ Batch process multiple issues
2. ✅ Customize branch names
3. ✅ Integrate with CI/CD
4. ✅ Set up webhooks

## 📚 Additional Resources

- **GitHub Docs:** [Creating a repository](https://docs.github.com/en/repositories/creating-and-managing-repositories)
- **GitHub Tokens:** [Personal access tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token)
- **GitHub API:** [REST API documentation](https://docs.github.com/en/rest)

## ✅ Quick Checklist

Before testing with GitHub:
- [ ] GitHub account created
- [ ] Test repository created
- [ ] Sample code files added
- [ ] Test issues created
- [ ] Personal Access Token generated
- [ ] `.env` file configured with GitHub credentials
- [ ] Token has `repo` scope
- [ ] Repository name matches `.env`

## 🚀 Ready to Test!

**Without GitHub:**
```bash
python test_simple.py
```

**With GitHub:**
```bash
python agent.py 1 calculator.py
```

**Interactive mode:**
```bash
python agent.py
# Enter issue number when prompted
```

---

**Need help?** See [LOCAL_TESTING_GUIDE.md](LOCAL_TESTING_GUIDE.md) for more testing options!


