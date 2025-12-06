# 🤖 WatsonX Orchestrate Agent Development Kit Guide

## Overview

This project now uses the **IBM WatsonX Orchestrate Agent Development Kit**, which provides a sophisticated framework for building AI agents with:

- **Multi-step reasoning** with ReAct (Reasoning + Acting) pattern
- **Tool-based architecture** for modular capabilities
- **Memory management** for conversation context
- **LangChain integration** for advanced agent workflows
- **Autonomous decision-making** with iterative problem-solving

## Architecture

### Orchestrate Agent vs Basic Client

```
┌─────────────────────────────────────────────────────────────┐
│              WatsonX Orchestrate Agent                      │
├─────────────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   ReAct      │  │   Memory     │  │    Tools     │     │
│  │   Agent      │──│   Buffer     │──│   (5 tools)  │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
│         │                                     │             │
│         └─────────────┬───────────────────────┘             │
│                       │                                     │
│              ┌────────▼────────┐                           │
│              │  WatsonX LLM    │                           │
│              │  (via LangChain)│                           │
│              └─────────────────┘                           │
└─────────────────────────────────────────────────────────────┘

vs

┌─────────────────────────────────────────────────────────────┐
│                Basic WatsonX Client                         │
├─────────────────────────────────────────────────────────────┤
│              ┌─────────────────┐                           │
│              │  Direct LLM     │                           │
│              │  Calls          │                           │
│              └─────────────────┘                           │
└─────────────────────────────────────────────────────────────┘
```

## Key Components

### 1. WatsonXOrchestrateAgent

The main orchestrate agent class that provides:

```python
from watsonx_orchestrate_agent import WatsonXOrchestrateAgent

agent = WatsonXOrchestrateAgent()

# Two execution modes:
# 1. Autonomous agent with ReAct pattern
solution = agent.solve_issue(issue_input)

# 2. Step-by-step controlled execution
solution = agent.solve_issue_step_by_step(issue_input)
```

### 2. Agent Tools

The orchestrate agent has 5 specialized tools:

1. **analyze_issue** - Analyzes root cause
2. **generate_fix_strategy** - Creates fix plan
3. **generate_code_patch** - Generates code changes
4. **generate_commit_message** - Creates commit message
5. **generate_pr_description** - Writes PR description

Each tool is a self-contained function that the agent can call autonomously.

### 3. ReAct Pattern

The agent uses the ReAct (Reasoning + Acting) pattern:

```
Thought → Action → Observation → Thought → Action → ...
```

Example execution:
```
Thought: I need to analyze the issue first
Action: analyze_issue
Action Input: {"issue_title": "...", "issue_body": "..."}
Observation: Root cause is division by zero
Thought: Now I need a fix strategy
Action: generate_fix_strategy
Action Input: {"analysis": "...", "issue_title": "..."}
Observation: Add validation before division
...
```

## Usage

### Basic Usage with Orchestrate

```python
from agent import GitHubIssueSolverAgent

# Create agent with Orchestrate (default)
agent = GitHubIssueSolverAgent(use_orchestrate=True)

# Solve issue
solution = agent.solve_issue_from_json({
    "issue_title": "Bug: Division by zero",
    "issue_body": "App crashes when dividing by zero",
    "file_contexts": [...]
})
```

### Comparison: Orchestrate vs Basic

```python
# Orchestrate Agent (recommended)
agent_orchestrate = GitHubIssueSolverAgent(use_orchestrate=True)
solution = agent_orchestrate.solve_issue_from_json(issue)
# ✅ Uses ReAct pattern
# ✅ Multi-step reasoning
# ✅ Tool-based architecture
# ✅ Memory management

# Basic Client (simpler, faster)
agent_basic = GitHubIssueSolverAgent(use_orchestrate=False)
solution = agent_basic.solve_issue_from_json(issue)
# ✅ Direct LLM calls
# ✅ Faster execution
# ✅ Lower complexity
```

### Direct Orchestrate Agent Usage

```python
from watsonx_orchestrate_agent import WatsonXOrchestrateAgent
from models import IssueInput, FileContext

# Create agent
orchestrate = WatsonXOrchestrateAgent()

# Create issue input
issue = IssueInput(
    issue_title="Bug: Memory leak",
    issue_body="Memory grows indefinitely",
    file_contexts=[
        FileContext(
            filename="main.py",
            content="def loop():\n    data = []\n    while True:\n        data.append(fetch())",
            language="python"
        )
    ]
)

# Solve with step-by-step execution
solution = orchestrate.solve_issue_step_by_step(issue)
```

### Custom Tool Usage

```python
import json
from watsonx_orchestrate_agent import WatsonXOrchestrateAgent

agent = WatsonXOrchestrateAgent()

# Use individual tools
analysis_input = json.dumps({
    "issue_title": "Performance issue",
    "issue_body": "API is slow",
    "file_contexts": [...]
})

# Call specific tool
analysis = agent._analyze_issue_tool(analysis_input)
print(f"Analysis: {analysis}")

# Chain tools manually
strategy_input = json.dumps({
    "issue_title": "Performance issue",
    "analysis": analysis,
    "file_contexts": "..."
})
strategy = agent._generate_fix_strategy_tool(strategy_input)
```

## Configuration

### Environment Variables

```env
# WatsonX Configuration
WATSONX_API_KEY=your_api_key
WATSONX_PROJECT_ID=your_project_id
WATSONX_URL=https://us-south.ml.cloud.ibm.com

# Model Configuration
MODEL_ID=ibm/granite-13b-chat-v2
TEMPERATURE=0.1
MAX_TOKENS=4000
```

### Supported Models

The Orchestrate agent works with various WatsonX models:

- `ibm/granite-13b-chat-v2` (default, recommended)
- `ibm/granite-20b-code-instruct` (better for code)
- `meta-llama/llama-2-70b-chat` (more powerful)
- `ibm/granite-34b-code-instruct` (best for complex code)

## Advanced Features

### 1. Memory Management

The agent maintains conversation history:

```python
agent = WatsonXOrchestrateAgent()

# Memory is automatically managed
solution1 = agent.solve_issue(issue1)
solution2 = agent.solve_issue(issue2)  # Has context from issue1
```

### 2. Tool Inspection

```python
agent = WatsonXOrchestrateAgent()

# List available tools
for tool in agent.tools:
    print(f"Tool: {tool.name}")
    print(f"Description: {tool.description}")
```

### 3. Custom Execution Flow

```python
# Step-by-step with custom logic
agent = WatsonXOrchestrateAgent()

# Step 1: Analyze
analysis = agent._analyze_issue_tool(json.dumps({...}))

# Custom validation
if "critical" in analysis.lower():
    # Use different strategy
    pass

# Step 2: Continue with strategy
strategy = agent._generate_fix_strategy_tool(json.dumps({...}))
```

### 4. Error Handling

```python
try:
    solution = agent.solve_issue(issue_input)
except Exception as e:
    print(f"Agent error: {e}")
    # Fallback to basic client
    basic_agent = GitHubIssueSolverAgent(use_orchestrate=False)
    solution = basic_agent.solve_issue_from_json(issue_dict)
```

## Performance Considerations

### Orchestrate Agent
- **Pros:**
  - More intelligent reasoning
  - Better context understanding
  - Self-correcting behavior
  - Tool-based modularity
  
- **Cons:**
  - Slower execution (multiple LLM calls)
  - Higher token usage
  - More complex debugging

### Basic Client
- **Pros:**
  - Faster execution
  - Lower token usage
  - Simpler debugging
  - Predictable behavior
  
- **Cons:**
  - Less sophisticated reasoning
  - No self-correction
  - Fixed execution flow

## Best Practices

### 1. Choose the Right Mode

```python
# Use Orchestrate for:
# - Complex issues requiring reasoning
# - Multi-file changes
# - Unclear requirements

agent = GitHubIssueSolverAgent(use_orchestrate=True)

# Use Basic for:
# - Simple, well-defined issues
# - Single file changes
# - Speed-critical scenarios

agent = GitHubIssueSolverAgent(use_orchestrate=False)
```

### 2. Provide Good Context

```python
# Better results with more context
issue = IssueInput(
    issue_title="Clear, specific title",
    issue_body="Detailed description with examples",
    file_contexts=[
        FileContext(
            filename="relevant_file.py",
            content="Complete file content",
            language="python"
        )
    ]
)
```

### 3. Monitor Token Usage

```python
# Orchestrate uses more tokens
# Monitor your usage to control costs

# For batch processing, consider mixing modes:
for issue in issues:
    if issue.complexity == "high":
        agent = GitHubIssueSolverAgent(use_orchestrate=True)
    else:
        agent = GitHubIssueSolverAgent(use_orchestrate=False)
    
    solution = agent.solve_issue_from_json(issue)
```

### 4. Handle Failures Gracefully

```python
def solve_with_fallback(issue):
    try:
        # Try orchestrate first
        agent = GitHubIssueSolverAgent(use_orchestrate=True)
        return agent.solve_issue_from_json(issue)
    except Exception as e:
        print(f"Orchestrate failed: {e}, falling back to basic")
        # Fallback to basic
        agent = GitHubIssueSolverAgent(use_orchestrate=False)
        return agent.solve_issue_from_json(issue)
```

## Examples

See [`example_orchestrate_usage.py`](example_orchestrate_usage.py) for complete examples:

1. **Basic Orchestrate Usage** - Simple issue solving
2. **Orchestrate vs Basic** - Performance comparison
3. **Direct Agent Usage** - Using orchestrate agent directly
4. **GitHub Integration** - With GitHub API
5. **Tool Inspection** - Understanding available tools
6. **Custom Workflow** - Manual tool chaining
7. **Batch Processing** - Multiple issues

## Troubleshooting

### Issue: "Agent execution failed"

**Solution:** Check that all tools are working:
```python
agent = WatsonXOrchestrateAgent()
for tool in agent.tools:
    try:
        result = tool.func('{"test": "data"}')
        print(f"✅ {tool.name} works")
    except Exception as e:
        print(f"❌ {tool.name} failed: {e}")
```

### Issue: "Token limit exceeded"

**Solution:** Use step-by-step execution or basic client:
```python
# Step-by-step uses fewer tokens per call
solution = agent.solve_issue_step_by_step(issue)

# Or use basic client
agent = GitHubIssueSolverAgent(use_orchestrate=False)
```

### Issue: "Agent loops infinitely"

**Solution:** The agent has max_iterations=10 by default. If it loops, check your prompts or use step-by-step:
```python
solution = agent.solve_issue_step_by_step(issue)
```

## Resources

- [IBM WatsonX Documentation](https://www.ibm.com/docs/en/watsonx)
- [LangChain Agents](https://python.langchain.com/docs/modules/agents/)
- [ReAct Pattern Paper](https://arxiv.org/abs/2210.03629)
- [Example Code](example_orchestrate_usage.py)

---

**Built with IBM WatsonX Orchestrate Agent Development Kit** 🤖


