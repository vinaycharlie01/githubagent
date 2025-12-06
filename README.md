# 🤖 GitHub Issue Solver Agent

An AI-powered agent built with **IBM WatsonX Orchestrate Agent Development Kit** that automatically analyzes GitHub issues, proposes fixes, generates code patches, and creates pull requests with professional commit messages.

> 🎯 **Now using WatsonX Orchestrate** - Advanced multi-step reasoning with ReAct pattern, tool-based architecture, and autonomous decision-making!

## ✨ Features

### 🤖 Orchestrate Agent Capabilities
- 🧠 **Multi-Step Reasoning** - Uses ReAct (Reasoning + Acting) pattern for intelligent problem-solving
- 🛠️ **Tool-Based Architecture** - 5 specialized tools for modular issue resolution
- 💭 **Autonomous Decision-Making** - Agent decides which tools to use and when
- 🔄 **Self-Correcting** - Can iterate and improve solutions automatically
- 📚 **Memory Management** - Maintains context across multiple operations

### 🎯 Core Features
- 🔍 **Intelligent Issue Analysis** - Deep understanding of root causes
- 💡 **Smart Fix Generation** - Proposes optimal solutions with clear strategies
- 🔧 **Automated Code Patching** - Generates production-ready unified diff patches
- 📝 **Conventional Commits** - Creates proper commit messages following best practices
- 📄 **Professional PR Descriptions** - Generates comprehensive pull request documentation
- 🚀 **Automated PR Creation** - Optionally creates branches and PRs automatically
- 📦 **Batch Processing** - Handle multiple issues efficiently
- 🎯 **Context-Aware** - Uses file contexts for better understanding

## 🏗️ Architecture

```
┌─────────────────┐
│  GitHub Issue   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Issue Fetcher  │
│  (GitHub API)   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  WatsonX Agent  │
│  ┌───────────┐  │
│  │ Analyzer  │  │
│  ├───────────┤  │
│  │ Strategist│  │
│  ├───────────┤  │
│  │ Generator │  │
│  └───────────┘  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Solution       │
│  - Analysis     │
│  - Strategy     │
│  - Patch        │
│  - Commit Msg   │
│  - PR Desc      │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  PR Creator     │
│  (GitHub API)   │
└─────────────────┘
```

## 📋 Prerequisites

- Python 3.9+
- IBM WatsonX account with API access
- GitHub account with Personal Access Token
- Git installed locally

## 🚀 Installation

1. **Clone the repository:**
```bash
git clone <repository-url>
cd watsonxagent
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Configure environment variables:**
```bash
cp .env.example .env
```

Edit `.env` with your credentials:
```env
# WatsonX Configuration
WATSONX_API_KEY=your_watsonx_api_key
WATSONX_PROJECT_ID=your_project_id
WATSONX_URL=https://us-south.ml.cloud.ibm.com

# GitHub Configuration
GITHUB_TOKEN=your_github_token
GITHUB_REPO_OWNER=your_username
GITHUB_REPO_NAME=your_repo

# Model Configuration
MODEL_ID=ibm/granite-13b-chat-v2
TEMPERATURE=0.1
MAX_TOKENS=4000
```

## 📖 Usage

> 💡 **New!** The agent now uses WatsonX Orchestrate by default. See [ORCHESTRATE_GUIDE.md](ORCHESTRATE_GUIDE.md) for details.

### Method 1: Using Orchestrate Agent (Recommended)

```python
from agent import GitHubIssueSolverAgent

# Create agent with Orchestrate (default)
agent = GitHubIssueSolverAgent(use_orchestrate=True)

issue_json = {
    "issue_title": "Bug: Application crashes on startup",
    "issue_body": "The app crashes with TypeError...",
    "file_contexts": [
        {
            "filename": "src/main.py",
            "content": "# file content here"
        }
    ]
}

solution = agent.solve_issue_from_json(issue_json)
print(solution.model_dump_json(indent=2))
```

### Method 2: GitHub Issue Number

```python
from agent import GitHubIssueSolverAgent

agent = GitHubIssueSolverAgent()

# Solve issue #42 with file contexts
solution = agent.solve_github_issue(
    issue_number=42,
    file_paths=["src/main.py", "src/utils.py"],
    create_pr=False
)

print(f"Analysis: {solution.analysis}")
print(f"Patch: {solution.patch}")
```

### Method 3: Auto-Create PR

```python
from agent import GitHubIssueSolverAgent

agent = GitHubIssueSolverAgent()

# Solve and automatically create PR
solution = agent.solve_github_issue(
    issue_number=42,
    file_paths=["src/main.py"],
    create_pr=True,
    branch_name="fix/issue-42"
)
```

### Method 4: Command Line

```bash
# Interactive mode
python agent.py

# Direct mode with issue number
python agent.py 42

# With file contexts
python agent.py 42 src/main.py src/utils.py
```

### Method 5: Batch Processing

```python
from agent import GitHubIssueSolverAgent

agent = GitHubIssueSolverAgent()

solutions = agent.batch_solve_issues(
    issue_numbers=[42, 43, 44],
    file_paths=["src/main.py"],
    create_prs=True
)
```

## 📊 Output Format

The agent returns a structured solution:

```json
{
  "analysis": "Root cause explanation...",
  "fix_strategy": "How the fix will work...",
  "patch": "--- a/file.py\n+++ b/file.py\n...",
  "commit_message": "fix(module): description\n\nDetailed explanation...",
  "pr_description": "## Summary\n...",
  "confidence_score": 0.85,
  "files_changed": ["src/main.py"]
}
```

## 🔧 Configuration

### WatsonX Models

Supported models:
- `ibm/granite-13b-chat-v2` (default)
- `ibm/granite-20b-code-instruct`
- `meta-llama/llama-2-70b-chat`

Configure in `.env`:
```env
MODEL_ID=ibm/granite-13b-chat-v2
TEMPERATURE=0.1
MAX_TOKENS=4000
```

### GitHub Permissions

Required token scopes:
- `repo` - Full repository access
- `workflow` - Update GitHub Actions workflows

## 📁 Project Structure

```
watsonxagent/
├── agent.py              # Main agent implementation
├── watsonx_client.py     # WatsonX AI client
├── github_client.py      # GitHub API client
├── models.py             # Data models
├── prompts.py            # Prompt templates
├── config.py             # Configuration management
├── example_usage.py      # Usage examples
├── requirements.txt      # Dependencies
├── .env.example          # Environment template
└── README.md            # Documentation
```

## 🎯 Examples

See [`example_usage.py`](example_usage.py) for comprehensive examples:

1. **JSON Input** - Solve from structured data
2. **GitHub Issue** - Fetch and solve by issue number
3. **Auto PR** - Create pull requests automatically
4. **Batch Processing** - Handle multiple issues
5. **Export JSON** - Save solutions to files
6. **Custom Workflow** - Manual step-by-step control

Run examples:
```bash
python example_usage.py
```

## 🔍 How It Works

1. **Issue Analysis**
   - Fetches issue details from GitHub
   - Analyzes description and context
   - Identifies root cause

2. **Fix Strategy**
   - Determines best approach
   - Plans code changes
   - Considers side effects

3. **Code Generation**
   - Creates unified diff patch
   - Follows coding standards
   - Includes error handling

4. **Commit Message**
   - Conventional Commits format
   - Clear, descriptive subject
   - Detailed body with context

5. **PR Description**
   - Professional formatting
   - Root cause explanation
   - Testing instructions
   - Links to related issues

## 🧪 Testing

```bash
# Install test dependencies
pip install pytest pytest-asyncio

# Run tests
pytest tests/

# Run with coverage
pytest --cov=. tests/
```

## 🛠️ Advanced Usage

### Custom Prompts

Modify prompts in [`prompts.py`](prompts.py):

```python
ANALYSIS_PROMPT = """Your custom analysis prompt..."""
```

### Custom Models

Use different WatsonX models:

```python
from config import config
config.watsonx.model_id = "meta-llama/llama-2-70b-chat"
```

### Error Handling

```python
try:
    solution = agent.solve_github_issue(42)
except Exception as e:
    print(f"Error: {e}")
```

## 📝 Best Practices

1. **Provide Context** - Include relevant file paths for better analysis
2. **Review Patches** - Always review generated patches before applying
3. **Test Locally** - Test patches in a local environment first
4. **Use Branches** - Create feature branches for PRs
5. **Monitor Confidence** - Check confidence scores before auto-merging

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

MIT License - see LICENSE file for details

## 🙏 Acknowledgments

- Built with [IBM WatsonX Orchestrate Agent Development Kit](https://www.ibm.com/watsonx)
- Uses [LangChain](https://python.langchain.com/) for agent orchestration
- Uses [PyGithub](https://github.com/PyGithub/PyGithub) for GitHub integration
- Implements [ReAct Pattern](https://arxiv.org/abs/2210.03629) for reasoning
- Inspired by AI-powered development tools

## 📞 Support

- 📧 Email: support@example.com
- 🐛 Issues: [GitHub Issues](https://github.com/yourusername/watsonxagent/issues)
- 📖 Docs: [Documentation](https://docs.example.com)

## 🗺️ Roadmap

- [ ] Support for multiple repositories
- [ ] Integration with CI/CD pipelines
- [ ] Web UI for issue management
- [ ] Slack/Discord notifications
- [ ] Advanced code analysis with AST
- [ ] Multi-language support
- [ ] Automated testing generation
- [ ] Performance metrics tracking

---

Made with ❤️ using **IBM WatsonX Orchestrate Agent Development Kit** 🤖

## 📚 Additional Documentation

- **[ORCHESTRATE_GUIDE.md](ORCHESTRATE_GUIDE.md)** - Complete guide to WatsonX Orchestrate features
- **[example_orchestrate_usage.py](example_orchestrate_usage.py)** - Orchestrate-specific examples
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - Technical architecture details
- **[QUICKSTART.md](QUICKSTART.md)** - 5-minute quick start guide


