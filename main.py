from topping import Topping
from dough import Dough
from pizza import Pizza

# Tạo dough
dough = Dough("Wholegrain", "Crispy", 200)

# Tạo pizza
pizza = Pizza("Margarita", dough, 3)

# Tạo topping
cheese = Topping("Cheese", 50)
tomato = Topping("Tomato", 30)
meat = Topping("Meat", 70)

# Thêm topping vào pizza
pizza.add_topping(cheese)
pizza.add_topping(tomato)
pizza.add_topping(meat)

print("Toppings: ",pizza.get_toppings())
print("Total weight: ", pizza.calculate_total_weight())

# Thử thêm topping vượt capacity
try:
    pizza.add_topping(Topping("Olives: ", 20))
except ValueError as e:
    print("Error: ", e)