 import matplotlib.pyplot as plt

# Example data
x = [1, 2, 3, 4, 5]  # X-axis values
y = [124000,124000,124000, 124000,124000]  # Y-axis values

# Plot the line
plt.plot(x, y, label='Line Example', color='yellow', marker='o')

# Add labels and title
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Line Plot Example')

# Add a legend
plt.legend()

# Display the plot
plt.show()
