import matplotlib.pyplot as plt
import numpy as np

# Step 1: Create your data
x = np.linspace(0, 10, 100)     # 100 values from 0 to 10
y = np.sin(x)                   # Curve: sin(x)

# Step 2: Plot the data
plt.plot(x, y, label='sin(x)', color='blue', linewidth=2)

# Step 3: Add titles and labels
plt.title("Sine Curve")
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.legend()

# Step 4: Display the plot
plt.grid(True)
plt.show()
