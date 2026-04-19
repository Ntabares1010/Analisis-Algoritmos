"""
Laboratorio 1 - Análisis de Algoritmos
Estudiante: Cédula 1023623352
Ejercicios 3 y 4: Implementación en Python
"""

import os
import time
import random
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# ============================================================
# EJERCICIO 3: Problema del subarreglo máximo
# ============================================================

def max_subarray_brute_force(arr):
    """Algoritmo de fuerza bruta O(n^2)"""
    n = len(arr)
    max_sum = float('-inf')
    best_left, best_right = 0, 0
    for i in range(n):
        current_sum = 0
        for j in range(i, n):
            current_sum += arr[j]
            if current_sum > max_sum:
                max_sum = current_sum
                best_left, best_right = i, j
    return best_left, best_right, max_sum


def find_max_crossing_subarray(arr, low, mid, high):
    left_sum = float('-inf')
    total = 0
    max_left = mid
    for i in range(mid, low - 1, -1):
        total += arr[i]
        if total > left_sum:
            left_sum = total
            max_left = i
    right_sum = float('-inf')
    total = 0
    max_right = mid + 1
    for j in range(mid + 1, high + 1):
        total += arr[j]
        if total > right_sum:
            right_sum = total
            max_right = j
    return max_left, max_right, left_sum + right_sum


def max_subarray_divide_conquer(arr, low, high):
    """Algoritmo divide y vencerás O(n log n)"""
    if low == high:
        return low, high, arr[low]
    mid = (low + high) // 2
    left_low, left_high, left_sum = max_subarray_divide_conquer(arr, low, mid)
    right_low, right_high, right_sum = max_subarray_divide_conquer(arr, mid + 1, high)
    cross_low, cross_high, cross_sum = find_max_crossing_subarray(arr, low, mid, high)
    if left_sum >= right_sum and left_sum >= cross_sum:
        return left_low, left_high, left_sum
    elif right_sum >= left_sum and right_sum >= cross_sum:
        return right_low, right_high, right_sum
    else:
        return cross_low, cross_high, cross_sum


def measure_time(func, *args, repetitions=5):
    times = []
    for _ in range(repetitions):
        start = time.perf_counter()
        func(*args)
        end = time.perf_counter()
        times.append(end - start)
    return sum(times) / len(times)


# Medicion de tiempos - Ejercicio 3
sizes_3 = [10, 50, 100, 200, 500, 1000]
times_brute = []
times_dc = []

print("Ejercicio 3 - Tiempos de ejecucion:")
print(f"{'n':>6} | {'Fuerza Bruta (s)':>18} | {'Divide y Venceras (s)':>22}")
print("-" * 55)
for n in sizes_3:
    arr = [random.randint(-100, 100) for _ in range(n)]
    t_bf = measure_time(max_subarray_brute_force, arr)
    t_dc = measure_time(max_subarray_divide_conquer, arr, 0, len(arr) - 1)
    times_brute.append(t_bf)
    times_dc.append(t_dc)
    print(f"{n:>6} | {t_bf:>18.6f} | {t_dc:>22.6f}")

# Grafica Ejercicio 3
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(sizes_3, times_brute, 'o-', color='#e74c3c', linewidth=2.5, markersize=7, label='Fuerza Bruta O(n2)')
ax.plot(sizes_3, times_dc, 's-', color='#2980b9', linewidth=2.5, markersize=7, label='Divide y Venceras O(n log n)')
ax.set_xlabel('Tamano de entrada (n)', fontsize=13)
ax.set_ylabel('Tiempo de ejecucion (segundos)', fontsize=13)
ax.set_title('Comparacion: Subarreglo Maximo\nFuerza Bruta vs Divide y Venceras', fontsize=14, fontweight='bold')
ax.legend(fontsize=12)
ax.grid(True, alpha=0.3)
ax.set_facecolor('#f8f9fa')
fig.tight_layout()

carpeta = os.path.dirname(os.path.abspath(__file__))
ruta3 = os.path.join(carpeta, 'grafica_ejercicio3.png')
plt.savefig(ruta3, dpi=150, bbox_inches='tight')
plt.close()
print(f"\nGrafica ejercicio 3 guardada en: {ruta3}")


# ============================================================
# EJERCICIO 4: Merge Sort vs Insertion Sort
# ============================================================

def merge_sort(arr):
    """Merge Sort O(n log n)"""
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def insertion_sort(arr):
    """Insertion Sort O(n2)"""
    arr = arr[:]
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


# Medicion de tiempos - Ejercicio 4
sizes_4 = [10, 50, 100, 500, 1000, 5000]
times_merge = []
times_insertion = []

print("\nEjercicio 4 - Tiempos de ejecucion:")
print(f"{'n':>6} | {'Merge Sort (s)':>16} | {'Insertion Sort (s)':>20}")
print("-" * 50)
for n in sizes_4:
    arr = [random.randint(-1000, 1000) for _ in range(n)]
    t_ms = measure_time(merge_sort, arr)
    t_is = measure_time(insertion_sort, arr)
    times_merge.append(t_ms)
    times_insertion.append(t_is)
    print(f"{n:>6} | {t_ms:>16.6f} | {t_is:>20.6f}")

# Grafica Ejercicio 4
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(sizes_4, times_merge, 's-', color='#27ae60', linewidth=2.5, markersize=7, label='Merge Sort O(n log n)')
ax.plot(sizes_4, times_insertion, 'o-', color='#e67e22', linewidth=2.5, markersize=7, label='Insertion Sort O(n2)')
ax.set_xlabel('Tamano de entrada (n)', fontsize=13)
ax.set_ylabel('Tiempo de ejecucion (segundos)', fontsize=13)
ax.set_title('Comparacion: Merge Sort vs Insertion Sort', fontsize=14, fontweight='bold')
ax.legend(fontsize=12)
ax.grid(True, alpha=0.3)
ax.set_facecolor('#f8f9fa')
fig.tight_layout()

ruta4 = os.path.join(carpeta, 'grafica_ejercicio4.png')
plt.savefig(ruta4, dpi=150, bbox_inches='tight')
plt.close()
print(f"\nGrafica ejercicio 4 guardada en: {ruta4}")

# Verificacion con el arreglo del estudiante
print("\n--- Verificacion con arreglo del estudiante ---")
arr1 = [1, -2, 2, -3, 6, -2, 3, -3, 5, -2]
arr2 = [1, 2, 2, 3, 6, 2, 3, 3, 5, 2]

l, r, s = max_subarray_divide_conquer(arr1, 0, len(arr1) - 1)
print(f"Arreglo 1: {arr1}")
print(f"Subarreglo maximo: indices [{l}, {r}] = {arr1[l:r+1]}, suma = {s}")

sorted_arr = merge_sort(arr2)
print(f"\nArreglo 2: {arr2}")
print(f"Merge Sort resultado: {sorted_arr}")
