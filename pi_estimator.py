import random

total_drops = 10000
drops_on_pizza = 0

for i in range(total_drops):
    x = random.uniform(-1, 1)
    y = random.uniform(-1, 1)

    if x**2 + y**2 <= 1:
        drops_on_pizza += 1

pi_estimate = 4 * (drops_on_pizza / total_drops)
print("Estimated value of Pi:", pi_estimate)
