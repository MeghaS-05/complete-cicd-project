def calculate_total(price:float, quantity:int) -> float:
    if price < 0:
        raise ValueError("Price cannot be negative")
    if quantity < 0:
        raise ValueError("Quantity cannot be negative")
    return price * quantity

def apply_discount(total:float, discount_percentage:float) -> float:
    if total < 0:
        raise ValueError("Total cannot be negative")
    if not 0<=discount_percentage<=100:
        raise ValueError("Discount must be between 0 and 100")
    discount = total*discount_percentage/100
    return round(total-discount,2)

def create_task(title: str, description:str="") -> dict:
    if not title.strip():
        raise ValueError("Task title cannot be empty")
    return{
        "title":title,
        "description":description,
        "completed": False
    }

