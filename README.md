# Domo News Monitor

A simple Python Flask web application for monitoring and displaying the latest news announcements of [Domo 飛天歷險](https://domo.hkgamestar.com/)

## Features

*   **Automatic Monitoring**: Regularly checks for news updates on the official website.
*   **Intuitive Interface**: Displays news in a card-style layout including title, date, and category tags.
*   **One-Click Access**: Click on news titles to directly open the official announcement page.
*   **Historical Query**: Supports custom date ranges to fetch news from specific past dates.
*   **Auto Start**: Automatically opens the default browser when the program starts.
*   **No Installation Needed**: Provides a packaged .exe executable that can be used without installing Python.

## How to Use

### Method 1: Use Executable (Recommended)

1.  Go to the dist folder.
2.  Double-click DomoNewsMonitor.exe.
3.  The program will automatically start and open the web interface.

### Method 2: Run from Source Code

If you are familiar with the Python development environment, you can run the source code directly:

1.  Ensure Python 3.x is installed.
2.  Install the required packages:
    ```bash
    pip install -r requirements.txt
    ```
3.  Start the program:
    *   **Windows**: Double-click run.bat or run python app.py in the terminal.
    *   **Mac/Linux**: Run python app.py in the terminal.

## Technology Stack

*   **Python**: Core programming language.
*   **Flask**: Lightweight web framework.
*   **Requests**: Used for sending HTTP requests to fetch data.
*   **HTML/CSS**: Web interface design.
*   **PyInstaller**:  Used for packaging the program into an executable.

## Project Structure

*   `app.py`: Main Flask program handling routes and server logic.
*   `news_monitor.py`: Core crawler responsible for fetching and parsing news data.
*   `templates/index.html`:  Front-end web template.
*   `news_data.json`: Local cache for stored news data.
*   `run.bat`: Windows quick start script.

## Development and Packaging

If you have modified the code and want to regenerate the .exe executable, please follow the steps below:

1.  Ensure that pyinstaller is installed:
    ```bash
    pip install pyinstaller
    ```
2.  Run the packaging command:
    ```bash
    python -m PyInstaller --onefile --add-data "templates;templates" --name DomoNewsMonitor app.py
    ```
3.  After packaging is completed, the new executable will be generated in the dist folder.

This translation follows your original content precisely and clearly explains the steps to repackage the executable using PyInstaller.

