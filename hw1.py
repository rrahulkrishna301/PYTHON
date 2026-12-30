import random

rice_price = 45
sugar_price = 40
oil_price = 130
rice_qty = 3
sugar_qty = 2.5
oil_qty = 1.8


rice_total = rice_price * rice_qty
sugar_total = sugar_price * sugar_qty
oil_total = oil_price * oil_qty
total_bill = rice_total + sugar_total + oil_total



print(f"Rice ({rice_qty} kg x ₹{rice_price}): ₹{rice_total}")
print(f"Sugar ({sugar_qty} kg x ₹{sugar_price}): ₹{sugar_total}")
print(f"Oil ({oil_qty} kg x ₹{oil_price}): ₹{oil_total}")
print(f"Total Bill (float): ₹{total_bill}")

total_bill_int = int(total_bill)
total_bill_str = str(total_bill)

print(f"Total Bill (int): ₹{total_bill_int} | Data type: {type(total_bill_int)}")
print(f"Total Bill (str): ₹{total_bill_str} | Data type: {type(total_bill_str)}")


delivery_charge = random.randint(5, 10)
final_bill = total_bill + delivery_charge
print(f"Delivery Charge: ₹{delivery_charge}")
print(f"Final Bill (including delivery): ₹{final_bill}")