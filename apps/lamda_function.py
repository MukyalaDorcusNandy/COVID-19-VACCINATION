# lamda function
# what is lamda function
# use it for small functions, we use it for lamda keyword

square =  lambda x: x * x


print(square(5))

# add multiple arguments

add = lambda a, b : a + b
print(add(10, 5))

#use lambda function to get squares of list nap[1,2,3,4,5]

nap = [1,2,3,4,5]
squares = list(map(lambda n: n**2, nap))
print(squares)