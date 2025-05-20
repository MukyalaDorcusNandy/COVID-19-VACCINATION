#Create a list with 5 names and print the 2nd item
names =["Alice", "Bob", "Charlie", "David", "Eve"]
print(names[1])

#change the value of the first item
names[0] = "Anna"
print(names)

#adding a sixth item to list
names.append("Faith")
print(names)

#adding Bathel as the 3rd item
names.insert(2,"Bathel")
print(names)

#remove forthitem 
del names[3]
print(names)

#negative indexing to print the last item
print(names[-1])

# New list with 7 items; print 3rd, 4th, and 5th
fruits = ["Apple", "Mango", "Banana", "Orange", "Pineapple", "Grapes", "Papaya"]
print(fruits[2:5])  
