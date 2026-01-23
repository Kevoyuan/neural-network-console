# Neural Network Console Web

This is a web application version of Neural Network Console.

## Prerequisites

- Python 3.6+
- Flask
- `sdeep_console_cli_util` (built from source)
- `settings/` directory from the repository root

## How to Run

1. Navigate to `src/webapp`:
   ```bash
   cd src/webapp
   ```

2. Run the application:
   ```bash
   python3 app.py
   ```

3. Open your browser at `http://localhost:5000`.

## Features

- **Upload**: Upload `.sdcproj` files.
- **Convert**: Convert the project to Python code using `sdeep_console_cli_util`.
- **Train**: Generate a training script template.
