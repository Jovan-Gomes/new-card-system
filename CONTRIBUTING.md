# Contributing to Petrol Pump Card System

Welcome! This document outlines the project structure and how to contribute to this application.

## 🏗 Project Structure

- `main.py`: Entry point of the application.
- `core/`: Core logic and backend integrations.
  - `supabase_client.py`: Supabase authentication and database interactions.
  - `models.py`: Data models (Customer, Transaction).
  - `validation.py`: Regex-based input validation logic.
  - `utils.py`: Shared utilities (Worker threads, etc.).
  - `logger.py`: Application-wide logging configuration.
- `ui/`: PyQt6 user interface components.
  - `main_window.py`: The primary dashboard container.
  - `sidebar.py`: Navigation menu.
  - `style.qss`: Global "Emerald & Forest" design system.
  - `pages/`: Individual application modules (Dashboard, Issue Card, etc.).
- `assets/`: Images and static assets.
- `fonts/`: Custom typography (Inter font family).
- `tests/`: Automated test suite.

## 🛠 Development Workflow

1.  **Environment Setup:**
    - Create a `.env` file based on the required Supabase credentials.
    - Install dependencies: `pip install -r requirements.txt`.
2.  **Code Style:**
    - All UI styles should be added to `ui/style.qss` rather than hardcoded in Python.
    - Use `core/logger.py` for all error and info logging.
3.  **Testing:**
    - Always run tests before submitting changes: `python -m pytest tests`.
    - Add new tests in the `tests/` directory for any new core logic.

## 🎨 UI/UX Guidelines
- Follow the "Emerald & Forest" color palette defined in `style.qss`.
- Use the `Worker` class in `core/utils.py` for any operation that takes more than 100ms (database calls, file I/O) to keep the UI responsive.
