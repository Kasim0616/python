unread_messages = 0
age = 25
cart_total = 45
tickets_left = 8

read_messages = unread_messages > 0
print(f"Has unread messages (more than 0): {read_messages}")

old_enough = age >= 25
print(f"Old enough to rent a car (25 or older):{old_enough}")

minimum = cart_total < 50
print(f"Under the $50 free-shipping minimum:{minimum}")

remaining = tickets_left <= 0
print(f"Sold out (0 or fewer tickets left):{read_messages}")