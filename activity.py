import numpy as num
import copy

array = num.array([0,1,2,3,4,5,6,7,8,9])
odd = copy.copy(array)

for x in odd:
    if x%2 != 0:
        odd[x] = -1


print("Origional one-dimensional array:", array)
print("Odd numbers replaced with -1:", odd)

sum=0
for y in array:
    sum+=y

print("Sum of all elements in the original array:", sum)
       
array2 = array.reshape(2,5)
print("Two dimensional array:",array2)

