# Selenium Pytest Automation Framework

A beginner QA automation portfolio project using Python, Selenium WebDriver, and Pytest.

## Project Overview

This project automates login and homepage validation scenarios on the SauceDemo website.

## Tools and Technologies

- Python
- Selenium WebDriver
- Pytest
- Git and GitHub
- Jenkins
- GitHub Actions

## Test Coverage

- Valid login
- Invalid login
- Multiple invalid credential combinations
- Homepage title validation

## Test Execution

Run the tests locally using:

```bash
pytest -v
```

## CI/CD

- GitHub Actions executes tests automatically on pushes and pull requests to `main`.
- Jenkins fetches the project from GitHub and executes the Pytest suite.

## Test Results

The current suite contains six automated tests.