import numpy as np

def muller_qwp(theta_deg):
    """Матриця Мюллера для чвертьхвильової пластинки (lambda/4)"""
    theta = np.radians(theta_deg)
    cos2 = np.cos(2 * theta)
    sin2 = np.sin(2 * theta)
    
    return np.array([
        [1, 0,         0,         0],
        [0, cos2**2,   cos2*sin2, -sin2],
        [0, cos2*sin2, sin2**2,   cos2],
        [0, sin2,      -cos2,     0]
    ])

def muller_hwp(theta_deg):
    """Матриця Мюллера для напівхвильової пластинки (lambda/2)"""
    theta = np.radians(theta_deg)
    cos4 = np.cos(4 * theta)
    sin4 = np.sin(4 * theta)
    
    return np.array([
        [1, 0,    0,     0],
        [0, cos4, sin4,  0],
        [0, sin4, -cos4, 0],
        [0, 0,    0,    -1]
    ])

# Вхідний вектор Стокса
S_in = np.array([1, -0.265, -0.076, -0.961])

# Цільовий вихідний вектор Стокса
S_out_target = np.array([1, -0.25, -0.433, -0.866])

# Знайдені кути контролера (в градусах)
alpha1 = 98.0
alpha2 = 105.5
alpha3 = 120.0

# Розрахунок матриць для кожного елемента
M1 = muller_qwp(alpha1)
M2 = muller_hwp(alpha2)
M3 = muller_qwp(alpha3)

# Результуюча матриця контролера
M_controller = M3 @ M2 @ M1

# Розрахунок стану поляризації на виході
S_out_calc = M_controller @ S_in

# Вивід результатів
print("--- Перевірка поляризаційного контролера ---")
print(f"Вхідний стан поляризації:  {S_in}")
print(f"Розраховані кути:          a1={alpha1}°, a2={alpha2}°, a3={alpha3}°")
print("-" * 44)
print("Очікуваний вихідний стан:  ", S_out_target)
print("Розрахований вихідний стан:", np.round(S_out_calc, 3))