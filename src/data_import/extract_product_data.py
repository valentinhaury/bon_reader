import re

PRODUCT_PATTERN = re.compile(
    r"^(?P<name>.+?)\s+"
    r"(?P<price>\d+,\d{2})\s+"
    r"(?P<tax>[A-Z])$"
)

QUANTITY_PATTERN = re.compile(
    r"^(?P<quantity>\d+,\d+)\s*"
    r"(?P<unit>kg|g|l|ml)\s*x\s*"
    r"(?P<unit_price>\d+,\d{2})\s*"
    r"EUR/(?P<price_unit>kg|g|l|ml)$",
    re.IGNORECASE
)

DISCOUNT_PATTERN = re.compile(
    r"^(?P<name>.+?)\s+"
    r"(?P<discount>\d+,\d{2})\s+"
    r"(?P<tax>[A-Z])$"
)