#. Copy a list of countries
countries = ["Uganda", "Kenya", "Tanzania", "Rwanda"]
countries_copy = countries.copy()
print(countries_copy)

#Loop through the list of countries
for country in countries:
  print(country)
  
  #for country in countries
  animals = ["Zebra", "Elephant", "Giraffe", "Antelope", "Dog", "Cat"]
animals.sort()
print("Ascending:", animals)

animals.sort(reverse=True)
print("Descending:", animals)

#Output animal names with letter 'a'
for animal in animals:
        if 'a' in animal.lower():
         print(animal)

 #Join two lists of first and second names:
first_names = ["Dorcus", "Mary", "Sarah"]
second_names = ["Nandy", "Jane", "Hope"]
full_names = first_names + second_names
print(full_names)




