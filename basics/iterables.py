# Iterables = An object/collection that can return its elements one at a time,
#                    allowing it to be iterated over in a loop

my_list = [1, 2, 3, 4, 5]
my_tuple = (1, 2, 3, 4, 5)
my_set = {"apple", "orange", "banana", "coconut"}
my_name = "Bro Code"
my_dictionary = {'A': 1, 'B': 2, 'C': 3}


# LIST--------------
for item in my_list:        #iterating a list
    print(item, end=" ")
print()

for item in reversed(my_list):   #iterating in reverse
    print(item, end=" ")
print()


# TUPLE---------------
for tup in my_tuple:
    print(tup, end=" ")
print()

# SET---------------
for fruit in my_set:
    print(fruit,end=" ")
print()                          #sets cant be reversed

# STRING----------------
for character in my_name:
    print(character, end=" ")
print()

# DICTIONARIES-------------
for key in my_dictionary:
    print(key)

for value in my_dictionary.values():
    print(value)

for key, value in my_dictionary.items():
    print(f"{key} :- {value}")