import schedule
import time
import random
import logging
import json
import requests
import sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.close_tabs import close_other_tabs
from datetime import datetime, timedelta
from utils.data_converter import csv_to_json
from utils.source import ExportVariables
from outlook.mail_login import login_outlook_via_ads
from outlook.email_sender import send_email
from outlook.email_reply_count import count_reply_to_email
source = ExportVariables()


def clean_mails():
    max_profiles = min(len(source.profiles_list), len(source.user_password))
     
    # Configure logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s', filename='scheduler-23082024.log')
    
    
    

    try:
        # Open Outlook login page
        driver.get("https://mail.google.com/mail/u/0/")
        for i in range(max_profiles):
            ads_id = source.profiles_list[i]
            print(ads_id)
            # URLs for the Ads Power API
            open_url = f"http://local.adspower.net:50325/api/v1/browser/start?user_id={ads_id}"
            close_url = f"http://local.adspower.net:50325/api/v1/browser/stop?user_id={ads_id}"

            # Start the browser session
            resp = requests.get(open_url).json()
            if resp["code"] != 0:
                print("Please check ads_id")
                sys.exit()
            
            logging.debug(f"opening the browser for passing mail {ads_id}")

            chrome_driver = resp["data"]["webdriver"]
            service = Service(executable_path=chrome_driver)
            
            chrome_options = Options()
            chrome_options.add_argument("--headless")  # Runs Chrome in headless mode
            chrome_options.add_argument("--disable-gpu")  # Disables GPU acceleration (sometimes needed for headless mode)
            chrome_options.add_argument("--no-sandbox")  # Bypass OS security model (useful for Docker)
            chrome_options.add_argument("--disable-dev-shm-usage")  # Overcome limited resource problems
            chrome_options.add_argument("--window-size=1920,1080")  
            chrome_options.add_experimental_option("debuggerAddress", resp["data"]["ws"]["selenium"])
            driver = webdriver.Chrome(service=service, options=chrome_options)
            try:
                close_other_tabs(driver=driver)
            except:
                print(f"error logging in for {ads_id}")
            finally:
                # Close the browser
                driver.quit()
                requests.get(close_url)
    except Exception as e:
        print(f"error cleaning tabs {e}")



# To clean tabs into mail boxes
clean_mails()