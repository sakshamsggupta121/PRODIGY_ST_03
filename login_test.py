from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# Launch Chrome Browser
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Maximize window
driver.maximize_window()

# Open demo login page
driver.get("https://the-internet.herokuapp.com/login")

time.sleep(2)

# Enter Username
driver.find_element(By.ID, "username").send_keys("tomsmith")

# Enter Password
driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")

# Click Login Button
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

time.sleep(3)

# Verify Login
message = driver.find_element(By.ID, "flash").text

if "You logged into a secure area!" in message:
    print("✅ Login Successful")
else:
    print("❌ Login Failed")

time.sleep(3)

driver.quit()