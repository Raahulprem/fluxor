
# from email_sender import send_email
# from email_reply import reply_to_email
# from google_email_sender import send_google_email
# from google_email_reply import google_reply_to_email
import logging
import json
import random
import time
from utils.data_converter import csv_to_json
from outlook.email_sender import send_email
from google.google_email_sender import send_google_email
from outlook.email_reply import reply_to_email
from google.google_email_reply import google_reply_to_email
from utils.source import ExportVariables

# csv_to_json("", "")  # Enter the input CSV file name as first input and the output file name that you want as second input
# with open("new-leads-ar.json", 'r') as file:
#     data = json.load(file)
# source  = ExportVariables()
# try:
#     copy = source.generate_initial_mail(data[0], "raahul")
#     print(copy)
# except Exception as e:
#     print(e)
query = send_google_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "kmqr315")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klfox5b")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klfox5c")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klfox5d")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klfox5e")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klfox5f")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klfox5g")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klfox5h")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8va2")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8va3")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8va4")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8va5")
# ## send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8va6")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8va8")
# ## send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8va9")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8vaa")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8vab")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8vac")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8vad")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8vae")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8vaf")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8vag")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8vah")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8vai")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8vaj")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8vak")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8val")
# send_email("raahulprem@odstdio.com", "hello there", "checking in to know your availablity", "klh8vam")

# with open('mail_list2.json', 'r') as file:
#             data = json.load(file)
            
# new_data = []
# mails_test = ["raahulprem@odstdio.com", "akhilesh@chitlangia.co", "sathish@odstdio.com"]

# def select_random_mail():
#     return random.choice(mails_test)

# for i in range(len(data)):
#     new_data.append({
#          "email": select_random_mail(),
#         "first_name": data[i]["first_name"],
#         "position": data[i]["position"],
#         "company_name":data[i]["company_name"],
#         }   
#     )

# with open('mail_list3.json', 'w') as file:
#         json.dump(new_data, file)


time.sleep(30)
# google_reply_to_email("test", "hey following up with you", "kmqr315", query, 2)



