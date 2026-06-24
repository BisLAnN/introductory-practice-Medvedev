import sys
import math

def print_matrix(M, title=""):
    """Вывод матрицы в красивом формате"""
    if title:
        print(title)
    n = len(M)
    for i in range(n):
        row_str = "| "
        for j in range(n):
            row_str += f"{M[i][j]:8.2f} "
        row_str += "|"
        print(row_str)

def determinant_2x2(M):
    """Вычисление определителя для матрицы 2x2"""
    return M[0][0] * M[1][1] - M[0][1] * M[1][0]

def determinant_3x3(M):
    """Вычисление определителя для матрицы 3x3 (правило Саррюса)"""
    a, b, c = M[0][0], M[0][1], M[0][2]
    d, e, f = M[1][0], M[1][1], M[1][2]
    g, h, i = M[2][0], M[2][1], M[2][2]
    
    return (a*e*i + b*f*g + c*d*h) - (c*e*g + b*d*i + a*f*h)

def determinant(M):
    """Универсальная функция вычисления определителя"""
    n = len(M)
    if n == 2:
        return determinant_2x2(M)
    elif n == 3:
        return determinant_3x3(M)
    else:
        raise ValueError("Поддерживаются только матрицы 2x2 и 3x3")

def copy_matrix(M):
    """Копирование матрицы"""
    n = len(M)
    new_M = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(M[i][j])
        new_M.append(row)
    return new_M

def solve_cramer(A, b):
    """
    Решение СЛАУ методом Крамера
    A - матрица коэффициентов (n x n)
    b - вектор свободных членов (n)
    """
    n = len(b)
    
    # Проверка на квадратную матрицу
    if len(A) != len(A[0]):
        raise ValueError("Матрица должна быть квадратной")
    
    if len(A) != n:
        raise ValueError("Размер матрицы должен соответствовать вектору b")
    
    # Вычисление главного определителя
    det_A = determinant(A)
    
    # Проверка на ненулевой определитель
    if abs(det_A) < 1e-10:
        raise ValueError("Определитель системы равен нулю. Система не имеет единственного решения")
    
    print(f"Главный определитель Δ = {det_A:.4f}")
    print("\n" + "="*50 + "\n")
    
    # Массив для хранения решений
    x = [0.0] * n
    
    # Для каждого неизвестного
    for i in range(n):
        # Создаем копию матрицы A
        A_i = copy_matrix(A)
        # Заменяем i-ый столбец на вектор b
        for j in range(n):
            A_i[j][i] = b[j]
        
        # Вычисляем определитель для i-ой переменной
        det_A_i = determinant(A_i)
        
        # Вычисляем значение переменной
        x[i] = det_A_i / det_A
        
        print(f"Δ_{i+1} = {det_A_i:.4f}")
        print(f"x_{i+1} = Δ_{i+1}/Δ = {det_A_i:.4f}/{det_A:.4f} = {x[i]:.4f}")
        print("-"*40)
    
    return x

def print_system(A, b):
    """Красивый вывод системы уравнений"""
    n = len(b)
    print("\n" + "="*50)
    print("СИСТЕМА ЛИНЕЙНЫХ УРАВНЕНИЙ")
    print("="*50)
    
    for i in range(n):
        eq_parts = []
        for j in range(n):
            coef = A[i][j]
            if j == 0:
                if coef == 0:
                    eq_parts.append(f"0*x_{j+1}")
                elif coef == 1:
                    eq_parts.append(f"x_{j+1}")
                elif coef == -1:
                    eq_parts.append(f"-x_{j+1}")
                else:
                    eq_parts.append(f"{coef:.1f}*x_{j+1}")
            elif coef > 0:
                if coef == 1:
                    eq_parts.append(f"+ x_{j+1}")
                else:
                    eq_parts.append(f"+ {coef:.1f}*x_{j+1}")
            elif coef < 0:
                if coef == -1:
                    eq_parts.append(f"- x_{j+1}")
                else:
                    eq_parts.append(f"- {abs(coef):.1f}*x_{j+1}")
            else:
                eq_parts.append(f"+ 0*x_{j+1}")
        eq_str = " ".join(eq_parts)
        print(f"{eq_str} = {b[i]:.1f}")
    print("="*50 + "\n")

def read_matrix(n):
    """Ввод матрицы с клавиатуры"""
    M = []
    for i in range(n):
        while True:
            try:
                row = input(f"Строка {i+1} (через пробел, {n} чисел): ").strip().split()
                if len(row) != n:
                    print(f"Ошибка: нужно ввести ровно {n} чисел!")
                    continue
                row_float = []
                for val in row:
                    row_float.append(float(val))
                M.append(row_float)
                break
            except ValueError:
                print("Ошибка: введите числа через пробел!")
    return M

def read_vector(n):
    """Ввод вектора с клавиатуры"""
    while True:
        try:
            b_input = input(f"b1 b2 ... b{n} (через пробел): ").strip().split()
            if len(b_input) != n:
                print(f"Ошибка: нужно ввести ровно {n} чисел!")
                continue
            b = []
            for val in b_input:
                b.append(float(val))
            return b
        except ValueError:
            print("Ошибка: введите числа через пробел!")

def main():
    print("="*60)
    print("РЕШЕНИЕ СЛАУ МЕТОДОМ КРАМЕРА")
    print("="*60)
    print("Количество неизвестных: 2 или 3")
    print("="*60)
    
    print("\nВыберите режим работы:")
    print("1. Ввести свою систему 2x2")
    print("2. Ввести свою систему 3x3")
    print("3. Демонстрация на готовых примерах")
    
    choice = input("\nВаш выбор (1, 2 или 3): ").strip()
    
    if choice == '3':
        demonstrate_examples()
        return
    
    if choice == '1':
        n = 2
    elif choice == '2':
        n = 3
    else:
        print("Неверный выбор!")
        return
    
    # Ввод матрицы A
    print(f"\nВведите коэффициенты для системы {n}x{n}:")
    A = read_matrix(n)
    
    # Ввод вектора b
    print(f"\nВведите вектор b ({n} свободных членов)")
    b = read_vector(n)
    
    # Вывод системы
    print_system(A, b)
    
    # Решение методом Крамера
    try:
        x = solve_cramer(A, b)
        print("\n" + "="*50)
        print("РЕЗУЛЬТАТ:")
        for i in range(len(x)):
            print(f"x_{i+1} = {x[i]:.6f}")
        print("="*50)
        
        # Проверка решения
        print("\nПРОВЕРКА (подставляем найденные значения):")
        print("\nЛевая часть = Правая часть")
        for i in range(len(b)):
            # Вычисляем левую часть
            left = 0
            for j in range(len(A[i])):
                left += A[i][j] * x[j]
            diff = abs(left - b[i])
            status = "✓ ВЕРНО" if diff < 1e-9 else f"✗ ОШИБКА (разница: {diff:.10f})"
            print(f"{left:.6f} = {b[i]:.6f}  {status}")
            
    except Exception as e:
        print(f"\nОшибка: {e}")

def demonstrate_examples():
    """Демонстрация работы метода на примерах"""
    
    # Пример 1: система 2x2
    print("\n" + "="*60)
    print("ПРИМЕР 1: Система 2x2")
    print("="*60)
    A1 = [[2.0, 3.0], [5.0, 7.0]]
    b1 = [8.0, 19.0]
    
    print("Дана система:")
    print("2x₁ + 3x₂ = 8")
    print("5x₁ + 7x₂ = 19")
    
    det_A = determinant(A1)
    print(f"\nГлавный определитель Δ = {det_A:.2f}")
    
    # Вычисляем определители для каждой переменной
    dets = []
    for i in range(2):
        A_i = copy_matrix(A1)
        for j in range(2):
            A_i[j][i] = b1[j]
        det_i = determinant(A_i)
        dets.append(det_i)
        print(f"Δ_{i+1} = {det_i:.2f}")
    
    x = [dets[0]/det_A, dets[1]/det_A]
    print(f"\nРешение:")
    print(f"x₁ = {x[0]:.2f}")
    print(f"x₂ = {x[1]:.2f}")
    
    # Проверка
    print("\nПроверка:")
    for i in range(2):
        left = A1[i][0] * x[0] + A1[i][1] * x[1]
        print(f"{left:.2f} = {b1[i]:.2f}")
    
    # Пример 2: система 3x3
    print("\n" + "="*60)
    print("ПРИМЕР 2: Система 3x3")
    print("="*60)
    A2 = [[2.0, 1.0, -1.0], 
          [1.0, 3.0, 2.0], 
          [3.0, 2.0, 1.0]]
    b2 = [3.0, 1.0, 2.0]
    
    print("Дана система:")
    print("2x₁ + x₂ - x₃ = 3")
    print("x₁ + 3x₂ + 2x₃ = 1")
    print("3x₁ + 2x₂ + x₃ = 2")
    
    det_A = determinant(A2)
    print(f"\nГлавный определитель Δ = {det_A:.2f}")
    
    dets = []
    for i in range(3):
        A_i = copy_matrix(A2)
        for j in range(3):
            A_i[j][i] = b2[j]
        det_i = determinant(A_i)
        dets.append(det_i)
        print(f"Δ_{i+1} = {det_i:.2f}")
    
    x = [dets[0]/det_A, dets[1]/det_A, dets[2]/det_A]
    print(f"\nРешение:")
    for i in range(3):
        print(f"x_{i+1} = {x[i]:.2f}")
    
    # Проверка
    print("\nПроверка:")
    for i in range(3):
        left = A2[i][0] * x[0] + A2[i][1] * x[1] + A2[i][2] * x[2]
        print(f"{left:.2f} = {b2[i]:.2f}")
    
    # Пример 3: система с нулевым определителем
    print("\n" + "="*60)
    print("ПРИМЕР 3: Система с нулевым определителем")
    print("="*60)
    A3 = [[1.0, 2.0], [2.0, 4.0]]
    b3 = [3.0, 6.0]
    
    print("Дана система:")
    print("x₁ + 2x₂ = 3")
    print("2x₁ + 4x₂ = 6")
    
    det_A = determinant(A3)
    print(f"\nГлавный определитель Δ = {det_A:.2f}")
    
    if abs(det_A) < 1e-10:
        print("Определитель равен нулю → метод Крамера неприменим!")
        print("Система имеет бесконечно много решений или несовместна")

if __name__ == "__main__":
    main()