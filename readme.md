# Intelligent Code Review Bot

An AI-powered developer tool that automatically reviews pull requests,
detects bugs, analyzes code quality, and suggests optimizations.

## Features

- GitHub Pull Request integration
- Static code analysis
- AI-powered code reasoning
- Algorithm optimization suggestions
- Security vulnerability detection
- Code quality scoring

## Tech Stack

Backend:
- Python
- FastAPI

AI:
- OpenAI / Claude compatible API

Static Analysis:
- Pylint
- Radon
- Bandit

## How It Works

1. Developer opens a Pull Request
2. GitHub sends a webhook event
3. Backend fetches modified files
4. Static analysis runs
5. AI performs deep code review
6. Quality score calculated
7. Bot posts review comment on PR