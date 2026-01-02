import pytest
from playwright.sync_api import Page, Browser, BrowserContext
import allure
import os
from pathlib import Path
import time


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    """Configure browser launch arguments for Chromium"""
    return {
        **browser_type_launch_args,
        "channel": "chromium",
    }


@pytest.fixture(scope="function")
def page(browser: Browser, request) -> Page:
    """Create a new page for each test with video recording"""
    # Create videos directory if it doesn't exist
    videos_dir = Path("test-results/videos")
    videos_dir.mkdir(parents=True, exist_ok=True)
    
    # Get test name for video file
    test_name = request.node.name
    
    # Create context with video recording enabled
    # Playwright will generate a unique video file name
    context = browser.new_context(
        viewport={"width": 1920, "height": 1080},
        ignore_https_errors=True,
        record_video_dir=str(videos_dir),
        record_video_size={"width": 1920, "height": 1080},
    )
    page = context.new_page()
    
    # Store context and test start time for video retrieval
    request.node._playwright_context = context
    request.node._test_start_time = time.time()
    
    yield page
    
    # Close page and context to finalize video
    page.close()
    context.close()
    
    # Wait a moment for video file to be written
    time.sleep(0.5)
    
    # Attach video to Allure report
    # Playwright saves videos with pattern: {page-id}.webm
    # We'll find the most recently created video file
    try:
        video_files = list(videos_dir.glob("*.webm"))
        if video_files:
            # Get the most recently modified video file
            latest_video = max(video_files, key=os.path.getmtime)
            
            # Check if it was created after test started (with small buffer)
            video_mtime = os.path.getmtime(latest_video)
            if video_mtime >= request.node._test_start_time - 1:
                if latest_video.exists() and latest_video.stat().st_size > 0:
                    with open(latest_video, "rb") as video_file:
                        allure.attach(
                            video_file.read(),
                            name=f"Test Video: {test_name}",
                            attachment_type=allure.attachment_type.WEBM,
                            extension="webm"
                        )
    except Exception as e:
        # If video attachment fails, log but don't fail the test
        print(f"Warning: Could not attach video for {test_name}: {e}")

