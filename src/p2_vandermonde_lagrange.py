import math
import numpy as np


def leer_datos_caudal(ruta):
    dias = []
    caudales = []
    archivo = open(ruta, "r", encoding="utf-8")
    lineas = archivo.readlines()
    archivo.close()

    for i in range(1, len(lineas)):
        linea_limpia = lineas[i].strip()
        if len(linea_limpia) > 0:
            partes = linea_limpia.split(",")
            dias.append(float(partes[1]))
            caudales.append(float(partes[2]))

    return dias, caudales


def buscar_caudal(dias, caudales, t_buscado):
    for i in range(len(dias)):
        if dias[i] == t_buscado:
            return caudales[i]
    return None


def construir_vandermonde(x):
    n = len(x)
    matriz = []
    for i in range(n):
        fila = []
        for j in range(n):
            exponente = n - 1 - j
            fila.append(x[i] ** exponente)
        matriz.append(fila)
    return matriz


def resolver_gauss(A, B):
    n = len(B)
    M = []
    for i in range(n):
        fila = list(A[i])
        fila.append(B[i])
        M.append(fila)

    for k in range(n):
        pivote = k
        for i in range(k + 1, n):
            if abs(M[i][k]) > abs(M[pivote][k]):
                pivote = i
        M[k], M[pivote] = M[pivote], M[k]

        for i in range(k + 1, n):
            factor = M[i][k] / M[k][k]
            for j in range(k, n + 1):
                M[i][j] = M[i][j] - factor * M[k][j]

    X = [0.0] * n
    for i in range(n - 1, -1, -1):
        suma = 0.0
        for j in range(i + 1, n):
            suma = suma + M[i][j] * X[j]
        X[i] = (M[i][n] - suma) / M[i][i]

    return X


def evaluar_polinomio(coef, t):
    n = len(coef)
    suma = 0.0
    for i in range(n):
        exponente = n - 1 - i
        suma = suma + coef[i] * (t ** exponente)
    return suma


def evaluar_lagrange(x, y, t):
    n = len(x)
    suma = 0.0
    for i in range(n):
        L_i = 1.0
        for j in range(n):
            if i != j:
                L_i = L_i * ((t - x[j]) / (x[i] - x[j]))
        suma = suma + y[i] * L_i
    return suma


def formatear_fecha_hora(t_dias):
    dia_entero = int(math.floor(t_dias))
    fraccion_dia = t_dias - dia_entero
    horas_totales = fraccion_dia * 24.0
    hora = int(math.floor(horas_totales))
    minutos = int(round((horas_totales - hora) * 60.0))
    if minutos == 60:
        hora = hora + 1
        minutos = 0
    dia_calendario = 22 + dia_entero
    return f"{dia_calendario} de junio a las {hora:02d}:{minutos:02d} hrs"


if __name__ == "__main__":
    dias, caudales = leer_datos_caudal("data/caudal_maule.csv")

    nodos_x3 = [0.0, 1.0, 2.0, 3.0]
    nodos_y3 = []
    for t in nodos_x3:
        nodos_y3.append(buscar_caudal(dias, caudales, t))

    print("-----2.1 SISTEMA VANDERMONDE 4x4 Y COEFICIENTES P3(t)-----")
    A = construir_vandermonde(nodos_x3)
    for i in range(len(A)):
        fila_txt = " | ".join([f"{val:6.1f}" for val in A[i]])
        print(f"[{fila_txt}] * [a{3-i}] = {nodos_y3[i]:.4f}")

    coef_p3 = resolver_gauss(A, nodos_y3)
    print(f"\na3 = {coef_p3[0]:.4f}")
    print(f"a2 = {coef_p3[1]:.4f}")
    print(f"a1 = {coef_p3[2]:.4f}")
    print(f"a0 = {coef_p3[3]:.4f}")

    coef_np = np.linalg.solve(np.array(A), np.array(nodos_y3))
    print(f"Verificacion NumPy a3: {coef_np[0]:.4f}\n")

    print("-----2.2 VERIFICACION CON LAGRANGE EN t = 2.5-----")
    t_eval = 2.5
    val_vand = evaluar_polinomio(coef_p3, t_eval)
    val_lagr = evaluar_lagrange(nodos_x3, nodos_y3, t_eval)
    print(f"P3(2.5) Vandermonde: {val_vand:.4f} m3/s")
    print(f"P3(2.5) Lagrange   : {val_lagr:.4f} m3/s")
    print(f"Diferencia absoluta: {abs(val_vand - val_lagr):.2e} m3/s\n")

    print("-----2.3 DERIVADA P3'(t) = 0 Y PEAK DE CRECIDA-----")
    c2 = 3.0 * coef_p3[0]
    c1 = 2.0 * coef_p3[1]
    c0 = coef_p3[2]

    discriminante = (c1 ** 2) - (4.0 * c2 * c0)
    r1 = (-c1 + math.sqrt(discriminante)) / (2.0 * c2)
    r2 = (-c1 - math.sqrt(discriminante)) / (2.0 * c2)

    print(f"Raiz 1: t = {r1:.4f} dias")
    print(f"Raiz 2: t = {r2:.4f} dias")

    t_peak3 = r1 if (0.0 <= r1 <= 3.0) else r2
    q_peak3 = evaluar_polinomio(coef_p3, t_peak3)
    fecha_peak3 = formatear_fecha_hora(t_peak3)

    print(f"Raiz elegida (en [0, 3]): t* = {t_peak3:.4f} dias")
    print(f"Caudal maximo P3(t*)    : {q_peak3:.4f} m3/s")
    print(f"Fecha y hora aproximada : {fecha_peak3}\n")

    print("-----2.4 COMPARACION CON POLINOMIO DE GRADO 2 S = {1, 2, 3}-----")
    nodos_x2 = [1.0, 2.0, 3.0]
    nodos_y2 = []
    for t in nodos_x2:
        nodos_y2.append(buscar_caudal(dias, caudales, t))

    A2 = construir_vandermonde(nodos_x2)
    coef_p2 = resolver_gauss(A2, nodos_y2)
    print(f"b2 = {coef_p2[0]:.4f}, b1 = {coef_p2[1]:.4f}, b0 = {coef_p2[2]:.4f}")

    t_peak2 = -coef_p2[1] / (2.0 * coef_p2[0])
    q_peak2 = evaluar_polinomio(coef_p2, t_peak2)
    fecha_peak2 = formatear_fecha_hora(t_peak2)

    print(f"Instante peak P2(t): t* = {t_peak2:.4f} dias ({fecha_peak2})")
    print(f"Caudal maximo P2(t*): {q_peak2:.4f} m3/s")
    print(f"Diferencia caudal   : {abs(q_peak3 - q_peak2):.4f} m3/s")
    print(f"Tipo de calculo P3  : {'Interpolacion' if 0.0 <= t_peak3 <= 3.0 else 'Extrapolacion'}")
    print(f"Tipo de calculo P2  : {'Interpolacion' if 1.0 <= t_peak2 <= 3.0 else 'Extrapolacion'}")
