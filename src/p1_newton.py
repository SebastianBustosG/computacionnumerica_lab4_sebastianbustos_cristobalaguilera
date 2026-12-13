
import numpy as np

def leer_datos_lluvia(ruta):
    tiempos = []
    lluvias = []
    archivo = open(ruta, "r", encoding="utf-8")
    lineas = archivo.readlines()
    archivo.close()

    for i in range(1, len(lineas)):
        linea_limpia = lineas[i].strip()
        if len(linea_limpia) > 0:
            partes = linea_limpia.split(",")
            t = float(partes[0])
            if partes[1] == "NaN":
                p = None
            else:
                p = float(partes[1])
            tiempos.append(t)
            lluvias.append(p)

    return tiempos, lluvias


def buscar_valor(tiempos, lluvias, t_buscado):
    for i in range(len(tiempos)):
        if tiempos[i] == t_buscado:
            return lluvias[i]
    return None


def construir_tabla_dd(x, y):
    n = len(x)
    tabla = []

    for i in range(n):
        fila = []
        for j in range(n):
            fila.append(0.0)
        tabla.append(fila)

    for i in range(n):
        tabla[i][0] = y[i]

    for j in range(1, n):
        for i in range(n - j):
            numerador = tabla[i + 1][j - 1] - tabla[i][j - 1]
            denominador = x[i + j] - x[i]
            tabla[i][j] = numerador / denominador

    return tabla


def newton_progresiva(x, tabla, t_eval):
    n = len(x)
    suma = tabla[0][0]
    multiplicacion = 1.0

    for j in range(1, n):
        multiplicacion = multiplicacion * (t_eval - x[j - 1])
        suma = suma + tabla[0][j] * multiplicacion

    return suma


def newton_regresiva(x, tabla, t_eval):
    n = len(x)
    suma = tabla[n - 1][0]
    multiplicacion = 1.0

    for j in range(1, n):
        multiplicacion = multiplicacion * (t_eval - x[n - j])
        suma = suma + tabla[n - 1 - j][j] * multiplicacion

    return suma


if __name__ == "__main__":
    tiempos, lluvias = leer_datos_lluvia("data/lluvia_talca.csv")

    nodos_x = [39.0, 42.0, 45.0, 51.0, 54.0]
    nodos_y = []
    for t in nodos_x:
        valor = buscar_valor(tiempos, lluvias, t)
        nodos_y.append(valor)

    tabla = construir_tabla_dd(nodos_x, nodos_y)

    print("-----1.1 TABLA DE DIFERENCIAS DIVIDIDAS (ORDEN 4)-----")
    for i in range(len(nodos_x)):
        texto_fila = f"x={nodos_x[i]:.0f} | "
        for j in range(len(nodos_x) - i):
            texto_fila = texto_fila + f"{tabla[i][j]:.4f} | "
        print(texto_fila)
    print("")

    print("-----1.2 ESTIMACION DE P(48)-----")
    t_objetivo = 48.0
    p48_prog = newton_progresiva(nodos_x, tabla, t_objetivo)
    p48_reg = newton_regresiva(nodos_x, tabla, t_objetivo)

    dist_x0 = abs(t_objetivo - nodos_x[0])
    dist_x4 = abs(t_objetivo - nodos_x[4])

    print(f"Distancia a x0 (39 h): {dist_x0:.1f} h")
    print(f"Distancia a x4 (54 h): {dist_x4:.1f} h")
    print(f"P(48) con formula progresiva: {p48_prog:.4f} mm")
    print(f"P(48) con formula regresiva : {p48_reg:.4f} mm")

    coeficientes = np.polyfit(nodos_x, nodos_y, 4)
    p48_numpy = np.polyval(coeficientes, t_objetivo)
    print(f"Verificacion con NumPy      : {p48_numpy:.4f} mm\n")

    print("-----1.3 ERROR ESTIMADO AGREGANDO NODO t = 57-----")
    nodos_x_ext = [39.0, 42.0, 45.0, 51.0, 54.0, 57.0]
    nodos_y_ext = []
    for t in nodos_x_ext:
        valor = buscar_valor(tiempos, lluvias, t)
        nodos_y_ext.append(valor)

    tabla_ext = construir_tabla_dd(nodos_x_ext, nodos_y_ext)
    dif_orden_5 = tabla_ext[0][5]

    producto_nodos = 1.0
    for i in range(len(nodos_x)):
        producto_nodos = producto_nodos * (t_objetivo - nodos_x[i])

    error_estimado = dif_orden_5 * producto_nodos
    print(f"Diferencia dividida orden 5: {dif_orden_5:.6f}")
    print(f"Producto de nodos          : {producto_nodos:.4f}")
    print(f"Error estimado R4(48)      : {error_estimado:.4f} mm\n")

    print("-----1.4 COMPARACION CON DATO REAL (82.4 mm)-----")
    p48_real = 82.4
    error_con_signo = p48_real - p48_prog
    error_absoluto = abs(error_con_signo)
    error_relativo = (error_absoluto / p48_real) * 100.0

    print(f"Dato real P(48)          : {p48_real:.4f} mm")
    print(f"Error real (Real - Est.) : {error_con_signo:.4f} mm")
    print(f"Error absoluto           : {error_absoluto:.4f} mm")
    print(f"Error relativo           : {error_relativo:.4f} %")

