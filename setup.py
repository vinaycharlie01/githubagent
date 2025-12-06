"""Setup configuration for GitHub Issue Solver Agent."""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="github-issue-solver-agent",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="AI-powered GitHub issue solver using WatsonX Agent Kit",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/watsonxagent",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Bug Tracking",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
    python_requires=">=3.9",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "github-issue-solver=agent:main",
        ],
    },
    include_package_data=True,
    keywords="github issues ai watsonx automation agent",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/watsonxagent/issues",
        "Source": "https://github.com/yourusername/watsonxagent",
        "Documentation": "https://github.com/yourusername/watsonxagent/blob/main/README.md",
    },
)


