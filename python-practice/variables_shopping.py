price = 8.75
quantity = 4
discount = 5
paid = 40

total = price * quantity
after_discount = total - discount
change = paid - after_discount

print(f"Total: {total}")
print(f"After discount: {after_discount}")
print(f"Change: {change}")

print(type(change))
