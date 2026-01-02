#!/bin/bash

# Start the web server in the background
echo "Starting web server..."
python3 server.py &
SERVER_PID=$!

# Wait for server to start
sleep 2

# Run Playwright tests with Allure
echo "Running Playwright tests..."
pytest tests/ -v

# Generate Allure report
echo "Generating Allure report..."
allure generate allure-results --clean -o allure-report

# Stop the web server
echo "Stopping web server..."
kill $SERVER_PID

echo "Tests completed! Allure report generated in allure-report/ directory"
echo "To view the report, run: allure serve allure-results"

