
from playwright.sync_api import sync_playwright
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

# Replace with the selector you inspected on Cricbuzz
SCORE_SELECTOR = "YOUR_SELECTOR"


def capture_cricket_score(headless=False):

    with sync_playwright() as p:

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

            score_element = page.locator(SCORE_SELECTOR).first

            score_element.wait_for(
                state="visible",
                timeout=30000
            )

            score = score_element.inner_text()

            print("\nLive Cricket Score:")
            print("-------------------")
            print(score)

            page.screenshot(
                path="score.png",
                full_page=True
            )

            print("\nScreenshot saved as score.png")

        except PlaywrightTimeoutError:
            print("\nNo live score found within 30 seconds.")
            print("Check whether a match is live or the selector is correct.")

            page.screenshot(
                path="score.png",
                full_page=True
            )

        except Exception as e:
            print("An error occurred:", e)

        finally:
            browser.close()


if __name__ == "__main__":

    # Run with visible browser
    capture_cricket_score(headless=False)

    # For headless testing, use this instead:
    # capture_cricket_score(headless=True)
