def totalcalc(bill_amount, tip_perc=10):
    total = bill_amount + (0.01 * tip_perc)
    total = round(total, 2)
    print(f"Please pay ${total}")

totalcalc(150)