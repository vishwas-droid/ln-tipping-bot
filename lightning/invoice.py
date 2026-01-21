import time
from bolt11 import Bolt11, Tag

def create_invoice(amount_sat, memo):
    invoice = Bolt11(
        currency="tb",
        amount_msat=amount_sat * 1000,
        date=int(time.time()),
        tags=[Tag("d", memo)]
    )
    return invoice

def invoice_to_string(invoice):
    return str(invoice)

def read_invoice(invoice):
    desc = None
    for tag in invoice.tags:
        if tag.char == "d":
            desc = tag.data
    return {
        "amount_sat": invoice.amount_msat // 1000,
        "description": desc,
        "timestamp": invoice.date
    }

