def calculate_total(price,quantity):
    return price*quantity

def get_discounted_price(total,discount):
    discount_amount = total * discount / 100
    return total - discount_amount

num1=int(input("Enter price value:"))
num2=int(input("Enter quantity value:"))

total = calculate_total(num1, num2)
discount = float(input("Enter discount percentage: "))
final_amount = get_discounted_price(total, discount)

print("Total:", total)
print("Discount:", discount, "%")
print("Final Amount:", final_amount)