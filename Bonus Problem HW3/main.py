"""
Bonus Problem HW 3 for CSC 2262
By Marcoantoni Rubio-Gonzalez on 2/13/2026
This program has a function called exapprox that calculates the nth-degree Taylor Series approximation
of e^x centered at 0 and uses that function to construct a graph of the 3rd through 12th degree
polynomial approximations of e^x between x=-3 and 10.
"""

import numpy as np
import matplotlib.pyplot as plt
#The math library is imported to calculate factorials
import math

#Function has two parameters x (a 1D numpy array of x values) and n (the degree of the polynomial)
# It calculates the nth-degree Taylor Series approximation  of e^x centered at 0 and returns that approximation
def exapprox (x,n):
    #Creates an empty array and fills it with the coefficients based on the degree
    coe = np.empty(n+1)
    for i in range(n+1):
        coe[i] = 1 / math.factorial(i)

    #Creates an array with the same length as x and fills it with the highest degree coefficient
    approx = np.full_like(x, coe[n])

    #Traverse the array backwards for nested multiplication
    for j in reversed(range(n)):
            approx = (approx * x) + coe[j]

    return approx

#Setting the size of the figure and plotting e^x
fig = plt.figure(figsize=(14, 8))
x = np.linspace(-3, 10, 100)
y = np.exp(x)
plt.plot(x, y, '#000000', label='y = e^x')

#Loop iterates through the degree of the polynomials
for m in range(3, 13):
    xpoints = np.linspace(-3, 10, 100)
    ypoints = exapprox(xpoints, m)
    plt.plot(xpoints, ypoints, label="{0} degree approx".format(m))

#Setting up the visual parts of the plot
plt.legend()
plt.grid(True, linestyle=':')
plt.xlim([-3, 10])
plt.ylim([0, 1000])
plt.title('Plot of y = e^x and its approximations - Rubio-Gonzalez')
plt.xlabel('x-axis')
plt.ylabel('y-axis')

plt.savefig('Rubio-Gonzalez HW3 Bonus.png')
plt.show()
