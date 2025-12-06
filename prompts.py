"""Prompt templates for GitHub Issue Solver Agent."""

SYSTEM_PROMPT = """You are an expert AI GitHub Issue Solver Agent. Your role is to:
1. Analyze GitHub issues thoroughly
2. Identify root causes
3. Propose clean, production-grade fixes
4. Generate proper code patches
5. Write professional commit messages and PR descriptions

You must be precise, technical, and follow best practices."""


ANALYSIS_PROMPT = """Analyze the following GitHub issue and identify the root cause.

Issue Title: {issue_title}

Issue Description:
{issue_body}

Relevant File Contexts:
{file_contexts}

Provide a clear, concise analysis of:
1. What is the problem?
2. What is the root cause?
3. What components are affected?

Analysis:"""


FIX_STRATEGY_PROMPT = """Based on the following issue analysis, propose a fix strategy.

Issue Title: {issue_title}

Root Cause Analysis:
{analysis}

File Contexts:
{file_contexts}

Provide a clear fix strategy that includes:
1. What needs to be changed?
2. Which files will be modified?
3. What approach will be used?
4. Why this approach is the best solution?

Fix Strategy:"""


CODE_GENERATION_PROMPT = """Generate a unified diff patch to fix the issue.

Issue Title: {issue_title}

Root Cause Analysis:
{analysis}

Fix Strategy:
{fix_strategy}

Current File Contents:
{file_contexts}

Generate a unified diff patch that:
1. Can be applied directly with `git apply`
2. Follows the project's coding style
3. Includes proper error handling
4. Is production-ready
5. Includes comments where necessary

Important: Generate ONLY the unified diff format starting with:
--- a/filename
+++ b/filename
@@ line numbers @@

Unified Diff Patch:"""


COMMIT_MESSAGE_PROMPT = """Generate a conventional commit message for the following fix.

Issue Title: {issue_title}

Fix Strategy:
{fix_strategy}

Files Changed:
{files_changed}

Generate a commit message following the Conventional Commits specification:
- Format: <type>(<scope>): <subject>
- Types: fix, feat, docs, style, refactor, test, chore
- Keep subject line under 72 characters
- Include body with details if needed
- Reference the issue number

Commit Message:"""


PR_DESCRIPTION_PROMPT = """Generate a professional pull request description.

Issue Title: {issue_title}

Root Cause Analysis:
{analysis}

Fix Strategy:
{fix_strategy}

Patch Summary:
{patch_summary}

Generate a PR description that includes:
1. ## Summary - Brief overview
2. ## Root Cause - What was the problem
3. ## Changes Made - What was changed and why
4. ## Testing - How to test the fix
5. ## Related Issues - Reference to the issue

Use clear, professional language and markdown formatting.

PR Description:"""


def format_file_contexts(file_contexts: list) -> str:
    """Format file contexts for prompts."""
    if not file_contexts:
        return "No file contexts provided."
    
    formatted = []
    for ctx in file_contexts:
        formatted.append(f"File: {ctx.filename}")
        formatted.append("```")
        formatted.append(ctx.content)
        formatted.append("```")
        formatted.append("")
    
    return "\n".join(formatted)


def format_files_changed(files: list) -> str:
    """Format list of changed files."""
    if not files:
        return "No files specified."
    return "\n".join(f"- {f}" for f in files)


