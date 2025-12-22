import schedule
import time
import random
import logging
import json
from datetime import datetime, timedelta
from utils.source2 import ExportVariables
from outlook.email_sender import send_email
from google.google_email_sender import send_google_email
from outlook.email_reply import reply_to_email
from google.google_email_reply import google_reply_to_email
from utils.heplers import clean_text
from outlook.mail_login import login_outlook_via_ads
import requests



class Main:
    def __init__(self,start_time,end_time,esp, log_file,gap, campaign_id, org_id, no_of_scheduled=5, no_of_followups=1, mails_per_round=4 ):
        self.start_time = start_time
        self.end_time = end_time
        self.esp = esp
        self.campaign_id = campaign_id
        self.org_id = org_id
        self.source = ExportVariables()
        self.mail_boxes = self.get_mailboxes()
        self.gap = gap
        self.no_of_scheduled = no_of_scheduled
        self.no_of_followups = no_of_followups
        self.mails_per_round= mails_per_round
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s', filename=log_file)
        

    def fetch_leads(self):
        """
        Fetch a specified number of leads from the API.
        
        Args:
            no_of_mails (int): The number of leads to fetch.

        Returns:
            list: A list of lead dictionaries.
        """
        print("+++++++++++++++++++++++++++++++++++++\n")
        print("trying leads fetch")
        print("+++++++++++++++++++++++++++++++++++++\n")
        
        try:
            # Example API endpoint for fetching leads
            response = requests.get(f"http://localhost:4040/api/lead/filtered/{self.campaign_id}?limit={self.mails_per_round}&status=ACTIVE")
            response.raise_for_status()  # Raise an error for bad responses
            
            leads = response.json()  # Assuming the response contains JSON data
            logging.info(f"Fetched {len(leads)} leads successfully.")
            print("+++++++++++++++++++++++++++++++++++++\n")
            print(leads)
            print("+++++++++++++++++++++++++++++++++++++\n")
            return leads["leads"]
        except requests.exceptions.RequestException as e:
            logging.error(f"Failed to fetch leads: {e}")
            return []  # Return an empty list in case of an error

    def get_mailboxes(self):
        """
        Fetch the list of mailboxes for a given campaign ID from the API.
        
        Args:
            campaign_id (str): The ID of the campaign to fetch mailboxes for.

        Returns:
            list: A list of mailbox identifiers.
        """
        print("+++++++++++++++++++++++++++++++++++++\n")
        print("trying mailbox fetch")
        print("+++++++++++++++++++++++++++++++++++++\n")
        try:
            # Example API endpoint for fetching mailboxes
            response = requests.get(f"http://localhost:4040/api/mailboxes/{self.org_id}")
            response.raise_for_status()  # Raise an error for bad responses
            
            mailboxes = response.json()  # Assuming the response contains JSON data
            print("+++++++++++++++++++++++++++++++++++++\n")
            print(mailboxes)
            print("+++++++++++++++++++++++++++++++++++++\n")
            return mailboxes  # Return the list of mailboxes
        except requests.exceptions.RequestException as e:
            logging.error(f"Failed to fetch mailboxes for org ID {self.org_id}: {e}")
            return []  # Return an empty list in case of an error

    def inititial_mail(self):
        followup_list = {}
        error_list = {}
        print("0000")
        # Calculate the date 2 days from today
        two_days_from_today = datetime.now() + timedelta(days=2)
        formatted_date = two_days_from_today.strftime("%Y-%m-%d")
        today = datetime.now() 
        formatted_date_today = today.strftime("%Y-%m-%d")
        print("aaaa")

        try:
            max_profiles = self.mail_boxes
            print("bbbb")
            for i in range(len(max_profiles)):
            # print(f"{i} / {len(fluxor_sys.profiles_list)}")
                mail_profile = self.mail_boxes[i]["adsPowerId"]
                no_of_mails = self.mails_per_round
                print("--------------------\n")
                print(mail_profile)
                print("---------------------\n")
                print(no_of_mails)
                print("......................\n")
                
                '''
                fetch no_of_mails amount of leads using the api and use it in no_of_mails
                '''
                leads = self.fetch_leads()
                print(leads)
                print("......................\n")
                for j in range(no_of_mails):
                    print({**leads[j], **leads[j]["meta"]})
                    mail = self.source.generate_initial_mail({**leads[j], **leads[j]["meta"]})
                    print(mail)
                    print("777777777777777777\n")
                    query =""
                    if self.esp == "GOOGLE" :
                        try:
                            query = send_google_email(mail["mail_to"], mail["mail_subject"], mail["mail_content"], mail_profile)
                            print("ok")
                        except:
                            print("fuck")
                    else:
                        try:
                            send_email(mail["mail_to"], mail["mail_subject"], mail["mail_content"], mail_profile)
                            print("ok")
                        except:
                            print("fuck")
                    
                    time.sleep(2)

        except Exception as e:
            print(f" error running script initial mail for {formatted_date_today} {e}")
           
        finally:
            print("end")
                


    def schedule_tasks(self):
        # Clear all scheduled jobs
        schedule.clear()
        logging.info("Cleared all previous scheduled jobs")

        # Schedule the tasks 5 times randomly between 9 AM and 6 PM
        start_time = datetime.strptime(self.start_time, "%H:%M:%S")
        end_time = datetime.strptime(self.end_time, "%H:%M:%S")

        times_scheduled = []
        for _ in range(self.no_of_scheduled):
            while True:
                random_time = start_time + timedelta(
                    minutes=random.randint(0, int((end_time - start_time).total_seconds() / 60))
                )
                schedule_time = random_time.strftime("%H:%M:%S")
                buffer_start = random_time - timedelta(minutes=self.gap)
                buffer_end = random_time + timedelta(minutes=self.gap)

                # Ensure the random time is not within ±5 minutes of any already scheduled time
                if not any(buffer_start <= t <= buffer_end for t in times_scheduled):
                    times_scheduled.append(random_time)
                    if _ < (self.no_of_scheduled - (self.no_of_followups)):
                        print(f"initial mail {schedule_time}")
                        schedule.every().day.at(schedule_time).do(self.inititial_mail)
                    else:
                        print(f"follow up mail {schedule_time}")
                        # schedule.every().day.at(schedule_time).do(self.followup_mail())
                    logging.info(f"Scheduled a task at {schedule_time}")
                    break

    def run_scheduler(self):
        self.schedule_tasks()
        print("Scheduler started")
        while True:
            print("Scheduler run testing")
            schedule.run_pending()
            time.sleep(30)  # Check every 30 seconds


