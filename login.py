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
source = ExportVariables()


def login_mails():
    max_profiles = min(len(source.profiles_list), len(source.user_password))
    for l in range(max_profiles):
        ads_id = source.profiles_list[l]
        email = source.user_password[l]['user_name']
        password = source.user_password[l]['password']
        print(ads_id)
        print(email)
        print(password)
        try:
            # logging.info(f"logging in account {email} with pass {password} in ads {ads_id}")
            if source.user_password[l]['logged_in_status'] == False:
                title = login_outlook_via_ads(ads_id, email, password)
                logging.info(f"success logging in")
            else: 
                logging.info(f"already logged in")
        except:
            print(f"error logging in for {ads_id}")



# To login into mail boxes
login_mails()