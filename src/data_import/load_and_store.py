from pathlib import Path
import os

import pandas as pd

DATA_FOLDER = Path("data")

ITEM_CSV_FILE = os.path.join(DATA_FOLDER, "item_data.csv")
RECEIPT_CSV_FILE = os.path.join(DATA_FOLDER, "receipt_data.csv")

def load_item_data():
    if os.path.exists(ITEM_CSV_FILE):
        return pd.read_csv(ITEM_CSV_FILE)
    else:    
        items = pd.DataFrame(columns=[
            "receipt_id",       # ID to connect a product with a reciept
            "product_string",   # product as named on the recipt
            "product",          # name of the product
            "category",         # category of the product
            "quantity",         # quantity as a multiplikator of the unit
            "unit",             # kg, g, piece
            "unit_price",       # price of one price_unit
            "price_unit",       # amount of unit that costs x (for example 100 g)
            "total_price",      # price paid for this product
            "tax_rate"          # tax rate
        ])
        return items

def save_item_data(item_data):
    item_data.to_csv(ITEM_CSV_FILE)

def load_receipt_data():
    if os.path.exists(RECEIPT_CSV_FILE):
        return pd.read_csv(RECEIPT_CSV_FILE)
    else:    
        receipts = pd.DataFrame(columns=[
            "receipt_id",       # ID to connect a product with a reciept
            "date_time",        # date and time of the purchase
            "store_brand",      # brand of the store like REWE or ALDI
            "store_plz",        # adress of the store
            "total_amount",     # total sum spend
            "payment_method",   # card/cash
            "currency"          # € etc.
        ])
        return receipts

def save_receipt_data(receipts_data):
    receipts_data.to_csv(RECEIPT_CSV_FILE)