def room_area(length,width):
    area = length * width
    return area

total1 = room_area(12,10)
print(f"The room is {total1} are feet!")


def add_tax(price):
    tax = price * 1.08
    return tax

total2 = add_tax(50)  # Gives back 54.0 and saves it in total
print(f"With tax, that comes to ${total2:2f}.")



def full_name(first,last):
    joined = first + last
    return joined

total3 = full_name("kasim","nihal")
print(f"Welcome{total3}!")


