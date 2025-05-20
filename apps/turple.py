#Print your favorite phone brand
x = ("samsung", "iphone", "tecno", "redmi")
print(x[0])  # Let's say samsung is your favorite

#Use negative indexing to print the 2nd last item
print(x[-2])  

#Update "iphone" to "itel"
x = ("samsung", "iphone", "tecno", "redmi")
x_list = list(x)
x_list[1] = "itel"
x = tuple(x_list)
print(x)

#Add "Huawei" to your tuple
x = x + ("Huawei",)
print(x)

#Loop through the tuple
for phone in x:
    print(phone)
    
 #Remove the first item
x = x[1:]
print(x)

#Using tuple() constructor to create cities in Uganda
cities = tuple(("Kampala", "Entebbe", "Jinja", "Gulu", "Mbale"))
print(cities)

#Unpack the tuple
a, b, c, d, e = cities
print(a, b, c, d, e)

#Range of indexes (2nd to 4th cities)
print(cities[1:4])  # Output: ('Entebbe', 'Jinja', 'Gulu')

#Join two tuples (first and second names)
first_names = ("Dorcus", "Mary", "Sarah")
second_names = ("Nandy", "Jane", "Hope")
full_names = first_names + second_names
print(full_names)

#Tuple of colors multiplied by 3
colors = ("red", "blue", "green")
colors_tripled = colors * 3
print(colors_tripled)

#Count how many times 8 appears in a tuple
numbers = (4, 8, 6, 8, 2, 8, 1)
count_8 = numbers.count(8)
print("8 appears", count_8, "times")








   
