"""Unit tests for GitHub Issue Solver Agent."""

import pytest
from unittest.mock import Mock, patch, MagicMock
from models import IssueInput, IssueSolution, FileContext
from agent import GitHubIssueSolverAgent


@pytest.fixture
def sample_issue_input():
    """Sample issue input for testing."""
    return IssueInput(
        issue_title="Bug: Application crashes on startup",
        issue_body="The application crashes with TypeError",
        file_contexts=[
            FileContext(
                filename="src/main.py",
                content="def main():\n    config = None\n    print(config['key'])",
                language="python"
            )
        ],
        issue_number=42
    )


@pytest.fixture
def sample_solution():
    """Sample solution for testing."""
    return IssueSolution(
        analysis="The issue is caused by accessing a None object",
        fix_strategy="Initialize config properly before accessing",
        patch="--- a/src/main.py\n+++ b/src/main.py\n@@ -1,3 +1,4 @@\n def main():\n-    config = None\n+    config = load_config()\n     print(config['key'])",
        commit_message="fix(main): initialize config before access\n\nFixes #42",
        pr_description="## Summary\nFixed config initialization issue",
        confidence_score=0.85,
        files_changed=["src/main.py"]
    )


class TestGitHubIssueSolverAgent:
    """Test cases for GitHubIssueSolverAgent."""
    
    @patch('agent.WatsonXClient')
    @patch('agent.GitHubClient')
    def test_agent_initialization(self, mock_github, mock_watsonx):
        """Test agent initialization."""
        agent = GitHubIssueSolverAgent()
        
        assert agent.watsonx_client is not None
        assert agent.github_client is not None
    
    @patch('agent.WatsonXClient')
    @patch('agent.GitHubClient')
    def test_solve_issue_from_json(
        self,
        mock_github,
        mock_watsonx,
        sample_issue_input,
        sample_solution
    ):
        """Test solving issue from JSON input."""
        # Setup mocks
        mock_watsonx_instance = Mock()
        mock_watsonx_instance.solve_issue.return_value = sample_solution
        mock_watsonx.return_value = mock_watsonx_instance
        
        # Create agent and solve
        agent = GitHubIssueSolverAgent()
        issue_json = sample_issue_input.model_dump()
        solution = agent.solve_issue_from_json(issue_json)
        
        # Assertions
        assert solution.analysis == sample_solution.analysis
        assert solution.fix_strategy == sample_solution.fix_strategy
        assert solution.patch == sample_solution.patch
        mock_watsonx_instance.solve_issue.assert_called_once()
    
    @patch('agent.WatsonXClient')
    @patch('agent.GitHubClient')
    def test_solve_github_issue(
        self,
        mock_github,
        mock_watsonx,
        sample_issue_input,
        sample_solution
    ):
        """Test solving GitHub issue by number."""
        # Setup mocks
        mock_github_instance = Mock()
        mock_github_instance.fetch_issue.return_value = sample_issue_input
        mock_github_instance.add_file_contexts.return_value = sample_issue_input
        mock_github.return_value = mock_github_instance
        
        mock_watsonx_instance = Mock()
        mock_watsonx_instance.solve_issue.return_value = sample_solution
        mock_watsonx.return_value = mock_watsonx_instance
        
        # Create agent and solve
        agent = GitHubIssueSolverAgent()
        solution = agent.solve_github_issue(
            issue_number=42,
            file_paths=["src/main.py"],
            create_pr=False
        )
        
        # Assertions
        assert solution == sample_solution
        mock_github_instance.fetch_issue.assert_called_once_with(42)
        mock_github_instance.add_file_contexts.assert_called_once()
        mock_watsonx_instance.solve_issue.assert_called_once()
    
    @patch('agent.WatsonXClient')
    @patch('agent.GitHubClient')
    def test_solve_github_issue_with_pr(
        self,
        mock_github,
        mock_watsonx,
        sample_issue_input,
        sample_solution
    ):
        """Test solving issue and creating PR."""
        # Setup mocks
        mock_github_instance = Mock()
        mock_github_instance.fetch_issue.return_value = sample_issue_input
        mock_github_instance.add_file_contexts.return_value = sample_issue_input
        mock_github_instance.create_pr_from_solution.return_value = "https://github.com/pr/1"
        mock_github.return_value = mock_github_instance
        
        mock_watsonx_instance = Mock()
        mock_watsonx_instance.solve_issue.return_value = sample_solution
        mock_watsonx.return_value = mock_watsonx_instance
        
        # Create agent and solve
        agent = GitHubIssueSolverAgent()
        solution = agent.solve_github_issue(
            issue_number=42,
            file_paths=["src/main.py"],
            create_pr=True
        )
        
        # Assertions
        assert solution == sample_solution
        mock_github_instance.create_pr_from_solution.assert_called_once()
        mock_github_instance.add_comment_to_issue.assert_called_once()
    
    @patch('agent.WatsonXClient')
    @patch('agent.GitHubClient')
    def test_batch_solve_issues(
        self,
        mock_github,
        mock_watsonx,
        sample_issue_input,
        sample_solution
    ):
        """Test batch solving multiple issues."""
        # Setup mocks
        mock_github_instance = Mock()
        mock_github_instance.fetch_issue.return_value = sample_issue_input
        mock_github_instance.add_file_contexts.return_value = sample_issue_input
        mock_github.return_value = mock_github_instance
        
        mock_watsonx_instance = Mock()
        mock_watsonx_instance.solve_issue.return_value = sample_solution
        mock_watsonx.return_value = mock_watsonx_instance
        
        # Create agent and batch solve
        agent = GitHubIssueSolverAgent()
        solutions = agent.batch_solve_issues(
            issue_numbers=[42, 43, 44],
            file_paths=["src/main.py"],
            create_prs=False
        )
        
        # Assertions
        assert len(solutions) == 3
        assert all(s == sample_solution for s in solutions)
        assert mock_github_instance.fetch_issue.call_count == 3
    
    @patch('agent.WatsonXClient')
    @patch('agent.GitHubClient')
    @patch('builtins.open', create=True)
    def test_solve_and_export_json(
        self,
        mock_open,
        mock_github,
        mock_watsonx,
        sample_issue_input,
        sample_solution
    ):
        """Test solving and exporting to JSON."""
        # Setup mocks
        mock_watsonx_instance = Mock()
        mock_watsonx_instance.solve_issue.return_value = sample_solution
        mock_watsonx.return_value = mock_watsonx_instance
        
        mock_file = MagicMock()
        mock_open.return_value.__enter__.return_value = mock_file
        
        # Create agent and export
        agent = GitHubIssueSolverAgent()
        issue_json = sample_issue_input.model_dump()
        output_file = agent.solve_and_export_json(issue_json, "test_output.json")
        
        # Assertions
        assert output_file == "test_output.json"
        mock_open.assert_called_once_with("test_output.json", "w")
        mock_file.write.assert_called()


class TestModels:
    """Test cases for data models."""
    
    def test_issue_input_creation(self):
        """Test IssueInput model creation."""
        issue = IssueInput(
            issue_title="Test Issue",
            issue_body="Test body",
            file_contexts=[]
        )
        
        assert issue.issue_title == "Test Issue"
        assert issue.issue_body == "Test body"
        assert len(issue.file_contexts) == 0
    
    def test_file_context_creation(self):
        """Test FileContext model creation."""
        file_ctx = FileContext(
            filename="test.py",
            content="print('hello')",
            language="python"
        )
        
        assert file_ctx.filename == "test.py"
        assert file_ctx.language == "python"
    
    def test_issue_solution_creation(self, sample_solution):
        """Test IssueSolution model creation."""
        assert sample_solution.analysis is not None
        assert sample_solution.fix_strategy is not None
        assert sample_solution.patch is not None
        assert sample_solution.commit_message is not None
        assert sample_solution.pr_description is not None
        assert sample_solution.confidence_score == 0.85


if __name__ == "__main__":
    pytest.main([__file__, "-v"])


