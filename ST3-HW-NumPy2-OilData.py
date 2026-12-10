#Import module
import numpy as np

# This array documents the last 5 days of oil production (in thousands of barrels)
# for each of Victorino Exploration & Production's four oil wells.

productionArray = np.array([
    [150.68, 207.99, 107.88, 58.99, 60.59],
    [20.89, 98.99, 258.62, 19.76, 101.59],
    [70.66, 190.10, 134.54, 200.14, 15.59],
    [10.52, 201.59, 140.55, 13.99, 45.98]
])

# Step 1: Print the total oil production across all wells.
print("----------------------------------------------- STEP ONE -----------------------------------------------")

total_oil_production = productionArray.sum()
print(f'The total production across all wells is : {total_oil_production}')

print()

# Step 2: What was the smallest and largest daily production amount recorded? Print them.
print("----------------------------------------------- STEP TWO -----------------------------------------------")

smallest = productionArray.min()
largest  =productionArray.max()
print(f'Smallest daily production: {smallest}')
print(f'Largest daily production: {largest}')


print()

# Step 3: Print an array containing only the production amounts that are greater than or equal to 100.
print("----------------------------------------------- STEP THREE -----------------------------------------------")

Large_production = productionArray[productionArray>= 100]
print (Large_production)

print()

# Step 4: Print the total production for each oil well.
print("----------------------------------------------- STEP FOUR -----------------------------------------------")



print()

# Step 5: Victorino E&P pays transportation costs equal to 2% of production. Using productionArray, create a new 
#    array containing the transportation cost for each production value. Print the array and the total cost.
print("----------------------------------------------- STEP FIVE -----------------------------------------------")





print()

# Step 6: Using your transport cost array and productionArray, calculate the net production remaining after 
#             transportation costs. Store the result in a new array and print it.
print("----------------------------------------------- STEP SIX -----------------------------------------------")





print()

# Step 7: Print the production data (ie. the rows) only for the second and fourth oil well.
print("----------------------------------------------- STEP SEVEN -----------------------------------------------")



print()

# Step 8: Victorino E&P has brought a fifth oil well online whose production data is stored in the array newWell. 
#             Add the new well to the original array. Print the updated productionArray.
print("----------------------------------------------- STEP EIGHT -----------------------------------------------")
newWell = np.array([17.89, 13.59, 107.89, 176.88, 56.78])




print()

# Step 9: Oil Well #3 had a sensor error and recorded its fourth day's production (200.14) incorrectly. 
#             The amount should have been 20.14. Update the array to correct this error.
#             Print the array before and after the update to see the change.
print("----------------------------------------------- STEP NINE -----------------------------------------------")






print()