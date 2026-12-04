from datetime import datetime
import re

import pandas as pd

from import_pdfs import read_new_pdfs
from load_and_store import *

def update_data_frame():
    receipt_data_list = []
    
    for string in read_new_pdfs():
        dataframe_entry, receipt_id, start_line, end_line = extract_receipt_data(string)
        receipt_data_list.append(dataframe_entry)
        print("ReceiptID: ", receipt_id, "Start_line", start_line, "End_line", end_line)
        print(dataframe_entry)

    new_receipts_df = pd.DataFrame(receipt_data_list)
    old_receipts_df = load_receipt_data()
    combined_receipts_df = pd.concat([new_receipts_df, old_receipts_df])
    save_receipt_date(combined_receipts_df)

def extract_receipt_data(ebon_string):
    receipt_id = ""
    store_brand = ""
    store_plz = 0
    total_amount = 0
    payment_method = ""
    currency = ""
    date = ""
    time = ""

    start_line = 0
    end_line = 0
    current_line = 0
    for line in ebon_string.splitlines():
        match line.split():
            case[id] if re.fullmatch(r"[a-z0-9]{8}-[a-z0-9]{4}-[a-z0-9]{4}-[a-z0-9]{4}-[a-z0-9]{12}", id):
                receipt_id = id
            case ['REWE'] | ['REWE', _, _, _]:
                store_brand = 'REWE'
            case [plz, _] if re.fullmatch(r"\d{5}", plz):
                store_plz = plz
            case ['SUMME', in_currency, sum]:
                total_amount = sum
                currency = in_currency
                end_line = current_line - 2
            case ['EUR']:
                start_line = current_line + 1
            case [buy_date, buy_time, _] if re.fullmatch(r"\d{2}.\d{2}.\d{4}", buy_date) and re.fullmatch(r"\d{2}:\d{2}", buy_time):
                date = buy_date
                time = buy_time
            case ['Kartenzahlung']:
                payment_method = "card"

        current_line += 1
    date_and_time = date + " " + time
    print("DATETIME: ", date_and_time)
    date_time = datetime.strptime(date_and_time, "%d.%m.%Y %H:%M")

    dataframe_entry = {}
    dataframe_entry["receipt_id"] = receipt_id
    dataframe_entry["date_time"] = date_time
    dataframe_entry["store_brand"] = store_brand
    dataframe_entry["store_plz"] = store_plz
    dataframe_entry["total_amount"] = total_amount
    dataframe_entry["payment_method"] = payment_method
    dataframe_entry["currency"] = currency

    return dataframe_entry, receipt_id, start_line, end_line