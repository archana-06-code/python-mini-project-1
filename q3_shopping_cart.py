# PART A:
# Problem in this function:
#
# def add_item(item, cart=[]):
#     cart.append(item)
#     return cart
#
# OUTPUT:
# print(add_item("apple")) → ['apple']
# print(add_item("banana")) → ['apple', 'banana']
# print(add_item("milk", cart=["bread"])) → ['bread', 'milk']
# print(add_item("eggs")) → ['apple', 'banana', 'eggs']
#
# WHY THIS HAPPENS:
# The default list cart=[] is created ONCE when function is defined.
# So every call without cart uses the SAME list in memory.
# That is why previous values "stick".
#PART B
def add_item(item, cart=None):
    if cart is None:
        cart = []   # new list every time
    cart.append(item)
    return cart
#PART C
def create_cart(owner, discount=0):
    return {
        "owner": owner,
        "items": [],
        "discount": discount
    }


def add_to_cart(cart, name, price, qty=1):
    cart["items"].append({
        "name": name,
        "price": price,
        "qty": qty
    })


def update_price(price_tuple, new_price):
    # Tuples are immutable → cannot change values
    try:
        price_tuple[0] = new_price
    except TypeError as e:
        print("Error:", e)
        print("Tuples are immutable, so they cannot be modified.")


def calculate_total(cart):
    total = 0

    for item in cart["items"]:
        total += item["price"] * item["qty"]

    discount_amount = (cart["discount"] / 100) * total
    return total - discount_amount
# Create two independent carts
cart1 = create_cart("Alice", 10)
cart2 = create_cart("Bob", 5)

# Add items to cart1
add_to_cart(cart1, "Apple", 50, 2)
add_to_cart(cart1, "Milk", 30, 1)

# Add items to cart2
add_to_cart(cart2, "Bread", 40, 3)

# Show totals
print("Cart 1 Total:", calculate_total(cart1))
print("Cart 2 Total:", calculate_total(cart2))

# Prove independence
print("\nCart 1 Items:", cart1["items"])
print("Cart 2 Items:", cart2["items"])

# Tuple test
price_tuple = (100,)
update_price(price_tuple, 200)
#PART D
"""
1. Why is discount=0 safe but cart=[] dangerous?

- discount=0 → integer (immutable) → new value created each call
- cart=[] → list (mutable) → SAME object reused across calls → bug

------------------------------------------------------------

2. Difference between rebinding and mutating:

- Rebinding: assigning a new object (cart = [])
- Mutating: changing existing object (cart.append())

------------------------------------------------------------

3. Mutable types:
- list → mutable
- dict → mutable
- set → mutable

Immutable:
- tuple → immutable
- str → immutable
- int → immutable

------------------------------------------------------------

4. Passing list into function:

Yes, changes reflect outside because list is passed by reference
(object reference is shared), so mutation affects original list.
"""
input("\nPress Enter to exit...")
