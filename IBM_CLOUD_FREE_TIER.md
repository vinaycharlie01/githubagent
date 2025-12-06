# 💰 IBM Cloud Free Tier - Token Limits & Pricing

Complete guide to IBM Cloud WatsonX free tier, token limits, and cost optimization.

## 🆓 Free Tier Overview

### IBM WatsonX.ai Lite Plan (Free)

IBM Cloud offers a **Lite (Free) Plan** for WatsonX.ai with the following limits:

| Resource | Free Tier Limit | Notes |
|----------|----------------|-------|
| **Capacity Unit Hours** | 20 CUH/month | Resets monthly |
| **Token Processing** | ~100,000-200,000 tokens/month | Varies by model |
| **Projects** | Unlimited | Free to create |
| **Models** | Select models | Not all models available |
| **Storage** | 5 GB | For project data |
| **API Calls** | Rate limited | ~60 calls/minute |

### What is a Capacity Unit Hour (CUH)?

- **1 CUH** = 1 hour of compute capacity
- Different models consume CUH at different rates
- Lite plan includes **20 CUH per month** (free)
- Unused CUH do **not** roll over to next month

### Token Estimates for Free Tier

Based on typical usage with Granite models:

| Activity | Tokens Used | Approx. CUH | Issues/Month |
|----------|-------------|-------------|--------------|
| **Simple Issue** | 2,000-3,000 | 0.1-0.2 | ~100-200 |
| **Medium Issue** | 5,000-8,000 | 0.3-0.5 | ~40-60 |
| **Complex Issue** | 10,000-15,000 | 0.6-1.0 | ~20-30 |
| **With Orchestrate** | 1.5-2x more | 1.5-2x more | ~10-20 |

**Realistic estimate:** With the free tier, you can solve approximately **20-50 GitHub issues per month** depending on complexity.

## 📊 Model-Specific Token Limits

### Available Models in Free Tier

| Model | Input Tokens | Output Tokens | Speed | Best For |
|-------|--------------|---------------|-------|----------|
| **granite-13b-chat-v2** | 8,192 | 4,096 | Fast | General use ✅ |
| **granite-13b-instruct-v2** | 8,192 | 4,096 | Fast | Instructions |
| **flan-t5-xxl** | 512 | 512 | Very Fast | Simple tasks |
| **flan-ul2** | 2,048 | 2,048 | Fast | Q&A |

**Recommended for this project:** `granite-13b-chat-v2` (default)

### Token Consumption by Operation

For our GitHub Issue Solver Agent:

| Operation | Tokens (Input) | Tokens (Output) | Total |
|-----------|----------------|-----------------|-------|
| **Issue Analysis** | 500-1,000 | 200-500 | 700-1,500 |
| **Fix Strategy** | 800-1,500 | 300-600 | 1,100-2,100 |
| **Code Generation** | 1,000-2,000 | 500-1,500 | 1,500-3,500 |
| **Commit Message** | 300-500 | 100-200 | 400-700 |
| **PR Description** | 500-800 | 200-400 | 700-1,200 |
| **Total per Issue** | ~3,100-5,800 | ~1,300-3,200 | **4,400-9,000** |

**With Orchestrate Agent:** Add 50-100% more tokens due to ReAct pattern iterations.

## 💡 Cost Optimization Tips

### 1. Use Basic Client for Simple Issues

```python
# For simple issues, use basic client (fewer tokens)
agent = GitHubIssueSolverAgent(use_orchestrate=False)
```

**Savings:** 30-50% fewer tokens

### 2. Limit File Contexts

```python
# Only include relevant files
issue_input = agent.solve_github_issue(
    issue_number=42,
    file_paths=["src/main.py"],  # Only 1 file instead of many
    create_pr=False
)
```

**Savings:** 20-40% fewer tokens per additional file avoided

### 3. Use Smaller Models for Testing

```env
# In .env file
MODEL_ID=flan-t5-xxl  # Smaller, faster, fewer tokens
```

**Savings:** 50-70% fewer tokens, but less capable

### 4. Reduce Max Tokens

```env
# In .env file
MAX_TOKENS=2000  # Instead of 4000
```

**Savings:** Limits output length, saves tokens

### 5. Batch Similar Issues

```python
# Process similar issues together to reuse context
solutions = agent.batch_solve_issues([42, 43, 44])
```

**Savings:** Shared context reduces redundant processing

### 6. Cache Results Locally

```python
# Save solutions to avoid re-processing
import json

solution = agent.solve_issue_from_json(issue)
with open(f"cache/issue_{issue_number}.json", "w") as f:
    json.dump(solution.model_dump(), f)
```

**Savings:** Avoid duplicate API calls

## 📈 Monitoring Your Usage

### Check Usage in IBM Cloud

1. Go to [IBM Cloud Dashboard](https://cloud.ibm.com)
2. Click **"Manage"** → **"Billing and usage"**
3. Select **"Usage"**
4. Filter by **"Watson Machine Learning"**
5. View your current CUH consumption

### Track Tokens in Code

```python
# Add token counting to your code
import tiktoken

def count_tokens(text, model="gpt-3.5-turbo"):
    encoding = tiktoken.encoding_for_model(model)
    return len(encoding.encode(text))

# Before API call
input_tokens = count_tokens(prompt)
print(f"Input tokens: {input_tokens}")

# After API call
output_tokens = count_tokens(response)
print(f"Output tokens: {output_tokens}")
print(f"Total: {input_tokens + output_tokens}")
```

### Set Up Alerts

1. In IBM Cloud, go to **"Manage"** → **"Billing and usage"**
2. Click **"Spending notifications"**
3. Set threshold (e.g., 80% of free tier)
4. Add email for notifications

## 💰 Paid Plans (When You Need More)

### Standard Plan Pricing

| Plan | Price | CUH Included | Additional CUH |
|------|-------|--------------|----------------|
| **Lite** | Free | 20 CUH/month | N/A |
| **Standard** | Pay-as-you-go | 0 | $0.50-$2.00/CUH* |
| **Enterprise** | Custom | Custom | Negotiated |

*Pricing varies by model and region. Check [IBM Pricing](https://www.ibm.com/cloud/watson-machine-learning/pricing) for current rates.

### When to Upgrade

Consider upgrading when:
- ✅ Processing >50 issues/month
- ✅ Using Orchestrate agent extensively
- ✅ Need faster response times
- ✅ Require advanced models
- ✅ Building production applications

## 🎯 Free Tier Best Practices

### DO:
✅ Start with basic client for testing
✅ Use Orchestrate only for complex issues
✅ Monitor usage regularly
✅ Cache results locally
✅ Limit file contexts to relevant files
✅ Use appropriate models for task complexity

### DON'T:
❌ Process all issues with Orchestrate
❌ Include unnecessary file contexts
❌ Use maximum token limits by default
❌ Ignore usage monitoring
❌ Re-process same issues
❌ Use production workloads on free tier

## 📊 Example Usage Scenarios

### Scenario 1: Light Usage (Free Tier Sufficient)

**Profile:**
- 10-20 issues per month
- Simple to medium complexity
- Using basic client mostly
- Minimal file contexts

**Token Usage:** ~50,000-100,000 tokens/month
**CUH Usage:** ~5-10 CUH/month
**Cost:** FREE ✅

### Scenario 2: Moderate Usage (Near Free Tier Limit)

**Profile:**
- 30-50 issues per month
- Mix of simple and complex
- Using Orchestrate selectively
- 2-3 files per issue

**Token Usage:** ~150,000-250,000 tokens/month
**CUH Usage:** ~15-20 CUH/month
**Cost:** FREE (at limit) ⚠️

### Scenario 3: Heavy Usage (Needs Paid Plan)

**Profile:**
- 100+ issues per month
- Complex issues
- Always using Orchestrate
- Many file contexts

**Token Usage:** ~500,000+ tokens/month
**CUH Usage:** ~40+ CUH/month
**Cost:** ~$20-40/month 💰

## 🔍 Detailed Token Breakdown

### Example: Solving One Issue with Orchestrate

```
Input Tokens:
- Issue title: 50 tokens
- Issue body: 500 tokens
- File context (1 file): 1,000 tokens
- System prompts: 500 tokens
- ReAct iterations (3x): 1,500 tokens
Total Input: ~3,550 tokens

Output Tokens:
- Analysis: 300 tokens
- Fix strategy: 400 tokens
- Code patch: 800 tokens
- Commit message: 150 tokens
- PR description: 350 tokens
- ReAct reasoning: 500 tokens
Total Output: ~2,500 tokens

TOTAL: ~6,050 tokens per issue
```

**With 20 CUH free tier:** ~30-40 issues/month with Orchestrate

### Example: Solving One Issue with Basic Client

```
Input Tokens:
- Issue title: 50 tokens
- Issue body: 500 tokens
- File context (1 file): 1,000 tokens
- System prompts: 300 tokens
Total Input: ~1,850 tokens

Output Tokens:
- Analysis: 250 tokens
- Fix strategy: 350 tokens
- Code patch: 700 tokens
- Commit message: 100 tokens
- PR description: 300 tokens
Total Output: ~1,700 tokens

TOTAL: ~3,550 tokens per issue
```

**With 20 CUH free tier:** ~60-80 issues/month with Basic client

## 🚀 Maximizing Free Tier Value

### Strategy 1: Hybrid Approach

```python
def solve_issue_smart(issue, complexity="auto"):
    """Choose client based on complexity."""
    
    if complexity == "auto":
        # Analyze complexity
        complexity = estimate_complexity(issue)
    
    if complexity == "simple":
        # Use basic client (fewer tokens)
        agent = GitHubIssueSolverAgent(use_orchestrate=False)
    else:
        # Use orchestrate for complex issues
        agent = GitHubIssueSolverAgent(use_orchestrate=True)
    
    return agent.solve_issue_from_json(issue)
```

### Strategy 2: Progressive Enhancement

```python
# Try basic first, upgrade if needed
try:
    agent = GitHubIssueSolverAgent(use_orchestrate=False)
    solution = agent.solve_issue_from_json(issue)
    
    if solution.confidence_score < 0.7:
        # Retry with orchestrate for better results
        agent = GitHubIssueSolverAgent(use_orchestrate=True)
        solution = agent.solve_issue_from_json(issue)
except Exception as e:
    # Fallback logic
    pass
```

### Strategy 3: Local Caching

```python
import hashlib
import json
import os

def get_cached_solution(issue):
    """Check if solution exists in cache."""
    issue_hash = hashlib.md5(
        json.dumps(issue, sort_keys=True).encode()
    ).hexdigest()
    
    cache_file = f"cache/{issue_hash}.json"
    if os.path.exists(cache_file):
        with open(cache_file, "r") as f:
            return json.load(f)
    return None

def cache_solution(issue, solution):
    """Save solution to cache."""
    issue_hash = hashlib.md5(
        json.dumps(issue, sort_keys=True).encode()
    ).hexdigest()
    
    os.makedirs("cache", exist_ok=True)
    with open(f"cache/{issue_hash}.json", "w") as f:
        json.dump(solution, f)
```

## 📞 Getting More Information

### Official Resources:
- **Pricing:** [IBM Cloud Pricing](https://www.ibm.com/cloud/watson-machine-learning/pricing)
- **Documentation:** [WatsonX Docs](https://www.ibm.com/docs/en/watsonx)
- **Support:** [IBM Cloud Support](https://cloud.ibm.com/unifiedsupport/supportcenter)

### Check Current Limits:
```bash
# In IBM Cloud CLI
ibmcloud resource service-instances --service-name watsonx-ai
ibmcloud resource service-instance <instance-name>
```

## ✅ Summary

**Free Tier Limits:**
- 20 CUH per month
- ~100,000-200,000 tokens
- ~20-50 issues per month (depending on complexity)

**Best Practices:**
- Use basic client for simple issues
- Use Orchestrate for complex issues only
- Monitor usage regularly
- Cache results locally
- Optimize file contexts

**When to Upgrade:**
- Processing >50 issues/month
- Need consistent Orchestrate usage
- Building production applications

---

**Start testing with free tier:** `python test_simple.py` 🚀



rsync -avz --progress /Users/vinaykumar/selfhosted/riskinfoai/riskai/ ibm-dev:/root/self-hosted/masumi/crewai-masumi-quickstart-template/