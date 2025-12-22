# email_sender.py

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.close_tabs import close_other_tabs
import time
import requests
import sys
import logging

def send_google_email( recipient, subject, body, ads_id):
    
    
    # Configure logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s', filename='scheduler-23082024.log')
    
    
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
    chrome_options.add_argument("--disable-features=TrustedTypes")
    chrome_options.add_argument("--window-size=1920,1080")  
    chrome_options.add_experimental_option("debuggerAddress", resp["data"]["ws"]["selenium"])
    driver = webdriver.Chrome(service=service, options=chrome_options)

    try:
        # Open Outlook login page
        driver.get("https://mail.google.com/mail/u/0/")

        # Wait for the Outlook home page to load
        print("Waiting for the page...")
        WebDriverWait(driver, 15).until(
            # EC.presence_of_element_located((By.XPATH, "//button[@aria-label='New mail']"))
            EC.presence_of_element_located((By.XPATH, "//div[3]/div/div[2]/div/div/div/div"))
        )
        logging.info(f"outlook homepage loaded for mail {recipient}")
        print(f"outlook homepage loaded for mail {recipient}")
        time.sleep(3)
        
        try:
            # Click the "view message" button
            vsm_button = driver.find_element(By.XPATH, "//span[@id='link_enable_notifications_hide']")
            vsm_button.click()
        except:
            print("not available notif")
        
        # Wait until the mail list element is visible
        # mail_list = WebDriverWait(driver, 10).until(
        #     EC.visibility_of_element_located((By.ID, "MailList"))
        # )

        # Locate the specific element by its id and role attribute
        # This XPath targets the element with specific attributes without relying on random class names
        # element_to_click = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, "//div[@role='option' and contains(@aria-label, 'Collapsed')]")))
        # print("mail is being clicked")
        # element_to_click.click()
        
        time.sleep(5)
        # Click on the "New mail" button
        new_message_button = driver.find_element(By.XPATH, "//div[3]/div/div[2]/div/div/div/div")
        new_message_button.click()
        time.sleep(3)

        # Wait for the new message pane to appear and enter recipient
        to_input = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.XPATH, "//input[@aria-label='To recipients']"))
        )
        to_input.send_keys(recipient)
        
        # time.sleep(2)

        # Enter subject
        subject_input = driver.find_element(By.XPATH, "//input[@aria-label='Subject']")
        subject_input.send_keys(subject)
        
        logging.info(f"mail subject entering")
        time.sleep(2)
        # Enter email body
        body_input = driver.find_element(By.XPATH, "//div[@aria-label='Message Body']")
        body_input.send_keys(body)

        
        # JavaScript to manipulate DOM safely
        script = """
            var bodyElement = arguments[0];

            // Create paragraph 1 with bold and italic text
            var p1 = document.createElement('p');
            var boldText = document.createElement('b');
            boldText.textContent = 'bold';
            var italicText = document.createElement('i');
            italicText.textContent = 'italic';

            p1.appendChild(document.createTextNode('This is a '));
            p1.appendChild(boldText);
            p1.appendChild(document.createTextNode(' text and '));
            p1.appendChild(italicText);
            p1.appendChild(document.createTextNode(' text.'));

            // Create paragraph 2 with a link
            var p2 = document.createElement('p');
            var link = document.createElement('a');
            link.href = 'https://example.com';
            link.textContent = 'Example Link';
            p2.appendChild(document.createTextNode('Visit '));
            p2.appendChild(link);

            // Create an image
            var img = document.createElement('img');
            img.src = 'https://via.placeholder.com/150';
            img.alt = 'Sample Image';

            // Append everything to the body
            bodyElement.appendChild(p1);
            bodyElement.appendChild(p2);
            bodyElement.appendChild(img);
        """
        
     

        # Execute the JavaScript to safely manipulate the DOM
        # driver.execute_script(body, body_input)



        # Use JavaScript to set the innerHTML of the body input to rich HTML content
        # Now try setting innerHTML or running your Selenium script
        # driver.execute_script("document.getElementById('yourElement').innerHTML = '<div>Hello World</div>';")
        # driver.execute_script("arguments[0].innerHTML = arguments[1];", body_input, body_html)

        logging.info(f"mail body entering")
        time.sleep(2)
        # Click the "Send" button
        send_button = driver.find_element(By.XPATH, "//div[@aria-label='Send ‪(⌘Enter)‬']")
        send_button.click()
        
        # Wait for a few seconds to ensure the email is sent
        time.sleep(5)
        
        # Click the "view message" button
        vsm_button = driver.find_element(By.XPATH, "//span[@id='link_vsm']")
        vsm_button.click()
        
        end_url = ""
        end_url = driver.current_url
        
        print(end_url.split("/")[-1])
        

        # Print confirmation message
        print("Email sent successfully!")
        logging.info(f"Email sent successfully! mail body {body} and subject: {subject}")
    
    except Exception as e:
        print(e)

    finally:
        close_other_tabs(driver)
        # Close the browser
        driver.quit()
        requests.get(close_url)
        
        return end_url.split("/")[-1]



