# First Clean Repository

A beginner-friendly Python project demonstrating proper repository setup, virtual environment management, dependency tracking, and secure environment variable handling.

## Features

- Uses a Python virtual environment.
- Manages dependencies with `requirements.txt`.
- Loads environment variables using `python-dotenv`.
- Keeps sensitive information in a local `.env` file.
- Uses `.gitignore` to exclude unnecessary files.

## Requirements

- Python 3.10 or later
- pip

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/first-clean-repository.git
cd first-clean-repository
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Configuration

Create your local `.env` file by copying `.env.example`.

**Windows PowerShell:**

```powershell
Copy-Item .env.example .env
```

**macOS/Linux:**

```bash
cp .env.example .env
```

Open `.env` and configure the following variables:

| Variable | Description |
|---|---|
| `APP_NAME` | The name of the application. |
| `API_KEY` | A secret configuration value used to demonstrate environment variable handling. |

Replace the placeholder values with your own local values.

**Important:** Never upload your `.env` file or expose real API keys publicly.

## How to Run

Run the application using:

```bash
python main.py
```

### Expected Output

```text
Application Name: My First Clean Repository
API_KEY loaded: True
```

The program displays whether the API key is available without revealing its actual value.

If a required environment variable is missing, the program displays an error message and exits.

## Project Structure

```text
first-clean-repository/
├── .env.example
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

The `.env` file and `.venv/` directory are excluded from version control.

## License

This project is created for educational purposes.