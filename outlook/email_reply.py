from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import requests
import sys
import logging

def reply_to_email(recipient, body, ads_id, search_query, followup_stage):
    # URLs for the Ads Power API
    
    # Configure logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s', filename='scheduler-23082024.log')
    open_url = f"http://local.adspower.net:50325/api/v1/browser/start?user_id={ads_id}"
    close_url = f"http://local.adspower.net:50325/api/v1/browser/stop?user_id={ads_id}"
    print(ads_id)
    
    # Start the browser session
    resp = requests.get(open_url).json()
    if resp["code"] != 0:
        print(resp["msg"])
        print("Please check ads_id")
        sys.exit()

    chrome_driver = resp["data"]["webdriver"]
    service = Service(executable_path=chrome_driver)
    logging.debug(f"Opening the browser for passing mail {ads_id}")
    
    chrome_options = Options()
    chrome_options.add_experimental_option("debuggerAddress", resp["data"]["ws"]["selenium"])
    
    driver = webdriver.Chrome(service=service, options=chrome_options)
    wait = WebDriverWait(driver, 20)  # Increase the timeout if necessary

    try:
        # Open Outlook login page
        driver.get("https://outlook.office.com/mail/")
        
        # Wait for the Outlook homepage to load by checking the presence of the search box
        wait.until(EC.presence_of_element_located((By.XPATH, "//input[@aria-label='Search for email, meetings, files and more.']")))
        logging.info(f"Outlook homepage loaded for mail {recipient}")
        
        time.sleep(5)
        # Search for the email
        search_box = driver.find_element(By.XPATH, "//input[@aria-label='Search for email, meetings, files and more.']")
        search_box.send_keys(search_query)
        search_box.send_keys(Keys.RETURN)
        
        time.sleep(5)

        # Wait for search results to load
        wait.until(EC.presence_of_element_located((By.XPATH, "(//div[@role='option'])[1]")))

        # Click on the first email in the search results
        first_email = driver.find_element(By.XPATH, "(//div[@role='option'])[1]")
        first_email.click()


        time.sleep(5)
        # Wait for the email to open by checking the presence of the conversation container
        wait.until(EC.presence_of_element_located((By.ID, "ConversationReadingPaneContainer")))

        # Locate the conversation container and count the number of replies
        elements = driver.find_elements(By.XPATH, "//div[@id='ConversationReadingPaneContainer']/div[2]/div/div/div")
        reply_count = len(elements)
        print(f"Number of elements found: {reply_count}")
        logging.info(f"Number of elements found: {reply_count}")
        
        
        time.sleep(5)

        if reply_count > followup_stage +1:
            print("Replies exist in the thread. Skipping sending a new reply.")
            logging.info(f"Replies found ({reply_count}) in the thread for {recipient}. Skipping reply.")
            return False
        else:
            print("No replies found. Proceeding with reply.")

            # Click the reply button
            wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@aria-label, 'Reply') and text()='Reply']"))).click()

            time.sleep(5)
            # Wait for the reply window to open
            wait.until(EC.presence_of_element_located((By.XPATH, "//div[@aria-label='Message body, press Alt+F10 to exit']")))

            time.sleep(5)
            # Enter the reply message
            reply_input = driver.find_element(By.XPATH, "//div[@aria-label='Message body, press Alt+F10 to exit']")
            reply_input.send_keys(body)

            time.sleep(5)
            # Send the reply
            wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@aria-label='Send']"))).click()

            time.sleep(5)
            print("Reply sent successfully.")
            logging.info(f"Reply sent successfully! Mail body: {body}")
            return True
    finally:
        # Close the browser
        time.sleep(5)
        driver.quit()
        requests.get(close_url)
