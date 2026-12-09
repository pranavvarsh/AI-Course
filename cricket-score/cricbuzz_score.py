
from playwright.sync_api import sync_playwright, TimeoutError

# Change this selector after inspecting Cricbuzz
SCORE_SELECTOR = "YOUR_SELECTOR"

def capture_cricket_score(headless=False):

    with sync_playwright() as p:

        # Launch Chromium browser
        browser = p.chromium.launch(headless=headless)

        page = browser.new_page(
            viewport={"width": 1440, "height": 1000}
        )

        try:
            print("Opening Cricbuzz...")

            page.goto(
                "https://www.cricbuzz.com/",
                wait_until="domcontentloaded",
                timeout=60000
            )

            print("Waiting for live score...")

            # Locate the score element
            score_element = page.locator(SCORE_SELECTOR).first

            # Wait for the score to become visible
            score_element.wait_for(
                state="visible",
                timeout=30000
            )

            # Extract score text
            score = score_element.inner_text()

            print("\nLive Cricket Score:")
            print("-------------------")
            print(score)

            # Save screenshot
            page.screenshot(
                path="score.png",
                full_page=True
            )

            print("\nScreenshot saved as score.png")

        except TimeoutError:
            print("\nNo live score found within 30 seconds.")
            print("There may be no live match or the selector may be incorrect.")

            # Save screenshot for troubleshooting
            page.screenshot(
                path="score.png",
                full_page=True
            )

            print("Diagnostic screenshot saved as score.png")

        except Exception as e:
            print("An error occurred:", e)

        finally:
            browser.close()


if __name__ == "__main__":

    # First run: visible browser
    capture_cricket_score(headless=False)

    # For the second run, change to:
    # capture_cricket_score(headless=True)
