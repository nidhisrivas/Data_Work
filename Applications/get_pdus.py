#!/usr/bin/python3

# A Python script using PowerIQ data source in Ecxel Spread sheet form , which would be resynchronized with TD-Inventory using tools and logic for data cleaning, verification and converting in CSV form to be imported  into NetBox


import time
import os
import re
import csv
import json
import pandas as pd
import numpy as np
import requests
from requests import Session
from pprint import pprint
from dotenv import load_dotenv
load_dotenv()



def generate_coloumns():
    '''A module to read a csv file and selecting columns'''

    print("Generating Columns ...Hang in there\n")
    # time.sleep(4)
    contact = []
    col_list = ["id", "description", "manufacturer", "ip_address", "parent", "type",
                "caption", "preferred_name", "name", "model", "location", "serial_number", "contact"]
    # data = pd.read_csv("Pdus.csv",index_col="name",usecols=col_list)
    data = pd.read_csv("Data/Pdus.csv", usecols=col_list)
    csv_df = pd.DataFrame(data)

    return (csv_df)

def get_poweriq(df, fr, fn):
    ''' A Module to get the serial_no from Power_IQ Ecxel Sheet check against Inventory and writting the poweriq colummns CSV'''

    print("Writting to CSV file\n")
    ## Opening a CSV file in write mode ##
    file1 = open('Final_Files/poweriq.csv', 'w', newline="")

    with file1:
        header = ["piq_id", "piq_description", "piq_contact", "piq_location", "piq_serial_number", "piq_location",
                  "piq_serial_number", "piq_manufacturer", "piq_ip_address", "piq_parent", "piq_caption", "piq_preferred_name", "piq_name"]
        writer = csv.DictWriter(file1, fieldnames=header)
        writer.writeheader()

        print("Getting Serial No, hang in there\n")
        fr.write(
            "***************POWERIQ  File Details******************************\n\n")
        fr.write("Getting Serial No, hang in there\n")
        serial = []
        nan = []
        pdu_data = {}
        ip = []
        name = []

        for i in range(len(df)):
            pdu_id = df["id"][i]
            pdu_decscription = df["description"][i]
            pdu_serial = df["serial_number"][i]
            pdu_model = df["model"][i]
            pdu_manufacturer = df["manufacturer"][i]
            pdu_ip = df["ip_address"][i]
            pdu_location = df["location"][i]
            pdu_contact = df["contact"][i]
            pdu_name = df["name"][i]
            pdu_caption = df["caption"][i]
            pdu_preferred_name = df["preferred_name"][i]
            pdu_type = df["type"][i]
            pdu_parent = df["parent"][i]

            pdu_data = {"piq_id": pdu_id, "piq_description": pdu_decscription, "piq_contact": pdu_contact, "piq_location": pdu_location, "piq_serial_number": pdu_serial,
                        "piq_manufacturer": pdu_manufacturer, "piq_ip_address": pdu_ip, "piq_parent": pdu_parent, "piq_caption": pdu_caption, "piq_preferred_name": pdu_preferred_name, "piq_name": pdu_name}

            # Creating an array of IP address
            ip.append(pdu_ip)

            ## Check to see if pdu vaules exists then verify it in SNIPE and fix it here only ##

            if (pd.isna(pdu_serial)):
                # nan.append(str(pdu_serial)+","+pdu_ip+","+pdu_model)
                # print(pdu_name)
                nan.append(pdu_ip)
                fn.write(pdu_ip)
                fn.write("\n")

            else:
                serial.append(pdu_serial)
                writer.writerow(pdu_data)
                # print(pdu_data)
                # Writting Values to CSV

        print("Serial no missing in PowerIQ ", len(nan), "\\n", nan)
        fr.write("\nSerial no missing in PowerIQ\n")
        fr.write(str(len(nan)))
        fr.write(json.dumps(nan))
        # print(len(nan))

    return (serial, ip, fr)

### --- Main_Function ---###

# Opening a file in write mode for reporting
fn = open("Report/Missing_Serial.txt", "w")
fr = open("Report/PowerIQ_Snipe.txt", "w")


# Get the columns from CSV
df = generate_coloumns()

# -- Getting PowerIQ
(serial_pq, ip_pq, fs,) = get_poweriq(df, fr, fn)
print(len(ip_pq))
pprint(ip_pq)

