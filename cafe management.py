menu={
    "pizza": 50,
    "pasta": 40,
    "burger": 40,
    "salad": 60,
    "coffee": 50
}

print("Swagataam O!O")
print("pizza: 50\npasta: 40\nburger : 40\nsalad: 60\ncoffee: 50")

order_total=0

item_1 = input("enter the name of item you want to order=")
if item_1 in menu:
    order_total +=menu[item_1]
    print(f"your item {item_1} has been added to your order")
else:
    print(f"ordered item{item_1} is not available")

another_order = input("do you want to add another item?  (yes/no)")
if another_order == "yes":
    item_2 = input("enter the name of second item = ")
    if item_2  in menu:
        order_total +=menu[item_2]
        print(f"item {item_2} has been added to order")
    else:
        print("ordered item {item_2} is not avalable!")

print(f"the total amount to pay for the items is ", order_total)
print("Thanks for visiting O!O")