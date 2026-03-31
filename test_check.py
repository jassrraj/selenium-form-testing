import os
from pathlib import Path
import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# Chrome options
options = Options()
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"

if HEADLESS:
    options.add_argument("--headless=new")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920,1080")

page_url = Path(__file__).with_name("index.html").resolve().as_uri()

# Open browser
driver = webdriver.Chrome(options=options)

# Open your form page
driver.get(page_url)

print("Basic Test: Page opened successfully ✅")

# Wait to see browser (only for local testing)
if not HEADLESS:
    time.sleep(10)

# Close browser
driver.quit()

print("Test completed successfully 🎉")
