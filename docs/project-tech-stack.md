---
version: 1.0.0
date: 2025-10-18
status: active
---

# Testing Project Tech Stack

## Core Requirements

**NOTE**: This stack is specifically designed for testing projects that test external web applications through UI and REST API.

## Stack Components

### Test Framework
- **pytest** - Primary test framework
  - Use for: All test execution, fixtures, parametrization
  - Docs: [https://docs.pytest.org/]
  
- **pytest-xdist** - Parallel test execution
  - Use for: Running tests in parallel, distributed testing
  - Docs: [https://pytest-xdist.readthedocs.io/]

- **pytest-rerunfailures** - Retry flaky tests
  - Use for: Automatic retry of flaky tests
  - Docs: [https://github.com/pytest-dev/pytest-rerunfailures]

- **pytest-timeout** - Test timeout management
  - Use for: Setting timeouts for tests to avoid hangs
  - Docs: [https://pypi.org/project/pytest-timeout/]

### UI Testing
- **playwright** - Browser automation
  - Use for: UI testing, browser automation, web scraping
  - Browsers: Chromium, Firefox, WebKit
  - Docs: [https://playwright.dev/python/]

- **pytest-playwright** - Playwright integration for pytest
  - Use for: Playwright fixtures, automatic screenshot/video capture
  - Docs: [https://github.com/microsoft/playwright-pytest]

### API Testing
- **httpx** - Async/sync HTTP client
  - Use for: REST API testing, HTTP requests
  - Docs: [https://www.python-httpx.org/]

### Data Validation 
- **pydantic** - Data validation & serialization
  - Use for: API request/response models, test data validation
  - Docs: [https://docs.pydantic.dev/latest/]

### Test Data Management
- **faker** - Fake data generation
  - Use for: Generating realistic test data (names, emails, addresses)
  - Docs: [https://faker.readthedocs.io/]

- **factory-boy** - Test fixtures replacement
  - Use for: Creating complex test data objects, factories
  - Docs: [https://factoryboy.readthedocs.io/]

### Configuration
- **pydantic-settings** - Settings management
  - Use for: Test configuration, environment variables
  - Docs: [https://docs.pydantic.dev/latest/concepts/pydantic_settings/]

### Logging
- **loguru** - Structured logging
  - Use for: Multi-level, informative logging, contextual logging with structured output
  - Docs: [https://loguru.readthedocs.io/en/stable/]

### Database
- **sqlalchemy** - ORM & database toolkit
  - Use for: Database interactions, schema management
  - Docs: [https://docs.sqlalchemy.org/en/20/]

- **SQLModel** - SQLAlchemy + Pydantic integration
  - Use for: Simplified database models with validation
  - Docs: [https://sqlmodel.tiangolo.com/]

### Reporting
- **allure-pytest** - Allure test reporting
  - Use for: Rich test reports with screenshots, videos, and logs
  - Docs: [https://docs.qameta.io/allure/]

- **pytest-html** - HTML test reports
  - Use for: Simple HTML reports, alternative to Allure
  - Docs: [https://pytest-html.readthedocs.io/]

### Code Quality
- **ruff** - Linting & formatting
  - Use for: Code standards enforcement, code formatting
  - Docs: [https://docs.astral.sh/ruff/]

- **ty** - Static type checking
  - Use for: Type safety validation
  - Docs: [https://docs.astral.sh/ty/]

### Project Management
- **uv** - Dependency & project management
  - Use for: Package management, virtual environments
  - Priority: Start all testing projects with uv setup
  - Docs: [https://docs.astral.sh/uv/]
