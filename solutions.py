# решение №1
print("Решение 1")
import numpy as np

try:
    n = int(input("Введите размер стороны куба: "))
    target = int(input("Какое число будем искать: "))
except:
    print("Нужно ввести целое число.")
    exit()


matrix_3d = np.random.randint(1, 11, size=(n, n, n))

print(f"\nСгенерированная матрица {n}x{n}x{n}:")
print(matrix_3d)

indices = np.argwhere(matrix_3d == target)

if indices.size > 0:
    print(f"Число {target} найдено {len(indices)} раз(а).")
    print("Координаты [Слой, Строка, Столбец]:")
    for idx in indices:
        print(list(idx))
else:
    print(f"Числа {target} в этой матрице не оказалось")

# решение №2
print("\nРешение 2")
try:
    n = int(input("Введите размер стороны куба: "))
    target = int(input("Какое число ищем: "))
except:
    print("Введите целое число.")
    exit()

matrix = np.random.randint(1, 11, size=(n, n, n))

print(f"\nСгенерированный куб {n}x{n}x{n}:")
print(matrix)


found_indices = []

for i in range(n):
    for j in range(n):
        for k in range(n):
            if matrix[i][j][k] == target:
                found_indices.append((i, j, k))

if found_indices:
    print(f"Число {target} найдено {len(found_indices)} раз(а).")
    print("Координаты [Слой, Строка, Столбец]:")
    for idx in found_indices:
        print(f"Индекс: {idx}")
else:
    print(f"Число {target} не найдено в матрице.")
