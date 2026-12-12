# ---Type Conversion / Casting

age = input("Enter your age: ")
print(age) 

# print(age + 1) # now this will give us error because 'age' variable will be treated as string and when we will add one to it, it will give us error so to resolve this when we have to perform these type of operation we will ahve tp define its type first (for eg. int(age), float(age), etc. like that)

new_age = int(age) + 1
print(new_age)
print(float(new_age))
print(bool(new_age))
print(str(new_age))