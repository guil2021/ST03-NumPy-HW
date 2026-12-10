#import module
import numpy as np

# Step 1: Create & display a 5x4 array of all 3s
print("----------------------------------------------- STEP ONE -----------------------------------------------")

arr1 = np.full((5,4),3)
print (arr1)
print()


# Step 2: Create & display a 1D array with a range from 0 to 95 (inclusive) where each number increases by 5
print("----------------------------------------------- STEP TWO -----------------------------------------------")

arr2 = np.arange(0,100,5)
print(arr2)

print()


# Step 3: Change the layout of the above array to be 5x4, store it in a new array & display
print("----------------------------------------------- STEP THREE -----------------------------------------------")
arr3 = arr2.reshape(5,4)
print(arr3)

print()


# Step 4: Multiply every element of the above array by 4 and store the new values in a different array & display
print("----------------------------------------------- STEP FOUR -----------------------------------------------")

arr4 =arr3 * 4
print(arr4)
print()


# Step 5: Multiply your array from step one by your array from step 2 and display
print("----------------------------------------------- STEP FIVE -----------------------------------------------")

#arr5 = arr1 * arr2
#print(arr5)

# This errored out... why? Display the error message below, as well as a more detailed explanation.
print ('Error message: ')
print('arr5 = arr1 * arr2'  \
        ' ValueError: operands could not be broadcast together with shapes (5,4) (20,) ')
print()

print('Reason: The error occurred because `arr1` has a shape of (5,4), while `arr2` has a shape of (20,). ')
print('NumPy uses a process called broadcasting, which compares the dimensions of two arrays from right to left')
print('to determine if they are compatible for an operation. ')
print('Since 4 and 20 are not equal and neither is 1, NumPy cannot broadcast the arrays together, so it raises a `ValueError`.')

print()


# Step 6: Comment out your code from Step 5. Multiply your array from step 1 by your array from step 3 & display
print("----------------------------------------------- STEP SIX -----------------------------------------------")
arr6 = arr1 * arr3
print(arr6)

print()


# This worked! Why? Explain why this worked even though the arrays originated from different shapes.
print('Why this worked: ')
print('In Step 3, arr2 was reshaped into arr3 with shape (5,4), the exact same shape as arr1.')
print('Even though arr2 and arr3 came from the same original 1D data, arr3 itself is a (5,4) array, matching')
print('arr1 (5,4) exactly. Since the shapes are identical, NumPy multiplies them element by element directly;')
print('no broadcasting is even needed because nothing has to be stretched to match.')

print()
