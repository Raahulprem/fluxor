import schedule
import time
import random
import logging
import json
from datetime import datetime, timedelta
from utils.data_converter import csv_to_json
from utils.source import ExportVariables
from outlook.mail_login import login_outlook_via_ads
from outlook.email_sender import send_email
from outlook.email_reply_count import count_reply_to_email
from google.google_email_reply_count import count_google_reply_to_email
source = ExportVariables()


# Load existing follow-ups and final follow-ups from JSON files if they exist
try:
    with open('new_followup_list2.json', 'r') as file:
        existing_followups = json.load(file)
    logging.info(f"Loaded existing follow-ups from 'new_followup_list2.json'.")
except FileNotFoundError:
    existing_followups = {}
    logging.warning("No existing follow-up data found. Starting fresh.")

def get_replies():
    specific_date = datetime(2024, 9, 5)    
    # Calculate the date 2 days from today
    two_days_from_today = specific_date + timedelta(days=2)
    formatted_date = two_days_from_today.strftime("%Y-%m-%d")
    today = datetime.now() 
    count = 0
    formatted_date_today = today.strftime("%Y-%m-%d")

    print(f"\n {formatted_date} \n {existing_followups.keys()} \n {formatted_date in existing_followups}")

    # Process today's follow-ups
    if formatted_date in existing_followups:
        logging.info(f"Processing follow-ups for {formatted_date}: {existing_followups[formatted_date]}")
        for followup in existing_followups[formatted_date]:
            profile_id = followup["profile_id"]
            search_text = followup["search_text"]
            recipient = followup["recipient"]
            mail  = source.generate_followup_mail(recipient)
            logging.info(f"Replying to follow-up email for recipient: {recipient}, mail: {mail}")

            try:
                if followup["esp"] == "google":
                    # Implement the logic for replying to the follow-up email
                    reply_sent = count_google_reply_to_email(mail["mail_to"], mail["mail_content"], profile_id, mail["mail_to"], 1)
                    
                else:
                    # Implement the logic for replying to the follow-up email
                    reply_sent = count_reply_to_email(mail["mail_to"], mail["mail_content"], profile_id, mail["mail_to"], 1)

            except:
                reply_sent = True


            
            if reply_sent == False:
                # Add to final follow-up list for further follow-ups
                count += 1
            logging.info(f"Added to final follow-up list: {recipient}")

    else:
        logging.info(f"No follow-ups found for {formatted_date}. Proceeding with sending initial emails.")
    
    print(f"total replies found = {count}")

get_replies()