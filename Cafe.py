# ==========================================
# ☕ CAFE ORDERING SYSTEM (OOP Exercise)
# ==========================================

# --- STEP 1: CREATE THE COFFEE CLASS ---
class Coffee:
    def __init__(self, name, description, base_price):
        self.name = name
        self.description = description
        self.base_price = base_price

    def __str__(self):
        return f"{self.name:<12} - {self.description:<40} - ${self.base_price:.2f}"


# --- STEP 2: CREATE THE ORDER CLASS ---
class Order:
    def __init__(self, coffee, size):
        self.coffee = coffee
        self.size = size
        self.price = self.calculate_price()

    def calculate_price(self):
        extra_costs = {"Small": 0.00, "Medium": 0.50, "Large": 1.00}
        return self.coffee.base_price + extra_costs.get(self.size, 0)

    def __str__(self):
        return f"{self.size} {self.coffee.name} - ${self.price:.2f}"


# --- STEP 3: CREATE THE CAFE CLASS ---
class Cafe:
    def __init__(self, name, tax_rate=0.08):
        self.name = name
        self.menu = []        
        self.orders = []    
        self.tax_rate = tax_rate

    def add_to_menu(self, coffee):
        self.menu.append(coffee)

    def display_menu(self):
        print(f"\n=== {self.name.upper()} MENU ===")
        for i, coffee in enumerate(self.menu, start=1):
            print(f"{i}. {coffee}")

    def display_sizes(self):
        print("\nSizes available:")
        print("1. Small  (+$0.00)\n2. Medium (+$0.50)\n3. Large  (+$1.00)")

    def add_order(self, coffee, size):
        new_order = Order(coffee, size)
        self.orders.append(new_order)
        print(f"\n✅ Added: {new_order}")

    def calculate_subtotal(self):
        return sum(order.price for order in self.orders)

    def print_bill(self, tip_percent):
        subtotal = self.calculate_subtotal()
        tax = subtotal * self.tax_rate
        tip = subtotal * (tip_percent / 100)
        total = subtotal + tax + tip

        print("\n" + "="*42)
        print(f"{self.name.center(42)}")
        print("="*42)
        for order in self.orders:
            print(f" {order.size} {order.coffee.name:<20} ${order.price:>6.2f}")
        print("-" * 42)
        print(f"{'Subtotal:':<30} ${subtotal:>6.2f}")
        print(f"{'Tax (8%):':<30} ${tax:>6.2f}")
        print(f"{'Tip:':<30} ${tip:>6.2f}")
        print("="*42)
        print(f"{'TOTAL:':<30} ${total:>6.2f}")
        print("="*42)


# --- STEP 4: SETUP THE MENU DATA ---
cafe = Cafe("Sunny Bean Café")

cafe.add_to_menu(Coffee("Espresso",   "Strong and bold shot of coffee",           2.50))
cafe.add_to_menu(Coffee("Americano",  "Espresso diluted with hot water",          3.00))
cafe.add_to_menu(Coffee("Cappuccino", "Equal parts espresso, foam, and milk",     3.75))
cafe.add_to_menu(Coffee("Latte",      "Creamy espresso with lots of steamed milk", 3.50))
cafe.add_to_menu(Coffee("Mocha",      "Espresso with chocolate and steamed milk", 4.25))
cafe.add_to_menu(Coffee("Cold Brew",  "Slow-steeped coffee served cold",          4.00))


# --- STEP 5: INTERACTIVE MENU (WHILE LOOP) ---
SIZES = ["Small", "Medium", "Large"]

print(f"\nWelcome to {cafe.name}! ☕")

while True:
    print("\n" + "="*40)
    print("What would you like to do?")
    print("1. View menu and order a drink")
    print("2. View current order")
    print("3. Checkout and pay")
    print("="*40)

    choice = input("Enter your choice (1/2/3): ").strip()

    if choice == "1":
        cafe.display_menu()
        drink_input = input("\nEnter the number of the drink (0 to cancel): ").strip()
        
        if drink_input == "0" or not drink_input.isdigit():
            continue

        drink_index = int(drink_input) - 1
        if 0 <= drink_index < len(cafe.menu):
            selected_coffee = cafe.menu[drink_index]
            
            cafe.display_sizes()
            size_input = input("Enter the number of the size: ").strip()
            
            if size_input.isdigit():
                size_index = int(size_input) - 1
                if 0 <= size_index < len(SIZES):
                    cafe.add_order(selected_coffee, SIZES[size_index])
        else:
            print(" Invalid selection!")

    elif choice == "2":
        if not cafe.orders:
            print("\n🛒 Your order is empty.")
        else:
            print("\n--- Your Current Order ---")
            for i, order in enumerate(cafe.orders, start=1):
                print(f"  {i}. {order}")
            print(f"  Subtotal so far: ${cafe.calculate_subtotal():.2f}")

    elif choice == "3":
        if not cafe.orders:
            print("\n Nothing to checkout!")
            continue

        print("\nHow much would you like to tip?")
        print("1. 10%    2. 15%    3. 20%    4. No tip")
        tip_choice = input("Enter choice (1/2/3/4): ").strip()
        
        tip_map = {"1": 10, "2": 15, "3": 20, "4": 0}
        percent = tip_map.get(tip_choice, 0)

        cafe.print_bill(percent)
        print("\nThank you for visiting! Have a great day! \n")
        break
    else:
        print(" Invalid choice.")