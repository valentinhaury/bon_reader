from datetime import datetime
import re

import pandas as pd

from import_pdfs import read_new_pdfs
from load_and_store import *

def update_data_frame():
    receipt_data_list = []
    product_data_list = []
    
    for string in read_new_pdfs():
        dataframe_entry, receipt_id, start_line, end_line = extract_receipt_data(string)
        receipt_data_list.append(dataframe_entry)
        print("ReceiptID: ", receipt_id, "Start_line", start_line, "End_line", end_line)
        print(dataframe_entry)
        product_data_list.extend(extract_product_data(string, start_line, end_line, receipt_id))

    new_receipts_df = pd.DataFrame(receipt_data_list)
    old_receipts_df = load_receipt_data()
    combined_receipts_df = pd.concat([new_receipts_df, old_receipts_df])
    save_receipt_data(combined_receipts_df)

    new_products_df = pd.DataFrame(product_data_list)
    old_products_df = load_item_data()
    combined_products_df = pd.concat([new_products_df, old_products_df])
    save_item_data(combined_products_df)

def extract_product_data(ebon_string, start_line, end_line, receipt_id):
    product_data_list = []
    current_line = 0
    interested_lines = ebon_string.splitlines()[start_line:end_line + 1]
    for line in interested_lines:
        match line.split():
            case [quantity, unit, product_string, unit_price, price_unit, total_price, tax_rate]:
                product_data_entry = {}
                product_data_entry["receipt_id"] = receipt_id
                product_data_entry["product_string"] = product_string
                product_data_entry["quantity"] = quantity
                product_data_entry["unit"] = unit
                product_data_entry["unit_price"] = unit_price
                product_data_entry["price_unit"] = price_unit
                product_data_entry["total_price"] = total_price
                product_data_entry["tax_rate"] = tax_rate
                product_data_list.append(product_data_entry)
        current_line += 1

    return product_data_list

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

    # TODO : detect different receipt formats and change the approach accordingly. Currently only REWE receipts are supported.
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

update_data_frame()