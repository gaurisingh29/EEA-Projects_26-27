import numpy as np
x=np.array([0,1,2,3,4])
print(2*x) 
print (3-x)

d=2
print (np.maximum(d-x,0))
print(np.ones(5))
print(np.ones(len(x)))


a=np.array([1,2,35,5])
b=np.array([1,2,3,4])
c=np.ones(len(b))
A=np.column_stack((a,b,c)) #inner braces make it a tuple
print(A)
print("the arrays are printed vertically")
print (A.shape)

A=np.array([[1,3],[4,23], [5,10]])
print(A)
print(A.T)
print (A.T@A) #matrix multiply

def ex():
    #a function can return multiple values
    return 10,20, 30 
a,b,c=ex() #assigned to separate variables
arr=ex()
print(a) # prints 10
print(arr[2]) #prints 30

