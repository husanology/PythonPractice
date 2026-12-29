
#   List  = [] ordered and changeable. Duplicates OK
#   Set   = {} unordered and immutable, but Add/Remove OK. NO duplicates
#   Tuple = () ordered and unchangeable. Duplicates OK. FASTER

fruits = ["apple", "orange", "banana", "coconut"]
print(len(fruits))

print(fruits[0])

for fruit in fruits:
    print(fruit)

print("pineapple" in fruits)

fruits.append("pineapple")
fruits.remove("apple")
print(fruits)

fruits.sort() # alphabetical order
fruits.reverse()

print(fruits.index("coconut"))
print(fruits.count("orange"))

fruits.clear()
