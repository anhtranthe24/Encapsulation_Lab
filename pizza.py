class Pizza:
    def __init__(self, name, dough, toppings_capacity):
        self.__name = name
        self.__dough = dough
        self.__toppings_capacity = toppings_capacity
        self.__topping = {}         # { Topping_type: weight}

    #Getter & Setter cho name
    def get_name(self):
        return self.__name
    
    def set_name(self, name):
        self.__name = name

    # Getter & Setter cho dough
    def get_dough(self):
        return self.__dough
    
    def set_dough(self, dough):
        self.__dough = dough
    
    # Getter & Setter cho toppings_capacity
    def get_topping_capacity(self):
        return self.__toppings_capacity
    
    def set_topping_capacity(self, toppings_capacity):
        self.__toppings_capacity = toppings_capacity

    # Getter cho toppings
    def add_topping(self, topping):
        return self.__toppings
    
    # Add topping
    def add_topping(self, topping):
        topping_type = topping.get_topping_type()
        weight = topping.get_weight()

        if topping_type in self.__toppings:
            self.__toppings[topping_type] += weight
        else:
            if len(self.__toppings) >= self.__toppings_capacity:
                raise ValueError("Not enough space for another topping")
            self.__toppings[topping_type] = weight

    # Total weight = dough + toppings
    def calculate_total_weight(self):
        return self.__dough.get_weight() + sum(self.__topping.values())
    
    