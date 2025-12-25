import json
import os
from playwright.sync_api import sync_playwright

TARGET_URL = "https://api.freshservice.com/#ticket_attributes"
OUTPUT_FILE = "output/ticket_attributes_text.json"


def scrape_ticket_attributes_text():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        page.goto(TARGET_URL, timeout=60000)

        # ✅ HARD WAIT for the actual section header
        page.wait_for_selector("#ticket_attributes", timeout=60000)

        content = page.evaluate("""
        () => {
            const header = document.querySelector('#ticket_attributes');
            if (!header) return null;

            let text = header.innerText + "\\n";
            let el = header.nextElementSibling;

            while (el && !el.matches('h1, h2')) {
                text += el.innerText + "\\n";
                el = el.nextElementSibling;
            }

            return text.trim();
        }
        """)

        browser.close()
        return content


def run():
    print("🔍 Scraping Freshservice documentation...")

    text = scrape_ticket_attributes_text()

    if not text or len(text) < 200:
        raise RuntimeError("Scraped text is empty or too short")

    os.makedirs("output", exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(
            {
                "source": TARGET_URL,
                "content": text
            },
            f,
            indent=2
        )

    print("✅ Scraping successful")
    print(f"💾 Saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    run()
