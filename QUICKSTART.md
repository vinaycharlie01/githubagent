# 🚀 Quick Start Guide

Get started with the GitHub Issue Solver Agent in 5 minutes!

## 📦 Step 1: Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd watsonxagent

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## 🔑 Step 2: Configuration

```bash
# Copy environment template
cp .env.example .env

# Edit .env with your credentials
nano .env  # or use your favorite editor
```

Required credentials:
- **WatsonX API Key**: Get from [IBM Cloud](https://cloud.ibm.com)
- **WatsonX Project ID**: From your WatsonX project
- **GitHub Token**: Create at [GitHub Settings > Developer settings > Personal access tokens](https://github.com/settings/tokens)

## 🎯 Step 3: Run Your First Example

### Option A: JSON Input (Simplest)

```python
from agent import GitHubIssueSolverAgent

agent = GitHubIssueSolverAgent()

issue = {
    "issue_title": "Bug: Division by zero error",
    "issue_body": "The app crashes when dividing by zero",
    "file_contexts": [
        {
            "filename": "calculator.py",
            "content": "def divide(a, b):\n    return a / b"
        }
    ]
}

solution = agent.solve_issue_from_json(issue)
print(solution.patch)
```

### Option B: GitHub Issue Number

```python
from agent import GitHubIssueSolverAgent

agent = GitHubIssueSolverAgent()

# Solve issue #42 from your repository
solution = agent.solve_github_issue(
    issue_number=42,
    file_paths=["src/main.py"],
    create_pr=False  # Set True to auto-create PR
)

print(f"Analysis: {solution.analysis}")
print(f"Fix: {solution.fix_strategy}")
```

### Option C: Command Line

```bash
# Interactive mode
python agent.py

# Direct mode
python agent.py 42 src/main.py
```

## 📊 Step 4: Review the Output

The agent returns a complete solution:

```json
{
  "analysis": "The function doesn't handle division by zero...",
  "fix_strategy": "Add a check for zero divisor...",
  "patch": "--- a/calculator.py\n+++ b/calculator.py\n...",
  "commit_message": "fix(calculator): handle division by zero\n\nAdds validation...",
  "pr_description": "## Summary\nFixed division by zero bug...",
  "confidence_score": 0.85,
  "files_changed": ["calculator.py"]
}
```

## 🔧 Step 5: Apply the Fix

### Manual Application

```bash
# Save patch to file
echo "$PATCH_CONTENT" > fix.patch

# Apply patch
git apply fix.patch

# Commit changes
git commit -m "fix(calculator): handle division by zero"
```

### Automatic PR Creation

```python
solution = agent.solve_github_issue(
    issue_number=42,
    file_paths=["src/main.py"],
    create_pr=True  # ✨ Automatically creates PR
)
```

## 🎓 Next Steps

### Learn More
- Read the full [README.md](README.md)
- Check [example_usage.py](example_usage.py) for more examples
- Review [API documentation](#)

### Advanced Features
- **Batch Processing**: Solve multiple issues at once
- **Custom Prompts**: Tailor the AI behavior
- **CI/CD Integration**: Automate issue resolution
- **Webhooks**: React to new issues automatically

### Common Use Cases

1. **Bug Fixes**
   ```python
   solution = agent.solve_github_issue(42, ["src/bug.py"])
   ```

2. **Feature Requests**
   ```python
   solution = agent.solve_github_issue(43, ["src/feature.py"])
   ```

3. **Code Improvements**
   ```python
   solution = agent.solve_github_issue(44, ["src/old_code.py"])
   ```

## 🐳 Docker Quick Start

```bash
# Build image
docker build -t github-issue-solver .

# Run with docker-compose
docker-compose up

# Or run directly
docker run -it --env-file .env github-issue-solver
```

## 🆘 Troubleshooting

### Issue: "WATSONX_API_KEY is required"
**Solution**: Make sure `.env` file exists and contains valid credentials

### Issue: "GitHub token invalid"
**Solution**: Generate a new token with `repo` scope

### Issue: "Module not found"
**Solution**: Activate virtual environment and reinstall dependencies
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Issue: "Patch failed to apply"
**Solution**: Review the patch manually and check for conflicts

## 💡 Tips

1. **Start Small**: Test with simple issues first
2. **Review Patches**: Always review before applying
3. **Use File Contexts**: Provide relevant files for better results
4. **Check Confidence**: Higher scores = better solutions
5. **Iterate**: Refine prompts for your specific needs

## 📚 Resources

- [WatsonX Documentation](https://www.ibm.com/docs/en/watsonx)
- [GitHub API Docs](https://docs.github.com/en/rest)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [Unified Diff Format](https://www.gnu.org/software/diffutils/manual/html_node/Unified-Format.html)

## 🤝 Need Help?

- 📧 Email: support@example.com
- 💬 Discord: [Join our server](#)
- 🐛 Issues: [GitHub Issues](https://github.com/yourusername/watsonxagent/issues)
- 📖 Docs: [Full Documentation](#)

---

**Ready to solve issues automatically? Let's go! 🚀**


