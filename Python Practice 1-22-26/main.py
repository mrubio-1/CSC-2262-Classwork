"""
1. Print Welcome
name = input("Enter your name: ")
print('Welcome to Python:', name)

2. Print List length and type
list1 = ["X", "Y", "Z"]
list2 = [1, 5, 7, 9, 3]
list3 = [True, False, False]
print(len(list1))
print(type(list2))
print(type(list3))

3. Tuple
numbers = (10, 20, 30, 40, 50)
# Print the tuple
print("Tuple:", numbers)
# Access elements
print("First element:", numbers[0])
print("Last element:", numbers[-1])
# Length of tuple
print("Length:", len(numbers))
# Loop through tuple
print("Elements in the tuple:")
for num in numbers:
  print(num)

4. numpy array'
import numpy as np
arr = np.array([1, 2, 3, 4, 5])
print(arr)

arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr)

numbers = np.array([10, 20, 30, 40, 50])
# Display the array
print("Array:", numbers)
# Basic operations
print("Sum:", np.sum(numbers))
print("Mean:", np.mean(numbers))
print("Maximum:", np.max(numbers))
print("Minimum:", np.min(numbers))
# Multiply each element by 2
double_numbers = numbers * 2
print("Array after multiplying by 2:", double_numbers)

def sum_and_average(arr):
 total = np.sum(arr)
 average = np.mean(arr)
 return total, average
# Main program
numbers = np.array([10, 20, 30, 40, 50])
s, avg = sum_and_average(numbers)
print("Array:", numbers)
print("Sum:", s)
print("Average:", avg)

5: Make plus sign
import numpy as np
grid = np.zeros((5, 5))
grid[2, :] = 1
grid[:, 2] = 1
print(grid)

6. Number Guessing Game
import random
def guess_game():
  number = random.randint(1, 10)
  guess = int(input("Guess a number (1–10): "))
  if guess == number:
        print("Correct!")
  else:
      print("Wrong! The number was", number)

guess_game()

7. Plotting Lines
import matplotlib.pyplot as plt
import numpy as np
xpoints = np.array([1,8])
ypoints = np.array([3,10])
plt.plot(xpoints, ypoints)
plt.show()
xpoints = np.array([1, 2, 6, 8])
ypoints = np.array([3, 8, 1, 10])
plt.plot(xpoints, ypoints)
plt.show()
"""