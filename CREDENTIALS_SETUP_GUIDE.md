# 🔑 How to Get WatsonX Credentials

Complete step-by-step guide to obtain your IBM WatsonX credentials for the GitHub Issue Solver Agent.

## 📋 What You Need

You need three pieces of information:
1. **WATSONX_API_KEY** - Your IBM Cloud API key
2. **WATSONX_PROJECT_ID** - Your WatsonX project ID
3. **WATSONX_URL** - The WatsonX service endpoint (usually pre-filled)

## 🚀 Step-by-Step Guide

### Step 1: Create IBM Cloud Account

1. Go to [IBM Cloud](https://cloud.ibm.com)
2. Click **"Create an account"** (if you don't have one)
3. Fill in your details and verify your email
4. Log in to IBM Cloud

**Cost:** IBM Cloud offers a free tier for WatsonX with limited usage.

### Step 2: Access WatsonX.ai

1. Once logged in to IBM Cloud, go to the **Catalog**
2. Search for **"watsonx.ai"** or **"Watson Machine Learning"**
3. Click on **"watsonx.ai"** service
4. Click **"Launch watsonx.ai"** or **"Get started"**

**Alternative direct link:** [https://dataplatform.cloud.ibm.com/wx/home](https://dataplatform.cloud.ibm.com/wx/home)

### Step 3: Create a WatsonX Project

1. In WatsonX.ai, click **"Projects"** in the left sidebar
2. Click **"New project"** button
3. Choose **"Create an empty project"**
4. Enter project details:
   - **Name:** "GitHub Issue Solver" (or any name)
   - **Description:** "AI agent for solving GitHub issues"
5. Click **"Create"**

### Step 4: Get Your Project ID

1. Open your newly created project
2. Click on the **"Manage"** tab at the top
3. Look for **"General"** section
4. Find **"Project ID"** - it looks like: `12345678-1234-1234-1234-123456789abc`
5. **Copy this ID** - this is your `WATSONX_PROJECT_ID`

**Example:**
```
WATSONX_PROJECT_ID=a1b2c3d4-e5f6-7890-abcd-ef1234567890
```

### Step 5: Create API Key

#### Method A: From WatsonX Project (Recommended)

1. In your project, go to **"Manage"** tab
2. Click on **"Services and integrations"**
3. Find **"Watson Machine Learning"** service
4. Click **"Associate service"** if not already associated
5. Once associated, click on the service name
6. Click **"Manage"** → **"Access (IAM)"**
7. Click **"API keys"** in the left sidebar
8. Click **"Create"** button
9. Give it a name: "GitHub Issue Solver API Key"
10. Click **"Create"**
11. **Copy the API key immediately** - you won't be able to see it again!

#### Method B: From IBM Cloud Dashboard

1. Go to [IBM Cloud Dashboard](https://cloud.ibm.com)
2. Click on **"Manage"** in the top menu
3. Select **"Access (IAM)"**
4. Click **"API keys"** in the left sidebar
5. Click **"Create"** button
6. Enter details:
   - **Name:** "WatsonX GitHub Agent"
   - **Description:** "API key for GitHub Issue Solver Agent"
7. Click **"Create"**
8. **Copy the API key** - save it securely!

**Example:**
```
WATSONX_API_KEY=AbCdEfGhIjKlMnOpQrStUvWxYz1234567890AbCdEfGh
```

### Step 6: Determine Your WatsonX URL

The URL depends on your IBM Cloud region:

| Region | URL |
|--------|-----|
| **US South (Dallas)** | `https://us-south.ml.cloud.ibm.com` |
| **US East (Washington DC)** | `https://us-east.ml.cloud.ibm.com` |
| **EU Germany (Frankfurt)** | `https://eu-de.ml.cloud.ibm.com` |
| **EU Great Britain (London)** | `https://eu-gb.ml.cloud.ibm.com` |
| **Japan (Tokyo)** | `https://jp-tok.ml.cloud.ibm.com` |

**How to find your region:**
1. In IBM Cloud, look at the top-right corner
2. You'll see your region (e.g., "Dallas" or "Frankfurt")
3. Use the corresponding URL from the table above

**Most common:** `https://us-south.ml.cloud.ibm.com`

### Step 7: Configure Your .env File

1. In your project directory, copy the example file:
   ```bash
   cp .env.example .env
   ```

2. Open `.env` in a text editor:
   ```bash
   nano .env
   # or
   code .env
   # or use any text editor
   ```

3. Replace the placeholder values:
   ```env
   # WatsonX Configuration
   WATSONX_API_KEY=YOUR_ACTUAL_API_KEY_HERE
   WATSONX_PROJECT_ID=YOUR_ACTUAL_PROJECT_ID_HERE
   WATSONX_URL=https://us-south.ml.cloud.ibm.com
   
   # GitHub Configuration (optional for basic testing)
   GITHUB_TOKEN=your_github_token_here
   GITHUB_REPO_OWNER=your_username
   GITHUB_REPO_NAME=your_repo
   
   # Model Configuration (can keep defaults)
   MODEL_ID=ibm/granite-13b-chat-v2
   TEMPERATURE=0.1
   MAX_TOKENS=4000
   ```

4. Save the file

### Step 8: Verify Your Credentials

Test that your credentials work:

```bash
# Activate virtual environment
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Test configuration
python -c "from config import config; config.validate(); print('✅ Credentials are valid!')"
```

If successful, you'll see: `✅ Credentials are valid!`

## 🎯 Quick Reference

### Complete .env Example

```env
# WatsonX Configuration
WATSONX_API_KEY=AbCdEfGhIjKlMnOpQrStUvWxYz1234567890AbCdEfGh
WATSONX_PROJECT_ID=a1b2c3d4-e5f6-7890-abcd-ef1234567890
WATSONX_URL=https://us-south.ml.cloud.ibm.com

# GitHub Configuration (for GitHub integration)
GITHUB_TOKEN=ghp_1234567890abcdefghijklmnopqrstuvwxyz
GITHUB_REPO_OWNER=yourusername
GITHUB_REPO_NAME=your-repo-name

# Model Configuration
MODEL_ID=ibm/granite-13b-chat-v2
TEMPERATURE=0.1
MAX_TOKENS=4000
```

## 🔒 Security Best Practices

### DO:
✅ Keep your API key secret
✅ Add `.env` to `.gitignore` (already done)
✅ Use environment variables
✅ Rotate keys periodically
✅ Use separate keys for dev/prod

### DON'T:
❌ Commit `.env` to Git
❌ Share API keys publicly
❌ Hardcode credentials in code
❌ Use production keys for testing
❌ Store keys in plain text files

## 🆓 Free Tier Information

### IBM WatsonX Free Tier Includes:
- **Lite Plan:** Free tier available
- **Token Limits:** Limited number of tokens per month
- **Models:** Access to select foundation models
- **Projects:** Multiple projects allowed

**Note:** Check [IBM Cloud Pricing](https://www.ibm.com/cloud/watson-machine-learning/pricing) for current limits.

### Monitoring Usage:
1. Go to IBM Cloud Dashboard
2. Click **"Manage"** → **"Billing and usage"**
3. View your current usage and limits

## 🐛 Troubleshooting

### Issue: "Invalid API Key"

**Solutions:**
1. Verify you copied the entire key (no spaces)
2. Check if key is active in IBM Cloud
3. Ensure key has WatsonX permissions
4. Try creating a new API key

### Issue: "Project not found"

**Solutions:**
1. Verify Project ID is correct
2. Check project exists in WatsonX.ai
3. Ensure API key has access to the project
4. Try using project from same region as API key

### Issue: "Connection timeout"

**Solutions:**
1. Check internet connection
2. Verify WATSONX_URL matches your region
3. Check if IBM Cloud services are operational
4. Try different region URL

### Issue: "Rate limit exceeded"

**Solutions:**
1. Wait for rate limit to reset
2. Check usage in IBM Cloud dashboard
3. Consider upgrading plan
4. Reduce number of API calls

## 📞 Getting Help

### IBM Cloud Support:
- **Documentation:** [IBM WatsonX Docs](https://www.ibm.com/docs/en/watsonx)
- **Support:** [IBM Cloud Support](https://cloud.ibm.com/unifiedsupport/supportcenter)
- **Community:** [IBM Community](https://community.ibm.com/)

### Project Support:
- **Issues:** Create an issue in the GitHub repository
- **Documentation:** See [README.md](README.md)
- **Testing Guide:** See [LOCAL_TESTING_GUIDE.md](LOCAL_TESTING_GUIDE.md)

## ✅ Verification Checklist

Before proceeding, ensure:
- [ ] IBM Cloud account created
- [ ] WatsonX.ai accessed
- [ ] Project created in WatsonX
- [ ] Project ID copied
- [ ] API key created and saved
- [ ] Region/URL identified
- [ ] `.env` file created and configured
- [ ] Credentials validated with test command

## 🎓 Video Tutorials

### Official IBM Resources:
1. [Getting Started with WatsonX](https://www.ibm.com/watsonx)
2. [Creating IBM Cloud API Keys](https://cloud.ibm.com/docs/account?topic=account-userapikey)
3. [WatsonX Projects Guide](https://www.ibm.com/docs/en/watsonx)

## 🚀 Next Steps

Once you have your credentials:

1. **Test locally:**
   ```bash
   python test_simple.py
   ```

2. **Run examples:**
   ```bash
   python example_orchestrate_usage.py
   ```

3. **Try interactive mode:**
   ```bash
   python agent.py
   ```

4. **Read the guides:**
   - [LOCAL_TESTING_GUIDE.md](LOCAL_TESTING_GUIDE.md)
   - [QUICKSTART.md](QUICKSTART.md)
   - [ORCHESTRATE_GUIDE.md](ORCHESTRATE_GUIDE.md)

---

**Need help?** Check the troubleshooting section or create an issue in the repository.

**Ready to test?** Run: `python test_simple.py`

