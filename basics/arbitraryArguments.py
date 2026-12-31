# *args = allows you to pass multiple non-key arguments
#         *args allows a function to accept an arbitrary (unknown or variable) number of positional arguments.
# **kwargs = allows you to pass multiple keyword-arguments
            # *unpacking operator
#           1. positional 2. default 3. keyword 4. ARBITRARY

def add(a,b,c):
    return a + b + c

print(add(1,2,3))   #to pass unknown number of arguments what do we gotta do ?



# ----- *ARGS Example 1 -----

def add(*nums):     #The * tells Python:
                    # "Whatever number of positional arguments the user passes,
                    #  collect all of them into one tuple called nums."
   total = 0
   for num in nums:   #nums is a tuple, not a list!
       total += num
   return total

print(add(1, 2, 3, 4))   #add any amount of arguments here

# ----- *ARGS Example 2 -----

def display_name(*args):
   print(f"Hello", end=" ")
   for arg in args:
       print(arg, end=" ")
    

display_name("Dr.", "Spongebob", "Harold", "Squarepants", "III")

# ----- **KWARGS -----
def print_address(**kwargs):        #The double asterisk tells Python:
                                    # "Collect all the keyword arguments passed to this function into a dictionary called kwargs."
    for key, value in kwargs.items():
        print(f"{key} : {value}")

print_address(street="123 Fake St.",
              pobox="P.O Box 777",
              city="Detroit",
              state="MI",
              zip="54321")

# ----- EXERCISE -----
def shipping_label(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print()

    if "apt" in kwargs:
        print(f"{kwargs.get('street')} {kwargs.get('apt')}")
    elif "pobox" in kwargs:
        print(f"{kwargs.get('street')}")
        print(f"{kwargs.get('pobox')}")
    else:
        print(f"{kwargs.get('street')}")

    print(f"{kwargs.get('city')}, {kwargs.get('state')} {kwargs.get('zip')}")

shipping_label("Dr.", "Spongebob", "Squarepants",
               street="123 Fake St.",
               pobox="PO box #1001",
               city="Detroit",
               state="MI",
               zip="54321")