import matplotlib.pyplot as plt

def logistic_map(r, x):
    return r * x * (1 - x)


r = 3.7          
x = 0.2          
y = 0.200001
iterations = 200

values = []
values2 = []

for i in range(iterations):
    x = logistic_map(r, x)
    y = logistic_map(r, y)
    values.append(x)
    values2.append(y)

plt.plot(values, marker='o', markersize=3, linewidth=3,color="blue")
plt.plot(values2, marker='x', markersize=3, linewidth=3, color = "red")
plt.title(f"Logistic Map showing Butterfly Effect")
plt.xlabel("Iteration")
plt.ylabel("x value(s)")
plt.show()
