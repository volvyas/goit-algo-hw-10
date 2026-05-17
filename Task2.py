import numpy as np
import random

import matplotlib.pyplot as plt
import scipy.integrate as spi

# Визначення функції та межі інтегрування
def f(x):
    return x ** 2

# Обчислення інтеграла
def integral_calculation(lower, upper):
    return spi.quad(f, lower, upper)

def monte_carlo(lower, upper):
    def is_inside(x, y):
        return y <= f(x)

    max_y = f(upper)
    points = [(random.uniform(lower, upper), random.uniform(0, max_y)) for _ in range(15000)]
    inside_points = [point for point in points if is_inside(point[0], point[1])]

    N = len(points)
    M = len(inside_points)

    Sm = (M / N) * ((upper - lower) * max_y )
    return Sm

a = 0  # Нижня межа
b = 2  # Верхня межа

# Створення діапазону значень для x
x = np.linspace(-0.5, 2.5, 400)
y = f(x)

# Створення графіка
fig, ax = plt.subplots()

# Малювання функції
ax.plot(x, y, 'r', linewidth=2)

# Заповнення області під кривою
ix = np.linspace(a, b)
iy = f(ix)
ax.fill_between(ix, iy, color='gray', alpha=0.3)

# Налаштування графіка
ax.set_xlim([x[0], x[-1]])
ax.set_ylim([0, max(y) + 0.1])
ax.set_xlabel('x')
ax.set_ylabel('f(x)')


print(f"Площа під графіком(scipy): {integral_calculation(a, b)[0]:.2f}")
print(f"Площа під графіком(Monte-Carlo): {monte_carlo(a, b):.2f}")
# Додавання меж інтегрування та назви графіка
ax.axvline(x=a, color='gray', linestyle='--')
ax.axvline(x=b, color='gray', linestyle='--')
ax.set_title('Графік інтегрування f(x) = x^2 від ' + str(a) + ' до ' + str(b))
plt.grid()
plt.show()

