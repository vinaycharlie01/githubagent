# 🏗️ Architecture Documentation

## System Overview

The GitHub Issue Solver Agent is a multi-component AI system that automatically analyzes, fixes, and creates pull requests for GitHub issues using IBM WatsonX AI.

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     User Interface Layer                     │
├─────────────────────────────────────────────────────────────┤
│  CLI Interface  │  Python API  │  Docker Container  │  REST  │
└────────┬────────┴──────┬───────┴────────┬──────────┴────┬───┘
         │               │                │               │
         └───────────────┴────────────────┴───────────────┘
                              │
                    ┌─────────▼─────────┐
                    │   Agent Core      │
                    │  (agent.py)       │
                    └─────────┬─────────┘
                              │
         ┌────────────────────┼────────────────────┐
         │                    │                    │
    ┌────▼─────┐      ┌──────▼──────┐      ┌─────▼──────┐
    │ WatsonX  │      │   GitHub    │      │   Config   │
    │  Client  │      │   Client    │      │  Manager   │
    └────┬─────┘      └──────┬──────┘      └─────┬──────┘
         │                   │                    │
         │                   │                    │
    ┌────▼─────┐      ┌──────▼──────┐      ┌─────▼──────┐
    │ WatsonX  │      │   GitHub    │      │    .env    │
    │   API    │      │     API     │      │   Config   │
    └──────────┘      └─────────────┘      └────────────┘
```

## Component Architecture

### 1. Agent Core (`agent.py`)

**Responsibilities:**
- Orchestrates the entire issue-solving workflow
- Manages state and error handling
- Provides multiple interfaces (CLI, API, batch)

**Key Methods:**
```python
solve_issue_from_json()      # JSON input processing
solve_github_issue()          # GitHub issue processing
batch_solve_issues()          # Batch processing
interactive_solve()           # Interactive CLI mode
```

**Flow:**
```
Input → Validation → Analysis → Strategy → Patch → Commit → PR → Output
```

### 2. WatsonX Client (`watsonx_client.py`)

**Responsibilities:**
- Interface with IBM WatsonX AI
- Manage AI model interactions
- Generate solutions using LLM

**Architecture:**
```
┌─────────────────────────────────────┐
│       WatsonXClient                 │
├─────────────────────────────────────┤
│  - credentials                      │
│  - model_inference                  │
│  - project_id                       │
├─────────────────────────────────────┤
│  + analyze_issue()                  │
│  + generate_fix_strategy()          │
│  + generate_code_patch()            │
│  + generate_commit_message()        │
│  + generate_pr_description()        │
│  + solve_issue()                    │
└─────────────────────────────────────┘
```

**AI Pipeline:**
```
Issue → [Prompt Template] → [WatsonX Model] → [Response Parser] → Solution
```

### 3. GitHub Client (`github_client.py`)

**Responsibilities:**
- GitHub API interactions
- Repository operations
- PR and branch management

**Architecture:**
```
┌─────────────────────────────────────┐
│       GitHubClient                  │
├─────────────────────────────────────┤
│  - github_api                       │
│  - repo_reference                   │
├─────────────────────────────────────┤
│  + fetch_issue()                    │
│  + fetch_file_content()             │
│  + create_branch()                  │
│  + apply_patch_to_branch()          │
│  + create_pull_request()            │
│  + create_pr_from_solution()        │
└─────────────────────────────────────┘
```

### 4. Data Models (`models.py`)

**Model Hierarchy:**
```
IssueInput
├── issue_title: str
├── issue_body: str
├── file_contexts: List[FileContext]
├── issue_number: Optional[int]
└── labels: Optional[List[str]]

FileContext
├── filename: str
├── content: str
└── language: Optional[str]

IssueSolution
├── analysis: str
├── fix_strategy: str
├── patch: str
├── commit_message: str
├── pr_description: str
├── confidence_score: Optional[float]
└── files_changed: Optional[List[str]]
```

### 5. Prompt System (`prompts.py`)

**Prompt Templates:**
```
SYSTEM_PROMPT
    ↓
ANALYSIS_PROMPT → Analysis
    ↓
FIX_STRATEGY_PROMPT → Strategy
    ↓
CODE_GENERATION_PROMPT → Patch
    ↓
COMMIT_MESSAGE_PROMPT → Commit
    ↓
PR_DESCRIPTION_PROMPT → PR Description
```

## Data Flow

### Complete Issue Resolution Flow

```
1. Input Stage
   ┌─────────────┐
   │ GitHub Issue│
   │  or JSON    │
   └──────┬──────┘
          │
          ▼
2. Fetch Stage
   ┌─────────────┐
   │ Fetch Issue │
   │   Details   │
   └──────┬──────┘
          │
          ▼
3. Context Stage
   ┌─────────────┐
   │ Add File    │
   │  Contexts   │
   └──────┬──────┘
          │
          ▼
4. Analysis Stage
   ┌─────────────┐
   │  WatsonX    │
   │  Analysis   │
   └──────┬──────┘
          │
          ▼
5. Strategy Stage
   ┌─────────────┐
   │ Generate    │
   │  Strategy   │
   └──────┬──────┘
          │
          ▼
6. Code Generation
   ┌─────────────┐
   │ Generate    │
   │   Patch     │
   └──────┬──────┘
          │
          ▼
7. Documentation
   ┌─────────────┐
   │  Generate   │
   │ Commit & PR │
   └──────┬──────┘
          │
          ▼
8. Application (Optional)
   ┌─────────────┐
   │ Create PR   │
   │  on GitHub  │
   └─────────────┘
```

## Integration Points

### 1. WatsonX Integration

```python
# Authentication
credentials = Credentials(
    url=WATSONX_URL,
    api_key=WATSONX_API_KEY
)

# Model Initialization
model = ModelInference(
    model_id=MODEL_ID,
    api_client=client,
    project_id=PROJECT_ID,
    params={...}
)

# Generation
response = model.generate_text(prompt)
```

### 2. GitHub Integration

```python
# Authentication
github = Github(GITHUB_TOKEN)

# Repository Access
repo = github.get_repo(f"{owner}/{name}")

# Operations
issue = repo.get_issue(number)
pr = repo.create_pull(...)
```

## Security Architecture

### Authentication Flow

```
User Credentials (.env)
    ↓
Config Manager (config.py)
    ↓
Secure Storage (Environment Variables)
    ↓
Client Initialization
    ↓
API Calls (HTTPS)
```

### Security Measures

1. **Credential Management**
   - Environment variables only
   - No hardcoded secrets
   - `.env` in `.gitignore`

2. **API Security**
   - HTTPS only
   - Token-based authentication
   - Scoped permissions

3. **Code Safety**
   - Patch validation
   - Git operations in temp directories
   - Cleanup after operations

## Scalability Considerations

### Horizontal Scaling

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Agent     │     │   Agent     │     │   Agent     │
│ Instance 1  │     │ Instance 2  │     │ Instance 3  │
└──────┬──────┘     └──────┬──────┘     └──────┬──────┘
       │                   │                   │
       └───────────────────┴───────────────────┘
                           │
                    ┌──────▼──────┐
                    │   Queue     │
                    │  (Issues)   │
                    └─────────────┘
```

### Performance Optimization

1. **Caching**
   - File content caching
   - Model response caching
   - GitHub API response caching

2. **Batch Processing**
   - Multiple issues in parallel
   - Shared context reuse
   - Connection pooling

3. **Resource Management**
   - Token limit management
   - Rate limiting
   - Timeout handling

## Error Handling

### Error Flow

```
Operation
    ↓
Try Block
    ↓
Exception? ──Yes──→ Error Handler
    │                     ↓
    No              Log Error
    ↓                     ↓
Success            Retry Logic?
    ↓                     ↓
Continue           Fallback/Fail
```

### Error Categories

1. **API Errors**
   - WatsonX API failures
   - GitHub API failures
   - Network issues

2. **Validation Errors**
   - Invalid input
   - Missing credentials
   - Configuration errors

3. **Processing Errors**
   - Patch application failures
   - Git operation failures
   - File system errors

## Extension Points

### 1. Custom Prompts

```python
# prompts.py
CUSTOM_PROMPT = """Your custom prompt..."""

# watsonx_client.py
def custom_operation(self, input):
    return self._generate_text(CUSTOM_PROMPT.format(**input))
```

### 2. Additional Models

```python
# config.py
MODEL_ID = "custom-model-id"

# watsonx_client.py
self.model = ModelInference(model_id=MODEL_ID, ...)
```

### 3. New Integrations

```python
# custom_client.py
class CustomClient:
    def __init__(self):
        # Initialize custom service
        pass
    
    def custom_operation(self):
        # Implement custom logic
        pass
```

## Testing Architecture

### Test Layers

```
┌─────────────────────────────────────┐
│         Integration Tests           │
├─────────────────────────────────────┤
│           Unit Tests                │
├─────────────────────────────────────┤
│         Mock Services               │
└─────────────────────────────────────┘
```

### Test Coverage

- Unit tests: `tests/test_agent.py`
- Mock WatsonX responses
- Mock GitHub API calls
- End-to-end scenarios

## Deployment Architecture

### Docker Deployment

```
┌─────────────────────────────────────┐
│         Docker Container            │
├─────────────────────────────────────┤
│  Python 3.11 Runtime                │
│  Application Code                   │
│  Dependencies                       │
│  Configuration                      │
└─────────────────────────────────────┘
```

### Environment Configuration

```
Development → .env.local
Testing     → .env.test
Production  → .env.production
```

## Monitoring & Logging

### Logging Strategy

```python
import logging

logger = logging.getLogger(__name__)
logger.info("Operation started")
logger.error("Operation failed", exc_info=True)
```

### Metrics to Track

- Issues processed
- Success rate
- Average processing time
- API call counts
- Error rates

## Future Enhancements

1. **Web UI**
   - Dashboard for monitoring
   - Issue queue management
   - Manual review interface

2. **Advanced AI**
   - Multi-model ensemble
   - Confidence scoring
   - Learning from feedback

3. **Integration**
   - CI/CD pipelines
   - Slack/Discord notifications
   - Webhook support

4. **Analytics**
   - Performance metrics
   - Success tracking
   - Cost optimization

---

**Last Updated:** 2025-01-06
**Version:** 1.0.0


