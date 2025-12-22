import requests
import time
import logging
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import sys

def login_outlook_via_ads(ads_id, email, password):
    
    # Configure logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s', filename='scheduler-23082024.log')

    # Construct the URLs for opening and closing the browser session
    open_url = f"http://local.adspower.net:50325/api/v1/browser/start?user_id={ads_id}"
    close_url = f"http://local.adspower.net:50325/api/v1/browser/stop?user_id={ads_id}"

    # Start the AdsPower browser session
    resp = requests.get(open_url).json()
    print(open_url)
    print(resp)
    if resp["code"] != 0:
        print(resp["msg"])
        print("Please check ads_id")
        sys.exit()

    # Setup Chrome WebDriver with the session from AdsPower
    chrome_driver = resp["data"]["webdriver"]
    service = Service(executable_path=chrome_driver)
    chrome_options = Options()
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_experimental_option("debuggerAddress", resp["data"]["ws"]["selenium"])
    driver = webdriver.Chrome(service=service, options=chrome_options)

    try:
        # Open Outlook login page
        driver.get("https://outlook.office365.com/mail/")
        logging.info("opened the browser")

        # Wait for the email input to load and enter email
        time.sleep(30)
        email_input = driver.find_element(By.NAME, "loginfmt")
        email_input.send_keys(email)
        email_input.send_keys(Keys.RETURN)
        logging.info(f"logging in {email}")

        # Wait for the password input to load and enter password
        time.sleep(15)
        password_input = driver.find_element(By.NAME, "passwd")
        password_input.send_keys(password)
        password_input.send_keys(Keys.RETURN)
        logging.info(f"entered password")

        # Wait for the stay signed in prompt and click 'No'
        time.sleep(15)
        try:
            no_button = driver.find_element(By.ID, "idSIButton9")
            no_button.click()
            logging.info("Clicked the 'No' button on the 'Stay signed in?' prompt.")
        except:
            logging.info("The 'No' button on the 'Stay signed in?' prompt was not found. Continuing with the script.")


        # Wait for a few seconds to ensure login is complete
        time.sleep(20)

        # Return the title of the page to verify login
        return driver.title

    finally:
        # Close the browser and end the AdsPower session
        logging.info(f"closing browser {ads_id}")
        driver.quit()
        requests.get(close_url)

# Example usage:
# ads_id = "kkichn2"
# email = "sumit.babar@thedatamotive.co.in"
# password = "1#Datamotive"
# title = login_outlook_via_ads(ads_id, email, password)
# print("Page Title:", title)
