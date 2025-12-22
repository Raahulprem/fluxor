import schedule
import time
import random
import logging
import json
from datetime import datetime, timedelta
from utils.source import ExportVariables
from outlook.email_sender import send_email
from google.google_email_sender import send_google_email
from outlook.email_reply import reply_to_email
from google.google_email_reply import google_reply_to_email
from utils.heplers import clean_text
from outlook.mail_login import login_outlook_via_ads



class Main:
    def __init__(self, data,followup_file,final_followup_file,start_time,end_time,esp, log_file,gap, error_file, leads_file,no_of_scheduled=5, no_of_followups=1, mail_index=0, mails_per_round=4 ):
        self.data = data
        self.followup_file = followup_file
        self.final_followup_file = final_followup_file
        self.start_time = start_time
        self.end_time = end_time
        self.esp = esp
        self.source = ExportVariables()
        self.curr_mail_index = mail_index
        self.gap = gap
        self.error_file = error_file
        self.leads_file = leads_file
        self.no_of_scheduled = no_of_scheduled
        self.no_of_followups = no_of_followups
        self.mails_per_round= mails_per_round
        logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s', filename=log_file)
        print(data,followup_file,final_followup_file,start_time,end_time,esp, log_file,gap)
        


    def followup_mail(self):
        followup_list = {}
        final_followup_list = {}
        lead_list = {}
        error_list = {}
        # Calculate the date 2 days from today
        two_days_from_today = datetime.now() + timedelta(days=2)
        formatted_date = two_days_from_today.strftime("%Y-%m-%d")
        today = datetime.now() 
        formatted_date_today = today.strftime("%Y-%m-%d")
        
        
        final_followup_list[formatted_date] = {}
        lead_list[formatted_date_today] = {}
        error_list[formatted_date_today] = {}
        reply_sent = False
        try:
            try:
                with open(self.followup_file, 'r') as file:
                    existing_followups = json.load(file)
                logging.info(f"Loaded existing follow-ups from {self.followup_file}.")
            except FileNotFoundError:
                existing_followups = {}
                logging.warning("No existing follow-up data found. Starting fresh.")
            try:
                with open(self.final_followup_file, 'r') as file:
                    existing_final_followups = json.load(file)
                logging.info(f"Loaded existing final follow-ups from {self.final_followup_file}.")
            except FileNotFoundError:
                existing_final_followups = {}
                logging.warning("No existing final follow-up data found. Starting fresh.")
            try:
                with open(self.leads_file, 'r') as file:
                    existing_lead_list = json.load(file)
                logging.info(f"Loaded existing final follow-ups from {self.leads_file}.")
            except FileNotFoundError:
                existing_lead_list = {}
                logging.warning("No existing final follow-up data found. Starting fresh.")
            
        
            try:
                with open(self.error_file, 'r') as file:
                    existing_error = json.load(file)
                logging.info(f"Loaded existing follow-ups from {self.error_file}.")
            except FileNotFoundError:
                existing_error = {}
                logging.warning("No existing follow-up data found. Starting fresh.")

            # Process today's follow-ups
            if formatted_date_today in existing_followups:
                logging.info(f"Processing follow-ups for {formatted_date_today}: {existing_followups[formatted_date_today]}")
                for followup in existing_followups[formatted_date_today]:
                    profile_id = followup["profile_id"]
                    search_text = followup["search_text"]
                    recipient = followup["recipient"]
                    mail = self.source.generate_followup_mail(recipient)
                    logging.info(f"Replying to follow-up email for recipient: {recipient}, mail: {mail}")

                    # Implement the logic for replying to the follow-up email
                    if followup["esp"] == "google":
                        try:
                            reply_sent = google_reply_to_email(mail["mail_to"], mail["mail_content"], profile_id, search_text, 1)
                            print(f"followup ggogle mail {profile_id}")

                            if reply_sent:
                                # Add to final follow-up list for further follow-ups
                                final_followup_list[formatted_date].append({
                                    "profile_id": profile_id,
                                    "search_text": search_text,
                                    "recipient": recipient,
                                    "subject": followup.get("subject", "No Subject"),
                                    "esp": followup["esp"]
                                })
                            else:
                                lead_list[formatted_date_today].append({
                                    "profile_id": profile_id,
                                    "search_text": search_text,
                                    "recipient": recipient,
                                    "subject": followup.get("subject", "No Subject"),
                                    "esp": followup["esp"]
                                })
                            print(final_followup_list)
                            logging.info(f"Added to final follow-up list: {recipient}")
                        except:
                            error_list[formatted_date_today].append({
                                    "profile_id": profile_id,
                                    "search_text": search_text,
                                    "recipient": recipient,
                                    "subject": followup.get("subject", "No Subject"),
                                    "esp": followup["esp"]
                                })
                        
                        time.sleep(2)
                            
                    else:
                        try:
                            reply_sent = reply_to_email(mail["mail_to"], mail["mail_content"], profile_id, clean_text(search_text), 1)
                            print(reply_sent)
                            print(f"followup outlook mail {profile_id}")

                            if reply_sent:
                                # Add to final follow-up list for further follow-ups
                                final_followup_list[formatted_date].append({
                                    "profile_id": profile_id,
                                    "search_text": search_text,
                                    "recipient": recipient,
                                    "subject": followup.get("subject", "No Subject"),
                                    "esp": followup["esp"]
                                })
                            else:
                                lead_list[formatted_date_today].append({
                                    "profile_id": profile_id,
                                    "search_text": search_text,
                                    "recipient": recipient,
                                    "subject": followup.get("subject", "No Subject"),
                                    "esp": followup["esp"]
                                })
                            print(final_followup_list)
                        except:
                            error_list[formatted_date_today].append({
                                    "profile_id": profile_id,
                                    "search_text": search_text,
                                    "recipient": recipient,
                                    "subject": followup.get("subject", "No Subject"),
                                    "esp": followup["esp"]
                                })
                        
                        time.sleep(2)
                    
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

                    mail = self.source.generate_final_followup_mail(recipient)

                   
                    if final_followup["esp"] == "google":
                        try:
                            # Implement the logic for replying to the follow-up email
                            reply_sent = google_reply_to_email(mail["mail_to"], mail["mail_content"], profile_id, search_text, 2)
                            print(f"final followup ggogle mail {profile_id}")
                            if reply_sent == False:
                                # Add to final follow-up list for further follow-ups
                                lead_list[formatted_date_today].append({
                                    "profile_id": profile_id,
                                    "search_text": search_text,
                                    "recipient": recipient,
                                    "subject": final_followup.get("subject", "No Subject")
                                })
                        except:
                            error_list[formatted_date_today].append({
                                    "profile_id": profile_id,
                                    "search_text": search_text,
                                    "recipient": recipient,
                                    "subject": final_followup.get("subject", "No Subject"),
                                    "esp": final_followup["esp"]
                                })
                        time.sleep(2)
                    else:
                        try:
                            reply_sent = reply_to_email(mail["mail_to"], mail["mail_content"], profile_id, clean_text(search_text), 2)
                            
                            print(f"final followup outlook mail {profile_id}")
                            if reply_sent == False:
                                # Add to final follow-up list for further follow-ups
                                lead_list[formatted_date_today].append({
                                    "profile_id": profile_id,
                                    "search_text": search_text,
                                    "recipient": recipient,
                                    "subject": followup.get("subject", "No Subject")
                                })
                        except:
                            error_list[formatted_date_today].append({
                                    "profile_id": profile_id,
                                    "search_text": search_text,
                                    "recipient": recipient,
                                    "subject": final_followup.get("subject", "No Subject"),
                                    "esp": final_followup["esp"]
                                })
                        time.sleep(2)
                        

                    logging.info(f"Final follow-up sent to {recipient} for the subject.")
            if formatted_date in existing_final_followups:
                existing_final_followups[formatted_date] = existing_final_followups[formatted_date] + final_followup_list[formatted_date]
            else:
                existing_final_followups[formatted_date] = final_followup_list[formatted_date]
                
            if formatted_date_today in existing_lead_list:
                existing_lead_list[formatted_date_today] = existing_lead_list[formatted_date_today] + lead_list[formatted_date_today]
            else:
                existing_lead_list[formatted_date_today] = lead_list[formatted_date_today]
                
            if formatted_date_today in existing_error:
                existing_error[formatted_date_today] = existing_error[formatted_date_today] + error_list[formatted_date_today]
            else:
                existing_error[formatted_date_today] = error_list[formatted_date_today]

        except:
            if formatted_date in existing_final_followups:
                existing_final_followups[formatted_date] = existing_final_followups[formatted_date] + final_followup_list[formatted_date]
            else:
                existing_final_followups[formatted_date] = final_followup_list[formatted_date]
                
            if formatted_date_today in existing_lead_list:
                existing_lead_list[formatted_date_today] = existing_lead_list[formatted_date_today] + lead_list[formatted_date_today]
            else:
                existing_lead_list[formatted_date_today] = lead_list[formatted_date_today]
                
            if formatted_date_today in existing_error:
                existing_error[formatted_date_today] = existing_error[formatted_date_today] + error_list[formatted_date_today]
            else:
                existing_error[formatted_date_today] = error_list[formatted_date_today]
        finally:
            with open(self.final_followup_file, 'w') as file:
                json.dump(existing_final_followups, file)
            logging.info(f"Final follow-up data for {formatted_date} saved to f'{self.final_followup_file}'.")
            
            with open(self.followup_file, 'w') as file:
                json.dump(existing_lead_list, file)
            logging.info(f"lead follow-up data for {formatted_date} saved to f'{self.followup_file}'.")
            
            with open(self.error_file, 'w') as file:
                json.dump(existing_error, file)
            logging.info(f"Follow-up data for {formatted_date} saved to {self.error_file}.")

            
            


    def inititial_mail(self):
        followup_list = {}
        error_list = {}
        # Calculate the date 2 days from today
        two_days_from_today = datetime.now() + timedelta(days=2)
        formatted_date = two_days_from_today.strftime("%Y-%m-%d")
        today = datetime.now() 
        formatted_date_today = today.strftime("%Y-%m-%d")

        logging.info(f"Running mail script for the date: {formatted_date}")
        
        try:
            with open(self.followup_file, 'r') as file:
                existing_followups = json.load(file)
            logging.info(f"Loaded existing follow-ups from {self.followup_file}.")
        except FileNotFoundError:
            existing_followups = {}
            logging.warning("No existing follow-up data found. Starting fresh.")
            
            
        try:
            with open(self.error_file, 'r') as file:
                existing_error = json.load(file)
            logging.info(f"Loaded existing follow-ups from {self.error_file}.")
        except FileNotFoundError:
            existing_error = {}
            logging.warning("No existing follow-up data found. Starting fresh.")


        # Initialize the followup and final followup lists for that date
        followup_list[formatted_date] = []
        error_list[formatted_date_today] = []
        temp_current_initial_mail_count = self.curr_mail_index
        try:
            max_profiles = min(len(self.source.profiles_list), len(self.source.user_password))
            for i in range(max_profiles):
            # print(f"{i} / {len(fluxor_sys.profiles_list)}")
                mail_profile = self.source.profiles_list[i]
                no_of_mails = self.mails_per_round
                logging.info(f"Profile ID: {mail_profile} - Selecting {no_of_mails} emails to send.")

                with open(self.data, 'r') as file:
                    data = json.load(file)

                for j in range(no_of_mails):
                    temp_current_initial_mail_count += 1
                    
                    print(f"{j} / {mail_profile} current_initial_mail_count - {temp_current_initial_mail_count} / {len(data)}")
                    print(f"temp_current_initial_mail_count - {temp_current_initial_mail_count}")
                    mail = self.source.generate_initial_mail(data[temp_current_initial_mail_count], self.source.user_password[i]["sender_id"])
                    logging.info(f"{temp_current_initial_mail_count} - {mail_profile} - {data[temp_current_initial_mail_count]['first_name']} with subject '{mail['mail_subject']}'")
                    print(f"{temp_current_initial_mail_count} - {mail_profile} - {data[temp_current_initial_mail_count]['first_name']} ")
                    query =""
                    if self.esp == "google" :
                        try:
                            query = send_google_email(mail["mail_to"], mail["mail_subject"], mail["mail_content"], mail_profile)
                            followup_list[formatted_date].append({
                                "profile_id": mail_profile,
                                "search_text": query,
                                "recipient": {**data[temp_current_initial_mail_count], "sender_id": self.source.user_password[i]["sender_id"]},
                                "subject": mail["mail_subject"],
                                "esp" : self.esp
                            })
                        except:
                            error_list[formatted_date_today].append({
                                "profile_id": mail_profile,
                                "search_text": query,
                                "recipient": {**data[temp_current_initial_mail_count], "sender_id": self.source.user_password[i]["sender_id"]},
                                "subject": mail["mail_subject"],
                                "esp" : self.esp
                            })
                    else:
                        try:
                            send_email(mail["mail_to"], mail["mail_subject"], mail["mail_content"], mail_profile)
                            followup_list[formatted_date].append({
                                "profile_id": mail_profile,
                                "search_text": mail["mail_to"] + " " + mail["mail_subject"] + " " + mail["mail_content"][:40],
                                "recipient": {**data[temp_current_initial_mail_count], "sender_id": self.source.user_password[i]["sender_id"]},
                                "subject": mail["mail_subject"],
                                "esp" : self.esp
                            })  
                        except:
                            error_list[formatted_date_today].append({
                                "profile_id": mail_profile,
                                "search_text": mail["mail_to"] + " " + mail["mail_subject"] + " " + mail["mail_content"][:40],
                                "recipient": {**data[temp_current_initial_mail_count], "sender_id": self.source.user_password[i]["sender_id"]},
                                "subject": mail["mail_subject"],
                                "esp" : self.esp
                            }) 
                    
                    time.sleep(2)

                    logging.info(f"Email sent successfully to {mail['mail_to']} with subject '{mail['mail_subject']}'.")
                logging.info(f"Emails sent to {temp_current_initial_mail_count}, total: {temp_current_initial_mail_count}")
            if formatted_date in existing_followups:
                existing_followups[formatted_date] = existing_followups[formatted_date] + followup_list[formatted_date]
            else:
                existing_followups[formatted_date] = followup_list[formatted_date]
                
            if formatted_date_today in existing_error:
                existing_error[formatted_date_today] = existing_error[formatted_date_today] + error_list[formatted_date_today]
            else:
                existing_error[formatted_date_today] = error_list[formatted_date_today]
        except Exception as e:
            print(f" error running script initial mail for {formatted_date_today} {e}")
            if formatted_date in existing_followups:
                existing_followups[formatted_date] = existing_followups[formatted_date] + followup_list[formatted_date]
            else:
                existing_followups[formatted_date] = followup_list[formatted_date]
            
            if formatted_date_today in existing_error:
                existing_error[formatted_date_today] = existing_error[formatted_date_today] + error_list[formatted_date_today]
            else:
                existing_error[formatted_date_today] = error_list[formatted_date_today]
        finally:
            self.curr_mail_index = temp_current_initial_mail_count
            # Save the merged followup_list and final_followup_list for the target date to JSON files
            with open(self.followup_file, 'w') as file:
                json.dump(existing_followups, file)
            logging.info(f"Follow-up data for {formatted_date} saved to {self.followup_file}.")
            
            with open(self.error_file, 'w') as file:
                json.dump(existing_error, file)
            logging.info(f"Follow-up data for {formatted_date_today} saved to {self.error_file}.")
                


    def schedule_tasks(self):
        # Clear all scheduled jobs
        schedule.clear()
        logging.info("Cleared all previous scheduled jobs")

        # Schedule the tasks 5 times randomly between 9 AM and 6 PM
        start_time = datetime.strptime(self.start_time, "%H:%M")
        end_time = datetime.strptime(self.end_time, "%H:%M")

        times_scheduled = []
        for _ in range(self.no_of_scheduled):
            while True:
                random_time = start_time + timedelta(
                    minutes=random.randint(0, int((end_time - start_time).total_seconds() / 60))
                )
                schedule_time = random_time.strftime("%H:%M")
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
                        schedule.every().day.at(schedule_time).do(self.followup_mail())
                    logging.info(f"Scheduled a task at {schedule_time}")
                    break

    def run_scheduler(self):
        self.schedule_tasks()
        logging.info("Scheduler started")
        while True:
            print("Scheduler started")
            schedule.run_pending()
            time.sleep(30)  # Check every 30 seconds

# Example usage:
# main = Main(data="new-leads-ar.json",
# followup_file="new_followup_list2.json",
# final_followup_file="new_final_followup_list2.json",
# start_time="20:24",
# end_time="23:50",
# esp="google",
# log_file="scheduler-new.log",
# gap=25,
# error_file="error.json",
# leads_file="leads.json",
# no_of_followups=0,
# no_of_scheduled=5,
# mail_index=474,
# # mail_index=0,
# mails_per_round=2)



main = Main(data="leads-str.json",
followup_file="followup_list-str.json",
final_followup_file="final_followup_list-str.json",
start_time="13:35",
end_time="13:40",
esp="google",
log_file="scheduler-new-str.log",
gap=20,
error_file="error-str.json",
leads_file="leads-str.json",
no_of_followups=0,
no_of_scheduled=1,
mail_index=20,
mails_per_round=2)

main.run_scheduler()
