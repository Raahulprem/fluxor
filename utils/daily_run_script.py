import schedule
import time
import random
import logging
import json
from datetime import datetime, timedelta
from mail_login import login_outlook_via_ads
from utils.source import ExportVariables
from email_sender import send_email
from email_reply import reply_to_email
from utils.heplers import clean_text



# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s', filename='scheduler-23082024.log')

# Define your scripts as functions
def script1():
    logging.info("Running script 1")
    print("Running script 1")

def script2():
    logging.info("Running script 2")
    print("Running script 2")

def script3():
    logging.info("Running script 3")
    print("Running script 3")

# List of scripts to run
scripts = [script1, script2, script3]

current_initial_mail_count = 150
current_followup_mail_count = 0
current_final_followup_mail_count = 0


fluxor_sys = ExportVariables()

def login_mails():
    max_profiles = min(len(fluxor_sys.profiles_list), len(fluxor_sys.user_password))
    for l in range(max_profiles):
        ads_id = fluxor_sys.profiles_list[l]
        email = fluxor_sys.user_password[l]['user_name']
        password = fluxor_sys.user_password[l]['password']
        logging.info(f"logging in account {email} with pass {password} in ads {ads_id}")
        if fluxor_sys.user_password[l]['logged_in_status'] == False:
            title = login_outlook_via_ads(ads_id, email, password)
            logging.info(f"success logging in")
        else: 
            logging.info(f"already logged in")

def select_random_number():
    return random.choice([10])

# def run_mail_script():
#     global current_initial_mail_count
#     followup_list = {}
#     final_followup_list = {}

#     # Calculate the date 2 days from today
#     two_days_from_today = datetime.now() + timedelta(days=2)
#     formatted_date = two_days_from_today.strftime("%Y-%m-%d")
#     today = datetime.now() 
#     formatted_date_today = today.strftime("%Y-%m-%d")

    
#     logging.info(f"Running mail script for the date: {formatted_date}")

#     # Initialize the followup and final followup lists for that date
#     followup_list[formatted_date] = []
#     final_followup_list[formatted_date] = []

#     # Load existing follow-ups and final follow-ups from JSON files if they exist
#     try:
#         with open('followup_list.json', 'r') as file:
#             existing_followups = json.load(file)
#         logging.info(f"Loaded existing follow-ups from 'followup_list.json'.")
#     except FileNotFoundError:
#         existing_followups = {}
#         logging.warning("No existing follow-up data found. Starting fresh.")

#     try:
#         with open('final_followup_list.json', 'r') as file:
#             existing_final_followups = json.load(file)
#         logging.info(f"Loaded existing final follow-ups from 'final_followup_list.json'.")
#     except FileNotFoundError:
#         existing_final_followups = {}
#         logging.warning("No existing final follow-up data found. Starting fresh.")

#     # Process today's follow-ups
#     if formatted_date_today in existing_followups:
#         logging.info(f"Processing follow-ups for {formatted_date_today}: {existing_followups[formatted_date_today]}")
#         for followup in existing_followups[formatted_date_today]:
#             profile_id = followup["profile_id"]
#             search_text = followup["search_text"]
#             recipient = followup["recipient"]
#             mail  = fluxor_sys.generate_followup_mail(recipient)
#             logging.info(f"Replying to follow-up email for recipient: {recipient}, mail: {mail}")

#             # Implement the logic for replying to the follow-up email
#             reply_sent = reply_to_email(mail["mail_to"], mail["mail_content"], profile_id, search_text)
            
#             if reply_sent:
#                 # Add to final follow-up list for further follow-ups
#                 final_followup_list[formatted_date].append({
#                     "profile_id": profile_id,
#                     "search_text": search_text,
#                     "recipient": recipient,
#                     "subject": subject
#                 })
#             logging.info(f"Added to final follow-up list: {recipient}")

#     else:
#         logging.info(f"No follow-ups found for {formatted_date_today}. Proceeding with sending initial emails.")

#     # Process today's final follow-ups
#     if formatted_date_today in existing_final_followups:
#         logging.info(f"Processing final follow-ups for {formatted_date_today}: {existing_final_followups[formatted_date_today]}")
#         for final_followup in existing_final_followups[formatted_date_today]:
#             profile_id = final_followup["profile_id"]
#             search_text = final_followup["search_text"]
#             recipient = final_followup["recipient"]
#             subject = final_followup.get("subject", "No Subject")
#             logging.info(f"Replying to final follow-up email for recipient: {recipient}")

#             mail  = fluxor_sys.generate_final_followup_mail(recipient)
            
            
#             # Implement the logic for replying to the follow-up email
#             reply_to_email(mail["mail_to"], mail["mail_content"], profile_id, search_text)
            
#             logging.info(f"Final follow-up sent to {recipient} for the subject.")

#     for i in range(len(fluxor_sys.profiles_list)):
#         print(i)
#         mail_profile = fluxor_sys.profiles_list[i]
#         no_of_mails = select_random_number()
#         logging.info(f"Profile ID: {mail_profile} - Selecting {no_of_mails} emails to send.")

#         with open('mail_list3.json', 'r') as file:
#             data = json.load(file)

#         for j in range(no_of_mails):
#             current_initial_mail_count += 1
            
                

#             mail = fluxor_sys.generate_initial_mail(data[current_initial_mail_count])
#             logging.info(f"{current_initial_mail_count} - {mail_profile} - {data[current_initial_mail_count]['first_name']} with subject '{mail['mail_subject']}'")
#             print(f"{current_initial_mail_count} - {mail_profile} - {data[current_initial_mail_count]['first_name']} ")


#             send_email(mail["mail_to"], mail["mail_subject"], mail["mail_content"], mail_profile)
#             followup_list[formatted_date].append({
#                 "profile_id": mail_profile,
#                 "search_text": mail["mail_to"] + " " + mail["mail_subject"] + mail["mail_content"],
#                 "recipient": data[current_initial_mail_count],
#                 "subject": mail["mail_subject"]
#             })
#             time.sleep(1)

#             logging.info(f"Email sent successfully to {mail['mail_to']} with subject '{mail['mail_subject']}'.")
#         logging.info(f"emails sent to {current_initial_mail_count} , total: {current_initial_mail_count}")

#     # Merge today's new follow-ups with existing follow-ups
#     if formatted_date in existing_followups:
#         existing_followups[formatted_date] = existing_followups[formatted_date] + followup_list[formatted_date]
#     else:
#         existing_followups[formatted_date] = followup_list[formatted_date]

#     if formatted_date in existing_final_followups:
#         existing_final_followups[formatted_date] = existing_final_followups[formatted_date] + final_followup_list[formatted_date]
#     else:
#         existing_final_followups[formatted_date] = final_followup_list[formatted_date]

#     # Save the merged followup_list and final_followup_list for the target date to JSON files
#     with open('followup_list.json', 'w') as file:
#         json.dump(existing_followups, file)
#     logging.info(f"Follow-up data for {formatted_date} saved to 'followup_list.json'.")

#     with open('final_followup_list.json', 'w') as file:
#         json.dump(existing_final_followups, file)
#     logging.info(f"Final follow-up data for {formatted_date} saved to 'final_followup_list.json'.")
            
    
def run_mail_script():
    global current_initial_mail_count
    followup_list = {}
    final_followup_list = {}

    # Calculate the date 2 days from today
    two_days_from_today = datetime.now() + timedelta(days=2)
    formatted_date = two_days_from_today.strftime("%Y-%m-%d")
    today = datetime.now() 
    formatted_date_today = today.strftime("%Y-%m-%d")

    logging.info(f"Running mail script for the date: {formatted_date}")

    # Initialize the followup and final followup lists for that date
    followup_list[formatted_date] = []
    final_followup_list[formatted_date] = []

    try:
        # Load existing follow-ups and final follow-ups from JSON files if they exist
        try:
            with open('new_followup_list.json', 'r') as file:
                existing_followups = json.load(file)
            logging.info(f"Loaded existing follow-ups from 'new_followup_list.json'.")
        except FileNotFoundError:
            existing_followups = {}
            logging.warning("No existing follow-up data found. Starting fresh.")

        try:
            with open('new_final_followup_list.json', 'r') as file:
                existing_final_followups = json.load(file)
            logging.info(f"Loaded existing final follow-ups from 'new_final_followup_list.json'.")
        except FileNotFoundError:
            existing_final_followups = {}
            logging.warning("No existing final follow-up data found. Starting fresh.")

        # Process today's follow-ups
        if formatted_date_today in existing_followups:
            logging.info(f"Processing follow-ups for {formatted_date_today}: {existing_followups[formatted_date_today]}")
            for followup in existing_followups[formatted_date_today]:
                profile_id = followup["profile_id"]
                search_text = followup["search_text"]
                recipient = followup["recipient"]
                mail = fluxor_sys.generate_followup_mail(recipient)
                logging.info(f"Replying to follow-up email for recipient: {recipient}, mail: {mail}")

                # Implement the logic for replying to the follow-up email
                reply_sent = reply_to_email(mail["mail_to"], mail["mail_content"], profile_id, clean_text(search_text), 1)
                print(reply_sent)

                if reply_sent:
                    # Add to final follow-up list for further follow-ups
                    final_followup_list[formatted_date].append({
                        "profile_id": profile_id,
                        "search_text": search_text,
                        "recipient": recipient,
                        "subject": followup.get("subject", "No Subject")
                    })
                print(final_followup_list)
                time.sleep(2)
                logging.info(f"Added to final follow-up list: {recipient}")
        else:
            logging.info(f"No follow-ups found for {formatted_date_today}. Proceeding with sending initial emails.")

        # Process today's final follow-ups
        if formatted_date_today in existing_final_followups:
            logging.info(f"Processing final follow-ups for {formatted_date_today}: {existing_final_followups[formatted_date_today]}")
            for final_followup in existing_final_followups[formatted_date_today]:
                profile_id = final_followup["profile_id"]
                search_text = final_followup["search_text"]
                recipient = final_followup["recipient"]
                logging.info(f"Replying to final follow-up email for recipient: {recipient}")

                mail = fluxor_sys.generate_final_followup_mail(recipient)

                # Implement the logic for replying to the follow-up email
                reply_to_email(mail["mail_to"], mail["mail_content"], profile_id, clean_text(search_text), 2)
                time.sleep(2)

                logging.info(f"Final follow-up sent to {recipient} for the subject.")

        max_profiles = min(len(fluxor_sys.profiles_list), len(fluxor_sys.user_password))
        print(f"max_profiles {max_profiles}")
        for i in range(max_profiles):
            print(f"{i} / {len(fluxor_sys.profiles_list)}")
            mail_profile = fluxor_sys.profiles_list[i]
            no_of_mails = select_random_number()
            logging.info(f"Profile ID: {mail_profile} - Selecting {no_of_mails} emails to send.")

            with open('new-leads.json', 'r') as file:
                data = json.load(file)

            for j in range(no_of_mails):
                current_initial_mail_count += 1
                
                print(f"{j} / {len(fluxor_sys.profiles_list)} current_initial_mail_count - {current_initial_mail_count} / {len(data)}")

                mail = fluxor_sys.generate_initial_mail(data[current_initial_mail_count], fluxor_sys.user_password[i]["sender_id"])
                logging.info(f"{current_initial_mail_count} - {mail_profile} - {data[current_initial_mail_count]['first_name']} with subject '{mail['mail_subject']}'")
                print(f"{current_initial_mail_count} - {mail_profile} - {data[current_initial_mail_count]['first_name']} ")

                send_email(mail["mail_to"], mail["mail_subject"], mail["mail_content"], mail_profile)
                followup_list[formatted_date].append({
                    "profile_id": mail_profile,
                    "search_text": mail["mail_to"] + " " + mail["mail_subject"] + " " + mail["mail_content"][:40],
                    "recipient": {**data[current_initial_mail_count], "sender_id": fluxor_sys.user_password[i]["sender_id"]},
                    "subject": mail["mail_subject"]
                })
                time.sleep(2)

                logging.info(f"Email sent successfully to {mail['mail_to']} with subject '{mail['mail_subject']}'.")
            logging.info(f"Emails sent to {current_initial_mail_count}, total: {current_initial_mail_count}")
        # Merge today's new follow-ups with existing follow-ups
        if formatted_date in existing_followups:
            existing_followups[formatted_date] = existing_followups[formatted_date] + followup_list[formatted_date]
        else:
            existing_followups[formatted_date] = followup_list[formatted_date]

        if formatted_date in existing_final_followups:
            existing_final_followups[formatted_date] = existing_final_followups[formatted_date] + final_followup_list[formatted_date]
        else:
            existing_final_followups[formatted_date] = final_followup_list[formatted_date]

    except Exception as e:
        logging.error(f"An error occurred: {e}")

    finally:
        # Save the merged followup_list and final_followup_list for the target date to JSON files
        with open('new_followup_list.json', 'w') as file:
            json.dump(existing_followups, file)
        logging.info(f"Follow-up data for {formatted_date} saved to 'new_followup_list.json'.")

        with open('new_final_followup_list.json', 'w') as file:
            json.dump(existing_final_followups, file)
        logging.info(f"Final follow-up data for {formatted_date} saved to 'new_final_followup_list.json'.")


def temp_run_mail_script(temp_current_initial_mail_count, profile_id, user_password_obj):
    global current_initial_mail_count
    followup_list = {}
    final_followup_list = {}
    lead_list = {}

    # Calculate the date 2 days from today
    two_days_from_today = datetime.now() + timedelta(days=2)
    formatted_date = two_days_from_today.strftime("%Y-%m-%d")
    today = datetime.now() 
    formatted_date_today = today.strftime("%Y-%m-%d")

    logging.info(f"Running mail script for the date: {formatted_date}")

    # Initialize the followup and final followup lists for that date
    followup_list[formatted_date] = []
    final_followup_list[formatted_date] = []
    lead_list[formatted_date] = []

    try:
        # Load existing follow-ups and final follow-ups from JSON files if they exist
        try:
            with open(f'{profile_id}_new_followup_list.json', 'r') as file:
                existing_followups = json.load(file)
            logging.info(f"Loaded existing follow-ups from f'{profile_id}_new_followup_list.json'.")
        except FileNotFoundError:
            existing_followups = {}
            logging.warning("No existing follow-up data found. Starting fresh.")

        try:
            with open(f'{profile_id}_new_final_followup_list.json', 'r') as file:
                existing_final_followups = json.load(file)
            logging.info(f"Loaded existing final follow-ups from f'{profile_id}_new_final_followup_list.json'.")
        except FileNotFoundError:
            existing_final_followups = {}
            logging.warning("No existing final follow-up data found. Starting fresh.")
        try:
            with open(f'{profile_id}_lead_list.json', 'r') as file:
                existing_lead_list = json.load(file)
            logging.info(f"Loaded existing final follow-ups from f'{profile_id}_lead_list.json'.")
        except FileNotFoundError:
            existing_lead_list = {}
            logging.warning("No existing final follow-up data found. Starting fresh.")

        # Process today's follow-ups
        if formatted_date_today in existing_followups:
            logging.info(f"Processing follow-ups for {formatted_date_today}: {existing_followups[formatted_date_today]}")
            for followup in existing_followups[formatted_date_today]:
                profile_id = followup["profile_id"]
                search_text = followup["search_text"]
                recipient = followup["recipient"]
                mail = fluxor_sys.generate_followup_mail(recipient)
                logging.info(f"Replying to follow-up email for recipient: {recipient}, mail: {mail}")

                # Implement the logic for replying to the follow-up email
                reply_sent = reply_to_email(mail["mail_to"], mail["mail_content"], profile_id, clean_text(search_text), 1)
                print(reply_sent)

                if reply_sent:
                    # Add to final follow-up list for further follow-ups
                    final_followup_list[formatted_date].append({
                        "profile_id": profile_id,
                        "search_text": search_text,
                        "recipient": recipient,
                        "subject": followup.get("subject", "No Subject")
                    })
                else:
                    lead_list[formatted_date].append({
                        "profile_id": profile_id,
                        "search_text": search_text,
                        "recipient": recipient,
                        "subject": followup.get("subject", "No Subject")
                    })
                print(final_followup_list)
                time.sleep(2)
                logging.info(f"Added to final follow-up list: {recipient}")
        else:
            logging.info(f"No follow-ups found for {formatted_date_today}. Proceeding with sending initial emails.")

        # Process today's final follow-ups
        # if formatted_date_today in existing_final_followups:
        #     logging.info(f"Processing final follow-ups for {formatted_date_today}: {existing_final_followups[formatted_date_today]}")
        #     for final_followup in existing_final_followups[formatted_date_today]:
        #         profile_id = final_followup["profile_id"]
        #         search_text = final_followup["search_text"]
        #         recipient = final_followup["recipient"]
        #         logging.info(f"Replying to final follow-up email for recipient: {recipient}")

        #         mail = fluxor_sys.generate_final_followup_mail(recipient)

        #         # Implement the logic for replying to the follow-up email
        #         reply_sent = reply_to_email(mail["mail_to"], mail["mail_content"], profile_id, clean_text(search_text), 2)
        #         time.sleep(2)
        #         if reply_sent == False:
        #             # Add to final follow-up list for further follow-ups
        #             final_followup_list[formatted_date].append({
        #                 "profile_id": profile_id,
        #                 "search_text": search_text,
        #                 "recipient": recipient,
        #                 "subject": followup.get("subject", "No Subject")
        #             })

        #         logging.info(f"Final follow-up sent to {recipient} for the subject.")

        max_profiles = min(len(fluxor_sys.profiles_list), len(fluxor_sys.user_password))
        print(f"max_profiles {max_profiles}")
        for i in range(max_profiles):
            # print(f"{i} / {len(fluxor_sys.profiles_list)}")
            mail_profile = profile_id
            no_of_mails = select_random_number()
            logging.info(f"Profile ID: {mail_profile} - Selecting {no_of_mails} emails to send.")

            with open('new-leads.json', 'r') as file:
                data = json.load(file)

            for j in range(no_of_mails):
                temp_current_initial_mail_count += 1
                
                print(f"{j} / {profile_id} current_initial_mail_count - {temp_current_initial_mail_count} / {len(data)}")

                mail = fluxor_sys.generate_initial_mail(data[temp_current_initial_mail_count], user_password_obj["sender_id"])
                logging.info(f"{temp_current_initial_mail_count} - {mail_profile} - {data[temp_current_initial_mail_count]['first_name']} with subject '{mail['mail_subject']}'")
                print(f"{temp_current_initial_mail_count} - {mail_profile} - {data[temp_current_initial_mail_count]['first_name']} ")

                send_email(mail["mail_to"], mail["mail_subject"], mail["mail_content"], mail_profile)
                followup_list[formatted_date].append({
                    "profile_id": mail_profile,
                    "search_text": mail["mail_to"] + " " + mail["mail_subject"] + " " + mail["mail_content"][:40],
                    "recipient": {**data[temp_current_initial_mail_count], "sender_id": user_password_obj["sender_id"]},
                    "subject": mail["mail_subject"]
                })
                time.sleep(2)

                logging.info(f"Email sent successfully to {mail['mail_to']} with subject '{mail['mail_subject']}'.")
            logging.info(f"Emails sent to {temp_current_initial_mail_count}, total: {temp_current_initial_mail_count}")
        # Merge today's new follow-ups with existing follow-ups
        if formatted_date in existing_followups:
            existing_followups[formatted_date] = existing_followups[formatted_date] + followup_list[formatted_date]
        else:
            existing_followups[formatted_date] = followup_list[formatted_date]

        if formatted_date in existing_final_followups:
            existing_final_followups[formatted_date] = existing_final_followups[formatted_date] + final_followup_list[formatted_date]
        else:
            existing_final_followups[formatted_date] = final_followup_list[formatted_date]
            
        if formatted_date in existing_lead_list:
            existing_lead_list[formatted_date] = existing_lead_list[formatted_date] + lead_list[formatted_date]
        else:
            existing_lead_list[formatted_date] = lead_list[formatted_date]

    except Exception as e:
        if formatted_date in existing_followups:
            existing_followups[formatted_date] = existing_followups[formatted_date] + followup_list[formatted_date]
        else:
            existing_followups[formatted_date] = followup_list[formatted_date]

        if formatted_date in existing_final_followups:
            existing_final_followups[formatted_date] = existing_final_followups[formatted_date] + final_followup_list[formatted_date]
        else:
            existing_final_followups[formatted_date] = final_followup_list[formatted_date]
        logging.error(f"An error occurred: {e}")
       
        if formatted_date in existing_lead_list:
            existing_lead_list[formatted_date] = existing_lead_list[formatted_date] + lead_list[formatted_date]
        else:
            existing_lead_list[formatted_date] = lead_list[formatted_date]
    finally:
        # Save the merged followup_list and final_followup_list for the target date to JSON files
        with open(f'{profile_id}_new_followup_list.json', 'w') as file:
            json.dump(existing_followups, file)
        logging.info(f"Follow-up data for {formatted_date} saved to f'{profile_id}_new_followup_list.json'.")

        with open(f'{profile_id}_new_final_followup_list.json', 'w') as file:
            json.dump(existing_final_followups, file)
        logging.info(f"Final follow-up data for {formatted_date} saved to f'{profile_id}_new_final_followup_list.json'.")
        
        with open(f'{profile_id}_lead_list.json', 'w') as file:
            json.dump(existing_lead_list, file)
        logging.info(f"lead follow-up data for {formatted_date} saved to f'{profile_id}_lead_list.json'.")

   

def schedule_tasks():
    # Clear all scheduled jobs
    schedule.clear()
    logging.info("Cleared all previous scheduled jobs")

    # Schedule the tasks 5 times randomly between 9 AM and 6 PM
    start_time = datetime.strptime("09:00", "%H:%M")
    end_time = datetime.strptime("18:00", "%H:%M")

    times_scheduled = []
    for _ in range(5):
        while True:
            random_time = start_time + timedelta(
                minutes=random.randint(0, int((end_time - start_time).total_seconds() / 60))
            )
            schedule_time = random_time.strftime("%H:%M")
            buffer_start = random_time - timedelta(minutes=45)
            buffer_end = random_time + timedelta(minutes=45)

            # Ensure the random time is not within ±5 minutes of any already scheduled time
            if not any(buffer_start <= t <= buffer_end for t in times_scheduled):
                times_scheduled.append(random_time)
                schedule.every().day.at(schedule_time).do(run_mail_script)
                logging.info(f"Scheduled a task at {schedule_time}")
                break

def run_scheduler():
    schedule_tasks()
    logging.info("Scheduler started")
    while True:
        schedule.run_pending()
        time.sleep(30)  # Check every 30 seconds

if __name__ == "__main__":
    # run_scheduler()
    print(f"global current_initial_mail_count at start: {current_initial_mail_count}")
    
    # temp_run_mail_script(972, "klfox58", {"user_name":"tracy@boomerangapi.co.in", "password":"1#Boomerang", "sender_id": "Tracy","logged_in_status": True })
    # temp_run_mail_script(982, "klfox59", {"user_name":"sheri.foster@boomerangmarketing.co.in", "password":"1#Boomerang", "sender_id": "Sheri","logged_in_status": True })
    # temp_run_mail_script(990, "klfox5a", {"user_name":"lisa.foley@boomerangnetworks.co.in", "password":"1#Boomerang", "sender_id": "Lisa","logged_in_status": True })
    # temp_run_mail_script(730, "klfox5b", {"user_name":"tracy.dhyani@boomerangnetworks.co.in", "password":"1#Boomerang", "sender_id": "Tracy","logged_in_status": True })
    # temp_run_mail_script(740, "klfox5c", {"user_name":"sheri@boomerangdigital.co.in", "password":"1#Boomerang", "sender_id": "Sheri","logged_in_status": True })
    # temp_run_mail_script(750, "klfox5d", {"user_name":"lisa@boomeranghub.co.in", "password":"1#Boomerang", "sender_id": "Lisa","logged_in_status": True })
    # temp_run_mail_script(760, "klfox5e", {"user_name":"tracy@boomeranghub.co.in", "password":"1#Boomerang", "sender_id": "Tracy","logged_in_status": True })
    # temp_run_mail_script(770, "klfox5f", {"user_name":"sheri.foster@boomeranginc.co.in", "password":"1#Boomerang", "sender_id": "Sheri","logged_in_status": True })
    # temp_run_mail_script(780, "klfox5g", {"user_name":"sheri@boomeranginfo.co.in", "password":"1#Boomerang", "sender_id": "Sheri","logged_in_status": True})
    # temp_run_mail_script(794, "klfox5h", {"user_name":"sheri.foster@boomerangmail.co.in", "password":"1#Boomerang", "sender_id": "Sheri","logged_in_status": True })
    temp_run_mail_script(800, "klh8va2", {"user_name": "lisa.foley@boomerangmailpro.co.in", "password": "1#Boomerang", "sender_id": "Lisa","logged_in_status": True})
    temp_run_mail_script(810, "klh8va3", {"user_name": "tracy.dhyani@boomerangmailpro.co.in", "password": "1#Boomerang", "sender_id": "Tracy","logged_in_status": True})
    ### temp_run_mail_script(800, "klh8va4", {"user_name": "lisa@boomerangcloud.co.in", "password": "1#Boomerang", "sender_id": "Lisa","logged_in_status": True})
    temp_run_mail_script(820, "klh8va5", {"user_name": "tracy@boomerangcloud.co.in", "password": "1#Boomerang", "sender_id": "Tracy","logged_in_status": True})
    ### temp_run_mail_script(800, "klh8va6", {"user_name": "lisa.foley@boomerangcore.co.in", "password": "1#Boomerang", "sender_id": "Lisa","logged_in_status": True})
    temp_run_mail_script(830, "klh8va8", {"user_name": "tracy.dhyani@boomerangcore.co.in", "password": "1#Boomerang", "sender_id": "Tracy","logged_in_status": True})
    ### temp_run_mail_script(800, "klh8va9", {"user_name": "lisa@boomerangpro.co.in", "password": "1#Boomerang", "sender_id": "Lisa","logged_in_status": True})
    temp_run_mail_script(840, "klh8vaa", {"user_name": "tracy@boomerangpro.co.in", "password": "1#Boomerang", "sender_id": "Tracy","logged_in_status": True})
    temp_run_mail_script(850, "klh8vab", {"user_name": "lisa.foley@boomerangsolutions.co.in", "password": "1#Boomerang", "sender_id": "Lisa","logged_in_status": True})
    # temp_run_mail_script(860, "klh8vac", {"user_name": "tracy.dhyani@boomerangsolutions.co.in", "password": "1#Boomerang", "sender_id": "Tracy","logged_in_status": True})
    # temp_run_mail_script(870, "klh8vad", {"user_name": "lisa@boomerangteam.co.in", "password": "1#Boomerang", "sender_id": "Lisa","logged_in_status": True})
    # temp_run_mail_script(880, "klh8vae", {"user_name": "tracy@boomerangteam.co.in", "password": "1#Boomerang", "sender_id": "Tracy","logged_in_status": True})
    # temp_run_mail_script(890, "klh8vaf", {"user_name": "lisa@boomerangtechs.co.in", "password": "1#Boomerang", "sender_id": "Lisa","logged_in_status": True})
    # temp_run_mail_script(900, "klh8vag", {"user_name": "tracy@boomerangtechs.co.in", "password": "1#Boomerang", "sender_id": "Tracy","logged_in_status": True})
    # temp_run_mail_script(912, "klh8vah", {"user_name": "lisa.foley@boomerangcloud.in", "password": "1#Boomerang", "sender_id": "Lisa","logged_in_status": True})
    # temp_run_mail_script(922, "klh8vai", {"user_name": "tracy.dhyani@boomerangcloud.in", "password": "1#Boomerang", "sender_id": "Tracy","logged_in_status": True})
    # temp_run_mail_script(938, "klh8vaj", {"user_name": "lisa@boomerangcore.in", "password": "1#Boomerang", "sender_id": "Lisa","logged_in_status": True})
    # temp_run_mail_script(948, "klh8vak", {"user_name": "tracy@boomerangcore.in", "password": "1#Boomerang", "sender_id": "Tracy","logged_in_status": True})
    # temp_run_mail_script(950, "klh8val", {"user_name": "lisa.foley@boomerangdigital.in", "password": "1#Boomerang", "sender_id": "Lisa","logged_in_status": True})
    # temp_run_mail_script(960, "klh8vam", {"user_name": "tracy.dhyani@boomerangdigital.in", "password": "1#Boomerang", "sender_id": "Tracy","logged_in_status": True})
    # run_mail_script()
    # login_mails()
    print(f"global current_initial_mail_count at end: {current_initial_mail_count}")
    
