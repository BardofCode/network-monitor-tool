@echo off
REM ==================================================
REM Run Streamlit UI for Network Monitor Tool (Windows)
REM ==================================================

REM Save project root directory (handles spaces)
set "ROOT_DIR=%~dp0"

REM Set PYTHONPATH to src folder so netmon package can be found
set "PYTHONPATH=%ROOT_DIR%src"

REM Use Python from virtual environment directly
"%ROOT_DIR%env\Scripts\python.exe" -m streamlit run "%ROOT_DIR%src\netmon\ui_streamlit.py"

pause
