# Playwright Test Project with Allure Reporting

This project sets up a simple HTML frontend page with Playwright tests and Allure reporting using Chromium browser, all running in Docker.

## Project Structure

```
.
├── Dockerfile              # Docker image with Python, Playwright, Chromium, and Allure
├── docker-compose.yml      # Docker Compose configuration
├── requirements.txt        # Python dependencies
├── index.html             # Simple HTML frontend page
├── server.py              # Simple HTTP server to serve the HTML page
├── pytest.ini             # Pytest configuration with Allure
├── run_tests.sh           # Script to run tests and generate Allure report
└── tests/
    ├── conftest.py        # Pytest fixtures for Playwright
    └── test_example.py    # Playwright test cases
```

## Setup

1. **Build and start the Docker container:**
   ```bash
   docker-compose up -d --build
   ```

2. **Enter the container:**
   ```bash
   docker-compose exec app bash
   ```

## Running Tests

### Option 1: Using the test runner script (Recommended)

Inside the container:
```bash
./run_tests.sh
```

This script will:
- Start the web server on port 8000
- Run all Playwright tests
- Generate Allure report
- Stop the web server

### Option 2: Manual steps

1. **Start the web server** (in one terminal):
   ```bash
   python3 server.py
   ```

2. **Run tests** (in another terminal):
   ```bash
   pytest tests/ -v
   ```

3. **Generate Allure report:**
   ```bash
   allure generate allure-results --clean -o allure-report
   ```

4. **View the report:**
   ```bash
   allure serve allure-results
   ```

## Test Structure

The tests are organized into several test classes:
- `TestPageNavigation`: Tests for page loading and basic elements
- `TestFormInteractions`: Tests for input fields and form submissions
- `TestButtonInteractions`: Tests for button click interactions
- `TestUIElements`: Tests for UI element visibility

All tests use Allure annotations for better reporting and are configured to use Chromium browser.

## Allure Reports

Allure reports are generated in the `allure-report/` directory. Test results are stored in `allure-results/`.

To view the report:
```bash
allure serve allure-results
```

This will open the Allure report in your default browser.

### Video Recording

**Videos are automatically recorded for all tests!** 

- Videos are saved in the `test-results/videos/` directory
- Each test execution creates a video file (`.webm` format)
- Videos are automatically attached to Allure reports

**How to view videos:**

1. **In Allure Report (Recommended):**
   - Run `allure serve allure-results`
   - Open any test case in the report
   - Scroll down to the "Attachments" section
   - Click on the video attachment (named "Test Video: [test_name]")
   - The video will play in your browser

2. **Directly from file system:**
   - Videos are saved in `test-results/videos/` directory
   - Each video is a `.webm` file that can be played in any modern browser or video player
   - You can access them directly: `test-results/videos/*.webm`

**Video Configuration:**
- Videos are recorded at 1920x1080 resolution
- All tests record videos by default
- Videos are automatically attached to Allure reports for easy review

## Accessing the HTML Page

The HTML page is served at `http://localhost:8000` when the server is running.

## Notes

- All dependencies (Python, Playwright, Chromium, Allure) are installed in the Docker container
- The project uses Chromium browser for all tests
- Test results are automatically saved with Allure annotations
- **Video recording is enabled by default** - all test executions are recorded and attached to Allure reports

