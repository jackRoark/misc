# Define the UPC here
upc = "20082901033121"

if len(upc) == 11:
    upc12 = "0" + upc
elif len(upc) == 10:
    upc12 = "00" + upc
elif len(upc) == 9:
    upc12 = "000" + upc
else:
    # Equivalent to ColdFusion Right(upc, 12)
    upc12 = upc[-12:]

print(upc12)