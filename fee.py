def calcualte_fee(kind, quantity):
    if kind == "standard":
    return quantity * 100
    elif kind == "priority":
       return quantity * 150