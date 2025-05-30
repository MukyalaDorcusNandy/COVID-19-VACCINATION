
from multipledispatch import dispatch

@dispatch(int, int)
def multiply(x,y):
    print('result = ', x*y)
    
@dispatch(int, int, int) 
def multiply(x,y,z):
    print('result = ', x*y*z)
    
multiply(2,3)
multiply(4,4,4)