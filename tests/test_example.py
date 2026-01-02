import pytest
from playwright.sync_api import Page, expect
import allure


@allure.feature("Frontend Tests")
@allure.story("Page Navigation")
class TestPageNavigation:
    """Test suite for page navigation and basic elements"""
    
    @allure.title("Verify page loads successfully")
    @allure.description("Test that the HTML page loads and displays the main heading")
    def test_page_loads(self, page: Page):
        page.goto("http://localhost:8000")
        
        with allure.step("Check page title"):
            expect(page).to_have_title("QA Test Page")
        
        with allure.step("Verify main heading is visible"):
            heading = page.locator("h1")
            expect(heading).to_be_visible()
            expect(heading).to_have_text("QA Test Application")
    
    @allure.title("Verify page subtitle")
    @allure.description("Test that the subtitle is displayed correctly")
    def test_subtitle_display(self, page: Page):
        page.goto("http://localhost:8000")
        
        with allure.step("Check subtitle text"):
            subtitle = page.locator(".subtitle")
            expect(subtitle).to_be_visible()
            expect(subtitle).to_contain_text("Playwright Test Page")


@allure.feature("Frontend Tests")
@allure.story("Form Interactions")
class TestFormInteractions:
    """Test suite for form elements and interactions"""
    
    @allure.title("Test input field interaction")
    @allure.description("Test that input field accepts text and displays it")
    def test_input_field(self, page: Page):
        page.goto("http://localhost:8000")
        
        with allure.step("Locate input field"):
            input_field = page.locator("#test-input")
            expect(input_field).to_be_visible()
        
        with allure.step("Enter text in input field"):
            test_text = "Playwright Test Input"
            input_field.fill(test_text)
        
        with allure.step("Verify text was entered"):
            expect(input_field).to_have_value(test_text)
    
    @allure.title("Test submit button functionality")
    @allure.description("Test that submit button triggers alert with input value")
    def test_submit_button(self, page: Page):
        page.goto("http://localhost:8000")
        
        with allure.step("Fill input field"):
            input_field = page.locator("#test-input")
            input_field.fill("Test Submission")
        
        with allure.step("Click submit button and handle alert"):
            page.on("dialog", lambda dialog: dialog.accept())
            page.locator("#submit-btn").click()
            
            # Wait a bit for the alert to be handled
            page.wait_for_timeout(500)


@allure.feature("Frontend Tests")
@allure.story("Button Interactions")
class TestButtonInteractions:
    """Test suite for button click interactions"""
    
    @allure.title("Test click button changes text")
    @allure.description("Test that click button changes its text when clicked")
    def test_click_button(self, page: Page):
        page.goto("http://localhost:8000")
        
        with allure.step("Locate click button"):
            click_btn = page.locator("#click-btn")
            expect(click_btn).to_be_visible()
            expect(click_btn).to_have_text("Click Me")
        
        with allure.step("Click the button"):
            click_btn.click()
        
        with allure.step("Verify button text changed"):
            expect(click_btn).to_have_text("Clicked!")
        
        with allure.step("Wait for text to revert"):
            page.wait_for_timeout(1100)
            expect(click_btn).to_have_text("Click Me")
    
    @allure.title("Test toggle button functionality")
    @allure.description("Test that toggle button shows/hides message")
    def test_toggle_button(self, page: Page):
        page.goto("http://localhost:8000")
        
        with allure.step("Locate message element"):
            message = page.locator("#message")
            expect(message).to_be_visible()
        
        with allure.step("Click toggle button to hide message"):
            page.locator("#toggle-btn").click()
            expect(message).not_to_be_visible()
        
        with allure.step("Click toggle button again to show message"):
            page.locator("#toggle-btn").click()
            expect(message).to_be_visible()


@allure.feature("Frontend Tests")
@allure.story("UI Elements")
class TestUIElements:
    """Test suite for UI element visibility and styling"""
    
    @allure.title("Verify all buttons are visible")
    @allure.description("Test that all interactive buttons are present and visible")
    def test_all_buttons_visible(self, page: Page):
        page.goto("http://localhost:8000")
        
        with allure.step("Check submit button"):
            expect(page.locator("#submit-btn")).to_be_visible()
        
        with allure.step("Check click button"):
            expect(page.locator("#click-btn")).to_be_visible()
        
        with allure.step("Check toggle button"):
            expect(page.locator("#toggle-btn")).to_be_visible()
    
    @allure.title("Verify info box content")
    @allure.description("Test that info box displays correct content")
    def test_info_box(self, page: Page):
        page.goto("http://localhost:8000")
        
        with allure.step("Check info box is visible"):
            info_box = page.locator(".info-box")
            expect(info_box).to_be_visible()
        
        with allure.step("Verify info box heading"):
            expect(info_box.locator("h2")).to_have_text("Test Elements")
        
        with allure.step("Check list items"):
            list_items = info_box.locator("li")
            expect(list_items).to_have_count(4)

