---
version: 1.0.0
date: 2025-10-18
status: active
---

# UV Package Manager Guide

**UV** - an extremely fast Python package and project manager (10-100x faster than pip), written in Rust.

## Why UV?

**Replaces multiple tools**: pip, pip-tools, pipx, poetry, pyenv, virtualenv, twine
**Advantages**:
- ⚡ 10-100x faster than pip
- 🗂️ Universal lockfile for reproducibility
- 🐍 Python version management
- 💾 Global cache for disk space savings
- 🏢 Workspace support

## Installation

```fish
# macOS and Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Verify installation
uv --version
```

## Core Concepts

### 1. Python Version Management

```fish
# Install Python versions
uv python install 3.12
uv python install 3.12 3.13

# List installed versions
uv python list

# Pin version for project
uv python pin 3.12

# Show current version
uv python find
```

**Result**: creates `.python-version` file with version specification

### 2. Creating Projects

```fish
# Create new project
uv init my-project
cd my-project

# Create project with specific Python version
uv init my-project --python 3.12

# Create application (with entry point)
uv init my-app --app

# Create library (for publishing)
uv init my-lib --lib
```

**Project structure**:
```
my-project/
├── .python-version    # Pinned Python version
├── pyproject.toml     # Configuration and dependencies
├── uv.lock            # Lockfile for reproducibility
├── README.md
```

### 3. Dependency Management

```fish
# Add dependency
uv add httpx
uv add "fastapi>=0.100.0"

# Add dev dependency
uv add --dev pytest ruff

# Add optional dependency
uv add --optional web fastapi uvicorn

# Remove dependency
uv remove httpx

# Update dependency
uv lock --upgrade-package httpx

# Update all dependencies
uv lock --upgrade
```

### 4. Environment Synchronization

```fish
# Create/update venv and install dependencies
uv sync

# Install only production dependencies
uv sync --no-dev

# Install with additional groups
uv sync --extra web --extra cli

# Install all additional groups
uv sync --all-extras
```

**Important**: `uv sync` always uses `uv.lock` for deterministic installation

### 5. Running Code

```fish
# Run Python script in project
uv run python script.py

# Run command in project venv
uv run pytest
uv run ruff check

# Run module
uv run -m pytest

# Run with additional dependencies
uv run --extra web uvicorn app:app
```

### 6. Working with Tools

```fish
# Run tool without installation (ephemeral)
uvx ruff check
uvx black .
uvx mypy src/

# Install tool globally
uv tool install ruff
uv tool install pytest

# List installed tools
uv tool list

# Update tool
uv tool upgrade ruff

# Remove tool
uv tool uninstall ruff
```

### 7. Lockfile and Reproducibility

```fish
# Create/update lockfile
uv lock

# Update specific package
uv lock --upgrade-package httpx

# Check lockfile freshness
uv lock --check
```

**uv.lock**:
- Contains exact versions of all dependencies
- Platform-independent
- Always commit to git
- Guarantees identical environment on all machines

## pyproject.toml Configuration

```toml
[build-system]
# UV build backend (recommended for pure Python projects)
requires = ["uv_build>=0.9.3,<0.10.0"]
build-backend = "uv_build"

# Alternative: hatchling (for projects with C-extensions)
# requires = ["hatchling"]
# build-backend = "hatchling.build"

[project]
name = "my-project"
version = "0.1.0"
description = "Project description"
readme = "README.md"
requires-python = ">=3.12"
dependencies = [
    "httpx>=0.27.0",
    "pydantic>=2.0.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0.0",
    "ruff>=0.6.0",
]
web = [
    "fastapi>=0.110.0",
    "uvicorn>=0.27.0",
]

[tool.uv]
# UV-specific settings
dev-dependencies = [
    "pytest>=8.0.0",
    "pytest-cov>=4.1.0",
]

[tool.uv.sources]
# Dependency sources (optional)
# my-package = { git = "https://github.com/user/repo.git" }

[tool.uv.build-backend]
# UV build backend configuration (optional)
# module-name = "my_project"  # Defaults to project.name normalized
# module-root = "src"         # Defaults to "src"
```

## Workspaces (Monorepos)

```toml
# pyproject.toml at workspace root
[tool.uv.workspace]
members = [
    "packages/core",
    "packages/api",
    "packages/cli",
]
```

```fish
# Synchronize entire workspace
uv sync --workspace

# Add dependency to specific package
uv add --package my-api httpx
```

## Docker Integration

```dockerfile
# Dockerfile with UV
FROM python:3.12-slim

# Install UV
COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

# Copy project files
WORKDIR /app
COPY pyproject.toml uv.lock ./

# Install dependencies
RUN uv sync --frozen --no-cache --no-dev

# Copy source code
COPY . .

# Run application
CMD ["uv", "run", "python", "-m", "my_project"]
```

**Docker best practices**:
- Use `--frozen` to use existing lockfile without updating
- Use `--no-cache` to not create cache in image
- Copy `pyproject.toml` and `uv.lock` separately for better layer caching

## CI/CD Integration

### GitHub Actions

```yaml
name: CI

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Install uv
        uses: astral-sh/setup-uv@v3
        with:
          enable-cache: true
          cache-dependency-glob: "uv.lock"
      
      - name: Set up Python
        run: uv python install
      
      - name: Install dependencies
        run: uv sync --all-extras --dev
      
      - name: Run tests
        run: uv run pytest
```

### GitLab CI/CD

```yaml
image: python:3.12

before_script:
  - curl -LsSf https://astral.sh/uv/install.sh | sh
  - export PATH="$HOME/.local/bin:$PATH"
  - uv sync --frozen

test:
  script:
    - uv run pytest
```

## Migration from Other Tools

### From pip/requirements.txt

```fish
# Create project from requirements.txt
uv init
uv add -r requirements.txt

# Or import dependencies
cat requirements.txt | xargs uv add
```

## Useful Commands

```fish
# Show dependency tree
uv tree

# Show outdated packages
uv pip list --outdated

# Clear cache
uv cache clean

# Show package information
uv pip show httpx

# Export to requirements.txt
uv pip compile pyproject.toml -o requirements.txt

# Check pyproject.toml
uv check
```

## Best Practices

### 1. Project Structure
- ✅ Use `uv init` for creating new projects
- ✅ Always pin Python version via `uv python pin`
- ✅ Use src-layout (`src/package_name/`)

### 2. Dependency Management
- ✅ Separate dev and production dependencies
- ✅ Use optional-dependencies for different profiles
- ✅ Specify minimum versions (`package>=1.0.0`)
- ❌ Don't commit `.venv/` to git

### 3. Lockfile
- ✅ Always commit `uv.lock` to git
- ✅ Use `uv sync --frozen` in CI/CD
- ✅ Regularly update dependencies (`uv lock --upgrade`)
- ✅ Check lockfile before committing (`uv lock --check`)

### 4. Running Code
- ✅ Use `uv run` instead of activating venv
- ✅ Use `uv sync` before `uv run` for synchronization
- ❌ Don't manually use `source .venv/bin/activate`

### 5. CI/CD
- ✅ Cache `~/.cache/uv` for speedup
- ✅ Use `--frozen` for deterministic installation
- ✅ Check lockfile freshness (`uv lock --check`)

### 6. Docker
- ✅ Use official UV image
- ✅ Apply multi-stage builds
- ✅ Copy lockfile for layer caching
- ✅ Use `--no-dev` for production images

## UV Configuration

### Global Configuration

File: `~/.config/uv/uv.toml` (Linux/macOS) or `%APPDATA%\uv\uv.toml` (Windows)

```toml
[pip]
# Default package index
index-url = "https://pypi.org/simple"

# Additional indexes
extra-index-url = ["https://my-private-index.com/simple"]

# Cache
cache-dir = "~/.cache/uv"

[tool.uv]
# Dependency resolution strategy
resolution = "highest"  # or "lowest-direct"

# Prefer binary wheels
prefer-binary = true
```

### Project Configuration

In `pyproject.toml`:

```toml
[tool.uv]
# Resolution strategy
resolution = "highest"

# Platforms for lockfile
environments = ["linux", "macos", "windows"]

# Dev dependencies (alternative to project.optional-dependencies)
dev-dependencies = [
    "pytest>=8.0.0",
]

# Override sources
[tool.uv.sources]
my-package = { git = "https://github.com/user/repo" }
another-package = { path = "../another-package" }
```

## Environment Variables

```fish
# Cache directory
set -x UV_CACHE_DIR ~/.cache/uv

# Package index
set -x UV_INDEX_URL https://pypi.org/simple

# Logging level
set -x UV_VERBOSE 1

# Use system Python
set -x UV_SYSTEM_PYTHON 1

# Network request timeout
set -x UV_HTTP_TIMEOUT 30
```

## Troubleshooting

### Issue: Slow dependency installation
```fish
# Clear cache
uv cache clean

# Prefer binary packages
uv sync --prefer-binary
```

### Issue: Dependency conflicts
```fish
# Show dependency tree
uv tree

# Try lowest-direct strategy
uv lock --resolution lowest-direct
```

### Issue: Outdated lockfile
```fish
# Check freshness
uv lock --check

# Update lockfile
uv lock
```

### Issue: Need old Python version
```fish
# Install specific version
uv python install 3.10.5

# Pin for project
uv python pin 3.10.5
```

## Commands Comparison

| Task              | pip                      | poetry               | uv              |
| ----------------- | ------------------------ | -------------------- | --------------- |
| Create project    | -                        | `poetry new`         | `uv init`       |
| Add dependency    | `pip install pkg`        | `poetry add pkg`     | `uv add pkg`    |
| Remove dependency | `pip uninstall pkg`      | `poetry remove pkg`  | `uv remove pkg` |
| Install all       | `pip install -r req.txt` | `poetry install`     | `uv sync`       |
| Update lockfile   | `pip-compile`            | `poetry lock`        | `uv lock`       |
| Run command       | `python`                 | `poetry run python`  | `uv run python` |
| Show tree         | `pipdeptree`             | `poetry show --tree` | `uv tree`       |
| Create venv       | `python -m venv`         | automatic            | automatic       |

## Build Backend

UV provides its own build backend (`uv_build`) for package building:

### When to use uv_build
✅ **Recommended for**:
- Pure Python projects (99% of cases)
- Maximum UV integration
- Fast building and validation
- Projects without C-extensions

### When to use hatchling/setuptools
⚠️ **Required for**:
- Projects with C/C++ extensions
- Complex build scripts
- Legacy projects with custom build logic

### uv_build Configuration

```toml
[build-system]
requires = ["uv_build>=0.9.3,<0.10.0"]
build-backend = "uv_build"

[tool.uv.build-backend]
# Module name (defaults to normalized project.name)
module-name = "my_project"

# Module root directory (defaults to "src")
module-root = "src"

# For namespace packages
# module-name = "foo.bar"
# namespace = true

# Additional files in source distribution
source-include = [
    "tests/**",
    "docs/**",
]

# Exclusions
source-exclude = [
    "*.pyc",
    "__pycache__",
]
```

### Build Package

```fish
# Build wheel and source distribution
uv build

# Wheel only
uv build --wheel

# Source distribution only
uv build --sdist

# Publish to PyPI
uv publish
```

## Useful Links

- 📖 [Official Documentation](https://docs.astral.sh/uv/)
- 🏗️ [UV Build Backend](https://docs.astral.sh/uv/concepts/build-backend/)
- 🚀 [GitHub Repository](https://github.com/astral-sh/uv)
- 📊 [Benchmarks](https://github.com/astral-sh/uv/blob/main/BENCHMARKS.md)
- 🐛 [Issue Tracker](https://github.com/astral-sh/uv/issues)
- 💬 [Discord Community](https://discord.com/invite/astral-sh)
