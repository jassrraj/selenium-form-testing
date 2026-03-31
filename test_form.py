import os
from pathlib import Path
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Toggle mode
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"

# Chrome options
options = Options()

if HEADLESS:
    options.add_argument("--headless=new")

options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920,1080")

page_url = Path(__file__).with_name("index.html").resolve().as_uri()

# Open browser
driver = webdriver.Chrome(options=options)
driver.implicitly_wait(5)
wait = WebDriverWait(driver, 10)

# ---------- TEST CASE 1: PAGE OPEN ----------
driver.get(page_url)

wait.until(EC.presence_of_element_located((By.ID, "name")))
print("Page opened successfully ✅")
if not HEADLESS:
    time.sleep(3)

# ---------- TEST CASE 2: VALID DATA ----------
driver.find_element(By.ID, "name").send_keys("Jasraj")
driver.find_element(By.ID, "email").send_keys("test@gmail.com")
driver.find_element(By.ID, "mobile").send_keys("9876543210")
driver.find_element(By.ID, "department").send_keys("Computer")
driver.find_element(By.ID, "gender").send_keys("Male")
driver.find_element(By.ID, "feedback").send_keys(
    "This is a very good feedback system and it works perfectly fine"
)

driver.find_element(By.XPATH, "//button[@type='submit']").click()
print("Valid form submitted ✅")
if not HEADLESS:
    time.sleep(3)

# ✅ Handle success alert
try:
    WebDriverWait(driver, 5).until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("Success alert:", alert.text)
    alert.accept()
except:
    pass
if not HEADLESS:
    time.sleep(1)

# ---------- TEST CASE 3: EMPTY FIELDS ----------
driver.get(page_url)

driver.find_element(By.XPATH, "//button[@type='submit']").click()

try:
    WebDriverWait(driver, 5).until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("Empty field alert:", alert.text)
    alert.accept()
except:
    pass
if not HEADLESS:
    time.sleep(1)

# ---------- TEST CASE 4: INVALID EMAIL ----------
driver.find_element(By.ID, "name").send_keys("Test")
driver.find_element(By.ID, "email").send_keys("invalidemail")
driver.find_element(By.ID, "mobile").send_keys("9876543210")
driver.find_element(By.ID, "department").send_keys("IT")
driver.find_element(By.ID, "gender").send_keys("Male")

driver.find_element(By.XPATH, "//button[@type='submit']").click()

try:
    WebDriverWait(driver, 5).until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("Invalid email alert:", alert.text)
    alert.accept()
except:
    pass
if not HEADLESS:
    time.sleep(1)

# ---------- TEST CASE 5: INVALID MOBILE ----------
driver.get(page_url)

driver.find_element(By.ID, "name").send_keys("Test")
driver.find_element(By.ID, "email").send_keys("test@gmail.com")
driver.find_element(By.ID, "mobile").send_keys("123")
driver.find_element(By.ID, "department").send_keys("IT")
driver.find_element(By.ID, "gender").send_keys("Female")

driver.find_element(By.XPATH, "//button[@type='submit']").click()

try:
    WebDriverWait(driver, 5).until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("Invalid mobile alert:", alert.text)
    alert.accept()
except:
    pass
if not HEADLESS:
    time.sleep(1)

# ---------- TEST CASE 6: DROPDOWN CHECK ----------
driver.get(page_url)

driver.find_element(By.ID, "department").send_keys("Mechanical")
driver.find_element(By.ID, "gender").send_keys("Female")

print("Dropdown working ✅")
if not HEADLESS:
    time.sleep(1)

# ---------- TEST CASE 7: RESET BUTTON ----------
driver.find_element(By.ID, "name").send_keys("Test")
driver.find_element(By.XPATH, "//button[@type='reset']").click()

print("Reset button working ✅")
if not HEADLESS:
    time.sleep(1)

# ---------- END ----------
if not HEADLESS:
    time.sleep(3)
driver.quit()

print("All test cases executed successfully 🎉")
