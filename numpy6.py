# Visualize the sine and cosine functions using NumPy and Matplotlib. 
# Generate the x values from 0 to 2π with an interval of 0.1, and compute the 
# corresponding sine and cosine values. Plot both curves on the same graph, where the 
# sine function is displayed in blue with a solid line, and the cosine function is 
# displayed in red with a dashed line. 
 
# Label the x-axis as “X values (radians)” and the y-axis as “Function values”. Add the 
# title “Sine and Cosine Functions” and include a legend to clearly distinguish between 
# the two curves. 
import numpy as np
import matplotlib.pyplot as plt
x=np.arange(0,2*np.pi,0.1)#for interval of 0.1
plt.plot(x,np.sin(x),color="blue",linestyle="-",label="Sine")
plt.plot(x,np.cos(x),color="red",linestyle="--",label="Cosine")
plt.title("Sine and Cosine Functions")
plt.xlabel("X values (radians)")
plt.ylabel("Function values")
plt.legend()
plt.gridx(True)
plt.show()

