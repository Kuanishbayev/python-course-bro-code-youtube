# *args & **kwargs

# def add(*nums):
#     total=0
#     for num in nums:
#         total += num
#     print(total)

# add(1)


# def display_name(*args):
#     for arg in args:
#         print(arg, end=" ")


# display_name("Dr.", "Spongebob", "Harold", "Squarepants", "III")


# def print_adress(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key.capitalize()}: {value}")


# print_adress(street="123 Fake St.",
#              apt="100",
#              city="Detroit",
#              state="MI",
#              zip=54321)


def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print()
    for value in kwargs.values():
        print(value, end=" ")

shipping_label("Dr.", "Spongebob", "Squarepants",
                street="123 Fake St.",
                city="Detroit",
                state="MI",
                zip="54321")