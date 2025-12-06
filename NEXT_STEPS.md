# 🚀 Next Steps - Getting Started Guide

Your complete roadmap to start using the GitHub Issue Solver Agent!

## 📍 Where You Are Now

You have a complete GitHub Issue Solver Agent with:
- ✅ WatsonX Orchestrate integration
- ✅ All code files ready
- ✅ Complete documentation
- ✅ Test scripts prepared

## 🎯 What to Do Next

Follow this step-by-step guide based on your experience level:

---

## 🟢 Path 1: Quick Start (Beginners - 10 minutes)

### Step 1: Install Dependencies (2 minutes)

```bash
# Navigate to project directory
cd watsonxagent

# Create virtual environment
python -m venv venv

# Activate it
source venv/bin/activate  # macOS/Linux
# OR
venv\Scripts\activate  # Windows

# Install packages
pip install -r requirements.txt
```

### Step 2: Get WatsonX Credentials (5 minutes)

Follow **[CREDENTIALS_SETUP_GUIDE.md](CREDENTIALS_SETUP_GUIDE.md)**:

1. Go to [IBM Cloud](https://cloud.ibm.com)
2. Sign up (free, no credit card)
3. Access WatsonX.ai
4. Create a project
5. Get your API key and Project ID

### Step 3: Configure Environment (1 minute)

```bash
# Copy example file
cp .env.example .env

# Edit with your credentials
nano .env  # or use any text editor
```

Add your credentials:
```env
WATSONX_API_KEY=your_api_key_here
WATSONX_PROJECT_ID=your_project_id_here
WATSONX_URL=https://us-south.ml.cloud.ibm.com
```

### Step 4: Run First Test (2 minutes)

```bash
# Test without GitHub (easiest)
python test_simple.py
```

**Expected output:**
```
🧪 Testing GitHub Issue Solver Agent Locally
🤖 Initializing WatsonX Orchestrate Agent...
✅ Agent initialized!
🔍 Analyzing issue and generating solution...
✅ SOLUTION GENERATED SUCCESSFULLY!
```

### ✅ Success! You're Done!

You've successfully:
- ✅ Installed the agent
- ✅ Configured WatsonX
- ✅ Run your first test
- ✅ Generated a solution

**Next:** Try the examples or set up GitHub integration!

---

## 🟡 Path 2: Full Setup (Intermediate - 20 minutes)

### Step 1-4: Same as Quick Start Above

### Step 5: Set Up GitHub (10 minutes)

Follow **[GITHUB_SETUP_GUIDE.md](GITHUB_SETUP_GUIDE.md)**:

1. Create test repository on GitHub
2. Add sample files (calculator.py, utils.py)
3. Create test issues
4. Generate Personal Access Token
5. Add to .env:
   ```env
   GITHUB_TOKEN=ghp_your_token
   GITHUB_REPO_OWNER=your_username
   GITHUB_REPO_NAME=test-issue-solver
   ```

### Step 6: Test GitHub Integration (5 minutes)

```bash
# Test fetching issue
python -c "
from agent import GitHubIssueSolverAgent
agent = GitHubIssueSolverAgent()
solution = agent.solve_github_issue(1, ['calculator.py'], False)
print('✅ Issue fetched and analyzed!')
"

# Test creating PR
python -c "
from agent import GitHubIssueSolverAgent
agent = GitHubIssueSolverAgent()
solution = agent.solve_github_issue(1, ['calculator.py'], True)
print('✅ PR created! Check your GitHub repo!')
"
```

### ✅ Success! Full Setup Complete!

You can now:
- ✅ Fetch issues from GitHub
- ✅ Analyze code automatically
- ✅ Create pull requests
- ✅ Automate issue resolution

---

## 🔵 Path 3: Advanced Usage (Experts - 30 minutes)

### Step 1-6: Same as Full Setup Above

### Step 7: Explore Advanced Features (10 minutes)

```bash
# Try orchestrate examples
python example_orchestrate_usage.py

# Try batch processing
python -c "
from agent import GitHubIssueSolverAgent
agent = GitHubIssueSolverAgent()
solutions = agent.batch_solve_issues([1, 2, 3])
print(f'Solved {len(solutions)} issues!')
"

# Try interactive mode
python agent.py
```

### Step 8: Customize and Extend (10 minutes)

Read the guides:
- **[ORCHESTRATE_GUIDE.md](ORCHESTRATE_GUIDE.md)** - Advanced orchestrate features
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - System architecture
- **[IBM_CLOUD_FREE_TIER.md](IBM_CLOUD_FREE_TIER.md)** - Optimize token usage

### Step 9: Integrate with Your Workflow (10 minutes)

```bash
# Set up CI/CD integration
# Set up webhooks
# Customize prompts
# Add custom tools
```

---

## 📋 Detailed Next Steps Checklist

### Phase 1: Setup (Required)
- [ ] Install Python 3.9+ (you have 3.12.3 ✅)
- [ ] Clone/navigate to project directory
- [ ] Create virtual environment
- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Get WatsonX credentials (see [CREDENTIALS_SETUP_GUIDE.md](CREDENTIALS_SETUP_GUIDE.md))
- [ ] Create `.env` file from `.env.example`
- [ ] Add WatsonX credentials to `.env`
- [ ] Test configuration: `python -c "from config import config; config.validate()"`

### Phase 2: First Test (Required)
- [ ] Run simple test: `python test_simple.py`
- [ ] Verify solution generated
- [ ] Check `test_solution.json` output
- [ ] Review the generated patch

### Phase 3: GitHub Setup (Optional)
- [ ] Create GitHub account (if needed)
- [ ] Create test repository
- [ ] Add sample code files
- [ ] Create test issues
- [ ] Generate Personal Access Token
- [ ] Add GitHub credentials to `.env`
- [ ] Test GitHub integration

### Phase 4: Explore (Optional)
- [ ] Try orchestrate examples: `python example_orchestrate_usage.py`
- [ ] Try basic examples: `python example_usage.py`
- [ ] Test interactive mode: `python agent.py`
- [ ] Read documentation guides
- [ ] Experiment with different issues

### Phase 5: Production (Optional)
- [ ] Set up production repository
- [ ] Configure CI/CD integration
- [ ] Set up monitoring
- [ ] Optimize token usage
- [ ] Deploy to production

---

## 🎯 Immediate Action Items

### Right Now (Next 5 Minutes):

1. **Open terminal in project directory**
   ```bash
   cd watsonxagent
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Check if installation worked**
   ```bash
   python -c "import ibm_watsonx_ai; print('✅ Ready to go!')"
   ```

### Next (10 Minutes):

5. **Get WatsonX credentials**
   - Open [CREDENTIALS_SETUP_GUIDE.md](CREDENTIALS_SETUP_GUIDE.md)
   - Follow steps to get API key and Project ID
   - Takes ~5-10 minutes

6. **Configure .env**
   ```bash
   cp .env.example .env
   nano .env  # Add your credentials
   ```

7. **Run first test**
   ```bash
   python test_simple.py
   ```

### After That (Optional):

8. **Set up GitHub** (if you want full features)
   - Follow [GITHUB_SETUP_GUIDE.md](GITHUB_SETUP_GUIDE.md)

9. **Explore examples**
   ```bash
   python example_orchestrate_usage.py
   ```

10. **Read documentation**
    - [ORCHESTRATE_GUIDE.md](ORCHESTRATE_GUIDE.md)
    - [LOCAL_TESTING_GUIDE.md](LOCAL_TESTING_GUIDE.md)

---

## 🆘 If You Get Stuck

### Common Issues:

**"Module not found"**
```bash
pip install -r requirements.txt
```

**"WATSONX_API_KEY is required"**
- See [CREDENTIALS_SETUP_GUIDE.md](CREDENTIALS_SETUP_GUIDE.md)
- Make sure `.env` file exists and has your credentials

**"Connection timeout"**
- Check internet connection
- Verify WatsonX credentials are correct
- Try again in a few minutes

**"GitHub token invalid"**
- See [GITHUB_SETUP_GUIDE.md](GITHUB_SETUP_GUIDE.md)
- Generate new token with correct scopes

### Get Help:

1. **Check documentation:**
   - [LOCAL_TESTING_GUIDE.md](LOCAL_TESTING_GUIDE.md) - Troubleshooting section
   - [CREDENTIALS_SETUP_GUIDE.md](CREDENTIALS_SETUP_GUIDE.md) - Setup help
   - [GITHUB_SETUP_GUIDE.md](GITHUB_SETUP_GUIDE.md) - GitHub help

2. **Test components individually:**
   ```bash
   # Test config
   python -c "from config import config; config.validate()"
   
   # Test imports
   python -c "import ibm_watsonx_ai; print('OK')"
   python -c "from agent import GitHubIssueSolverAgent; print('OK')"
   ```

3. **Run with verbose output:**
   ```bash
   python test_simple.py 2>&1 | tee debug.log
   ```

---

## 📚 Documentation Quick Reference

| Guide | Purpose | When to Read |
|-------|---------|--------------|
| **[NEXT_STEPS.md](NEXT_STEPS.md)** | What to do next | ← You are here! |
| **[QUICKSTART.md](QUICKSTART.md)** | 5-minute quick start | First time setup |
| **[CREDENTIALS_SETUP_GUIDE.md](CREDENTIALS_SETUP_GUIDE.md)** | Get WatsonX credentials | Before first test |
| **[LOCAL_TESTING_GUIDE.md](LOCAL_TESTING_GUIDE.md)** | How to test locally | Testing phase |
| **[GITHUB_SETUP_GUIDE.md](GITHUB_SETUP_GUIDE.md)** | Set up GitHub | For GitHub integration |
| **[IBM_CLOUD_FREE_TIER.md](IBM_CLOUD_FREE_TIER.md)** | Token limits & pricing | Understanding costs |
| **[ORCHESTRATE_GUIDE.md](ORCHESTRATE_GUIDE.md)** | Orchestrate features | Advanced usage |
| **[ARCHITECTURE.md](ARCHITECTURE.md)** | Technical details | Deep dive |
| **[README.md](README.md)** | Main documentation | Overview |

---

## 🎓 Learning Path

### Week 1: Basics
- [ ] Set up environment
- [ ] Get credentials
- [ ] Run first test
- [ ] Understand output format

### Week 2: GitHub Integration
- [ ] Create test repository
- [ ] Set up GitHub token
- [ ] Test issue fetching
- [ ] Create first PR

### Week 3: Advanced Features
- [ ] Try orchestrate agent
- [ ] Batch processing
- [ ] Custom workflows
- [ ] Optimize token usage

### Week 4: Production
- [ ] Set up real repository
- [ ] CI/CD integration
- [ ] Monitoring
- [ ] Automation

---

## ✅ Success Criteria

You'll know you're successful when:

### Basic Success:
- ✅ Agent runs without errors
- ✅ Solutions are generated
- ✅ Patches are in correct format
- ✅ Commit messages follow conventions

### Full Success:
- ✅ GitHub integration works
- ✅ PRs are created automatically
- ✅ Issues are resolved correctly
- ✅ Token usage is optimized

### Advanced Success:
- ✅ Batch processing works
- ✅ Custom workflows implemented
- ✅ Production deployment complete
- ✅ Automated issue resolution

---

## 🚀 Ready to Start?

**Choose your path:**

### 🟢 Beginner? Start here:
```bash
# 1. Install
pip install -r requirements.txt

# 2. Get credentials (see CREDENTIALS_SETUP_GUIDE.md)

# 3. Configure .env

# 4. Test
python test_simple.py
```

### 🟡 Intermediate? Start here:
```bash
# Follow beginner steps, then:
# 5. Set up GitHub (see GITHUB_SETUP_GUIDE.md)
# 6. Test GitHub integration
python agent.py 1 calculator.py
```

### 🔵 Advanced? Start here:
```bash
# Follow intermediate steps, then:
# 7. Explore advanced features
python example_orchestrate_usage.py
# 8. Read ORCHESTRATE_GUIDE.md
# 9. Customize and extend
```

---

**Your immediate next step:** Run `pip install -r requirements.txt` 🚀


