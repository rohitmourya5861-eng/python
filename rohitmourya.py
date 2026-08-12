"""name= "rohit"
age  =21
print(name,""+str(age))
#replace
new ="rohit is a good boy"
print(new.replace("good","bad"))"""
#rohit mourya project1
menu = {
    'pizza': 60,
    'burger': 50,
    'pasta': 60,
    'coffee': 100,
    'chaat': 40,
    'chicken': 50
}

print("Welcome to our Restaurant")

print("\nMenu:")
for item in menu:
    print(item, ":", menu[item])

order_total = 0

item_1 = input("\nEnter the item you want to order: ")

if item_1 in menu:
    order_total += menu[item_1]
    print(f"{item_1} has been added to your order")
else:
    print(f"{item_1} is not available")

another_order = input("Do you want another item? (yes/no): ")

if another_order == "yes":
    item_2 = input("Enter second item: ")

    if item_2 in menu:
        order_total += menu[item_2]
        print(f"{item_2} has been added to your order")
    else:
        print(f"{item_2} is not available")

print("Total amount to pay =", order_total)