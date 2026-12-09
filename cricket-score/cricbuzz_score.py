
from playwright.sync_api import sync_playwright
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
import re

LIVE_URL = "https://www.cricbuzz.com/cricket-match/live-scores"

RECENT_URL = "https://www.cricbuzz.com/cricket-match/live-scores/recent-matches"

# Match status indicators
LIVE_PATTERN = re.compile(
    r"\b(live|need \d+ runs?|need \d+ more|"
    r"day [1-5].*session|innings break|stumps)\b",
    re.IGNORECASE
)

COMPLETED_PATTERN = re.compile(
    r"\b(won by|match drawn|no result|abandoned|"
    r"tied match)\b",
    re.IGNORECASE
)


def get_format(text):

    text = text.lower()

    if re.search(r"\b(test|tests|first class)\b", text):
        return "TEST"

    elif re.search(r"\b(odi|one day international)\b", text):
        return "ODI"

    elif re.search(r"\b(t20i|t20|twenty20)\b", text):
        return "T20"

    return "Format not identified"


def get_match_cards(page):

    # Each scorecard link represents a match.
    links = page.locator(
        "a[href*='/live-cricket-scorecard/']"
    )

    matches = []
    seen = set()

    for i in range(links.count()):

        link = links.nth(i)

        try:
            # Use the nearest card-like container.
            card = link.locator("xpath=../..")

            text = card.inner_text().strip()

            if not text or text in seen:
                continue

            seen.add(text)

            matches.append(text)

        except Exception:
            continue

    return matches


def check_live_matches(page):

    print("\nChecking current live matches...")

    page.goto(
        LIVE_URL,
        wait_until="domcontentloaded",
        timeout=60000
    )

    cards = get_match_cards(page)

    live_matches = []

    for text in cards:

        # Only include cards with an explicit live indicator.
        if LIVE_PATTERN.search(text):

            if not COMPLETED_PATTERN.search(text):
                live_matches.append(text)

    return live_matches


def get_recent_matches(page):

    print("\nFetching the latest completed matches...")

    page.goto(
        RECENT_URL,
        wait_until="domcontentloaded",
        timeout=60000
    )

    cards = get_match_cards(page)

    completed = []
    seen = set()

    for text in cards:

        if text in seen:
            continue

        seen.add(text)

        if COMPLETED_PATTERN.search(text):

            completed.append({
                "format": get_format(text),
                "details": text
            })

        # Stop after exactly 3 completed matches.
        if len(completed) == 3:
            break

    return completed


def capture_cricket_score(headless=False):

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=headless)

        page = browser.new_page(
            viewport={"width": 1440, "height": 1000}
        )

        try:

            # STEP 1: Check live matches
            live_matches = check_live_matches(page)

            if live_matches:

                print("\nLIVE MATCHES CURRENTLY")
                print("======================")

                for match in live_matches:
                    print("\n" + match)

            else:

                print("\nThere are no live matches currently.")

                # STEP 2: Show only the latest 3 completed matches
                recent_matches = get_recent_matches(page)

                print("\nLATEST 3 COMPLETED MATCHES")
                print("==========================")

                if recent_matches:

                    for number, match in enumerate(
                        recent_matches, start=1
                    ):

                        print(f"\nMatch {number}")
                        print("Format:", match["format"])
                        print("Details:", match["details"])

                else:

                    print("No completed matches found.")

            # Save screenshot
            page.screenshot(
                path="score.png",
                full_page=True
            )

            print("\nScreenshot saved as score.png")

        except PlaywrightTimeoutError:

            print("\nCricbuzz took too long to load.")

        except Exception as error:

            print("\nError:", error)

        finally:

            browser.close()


if __name__ == "__main__":

    # Headed mode
    capture_cricket_score(headless=False)

    # For headless mode, comment the above line
    # and uncomment this:
    # capture_cricket_score(headless=True)