# RobotFrameworkAutomation

This is a Robot Framework automation framework implementing Page Object Model for UI testing and a model for API testing, with reusable keywords and data-driven capabilities.

## Demo Sites Used
- **UI**: https://the-internet.herokuapp.com/login (Login page)
- **API**: https://reqres.in/api/users (User management)

## Project Structure
- `tests/`: Test case files (.robot)
- `resources/`: Reusable keywords (.robot files)
- `libraries/`: Custom Python libraries for POM and API models
- `pages/`: Page Object Model classes for UI
- `apis/`: API model classes
- `data/`: Test data files (CSV for data-driven tests)

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. For UI tests, ensure ChromeDriver is installed (SeleniumLibrary handles it automatically)

## Running Tests
- UI Tests: `robot tests/ui_login_tests.robot`
- API Tests: `robot tests/api_user_tests.robot`
- All Tests: `robot tests/`

## Features
- Page Object Model for maintainable UI tests (Python classes in `pages/`, used via `libraries/ui_lib.py`)
- API models for structured API testing (Python classes in `apis/`, used via `libraries/api_lib.py`)
- Reusable keywords in `resources/` files
- Data-driven tests using CSV files with DataDriver library