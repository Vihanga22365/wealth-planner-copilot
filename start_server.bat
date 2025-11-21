@echo off

REM Activate virtual environment first
call .\application\.venv\Scripts\activate

REM Change to application directory
cd application

REM Start the Python server in a new background process
start /B python -m server

REM Go back to the root directory
cd ..

REM Start Python HTTP server in background
start /B python -m http.server 8090

REM Start ADK web server in background
start /B adk web --no-reload --host 0.0.0.0

REM Wait for 5 seconds
timeout /t 5 /nobreak

REM Open the browser
start http://127.0.0.1:8000/dev-ui?app=application

REM Keep the window open and wait for user to close
echo All servers are running in the background...
echo Press Ctrl+C to stop all servers and exit.
pause 