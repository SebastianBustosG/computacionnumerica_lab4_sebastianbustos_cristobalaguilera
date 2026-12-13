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
            tiempos.append(float(partes[0]))
            if partes[1] == "NaN":
                lluvias.append(None)
            else:
                lluvias.append(float(partes[1]))

    return tiempos, lluvias


def buscar_valor(tiempos, lluvias, t_buscado):
    for i in range(len(tiempos)):
        if tiempos[i] == t_buscado:
            return lluvias[i]
    return None


def calcular_p48_newton(tiempos, lluvias):
    x = [39.0, 42.0, 45.0, 51.0, 54.0]
    y = []
    for t in x:
        y.append(buscar_valor(tiempos, lluvias, t))

    n = len(x)
    tabla = []
    for i in range(n):
        fila = [0.0] * n
        tabla.append(fila)

    for i in range(n):
        tabla[i][0] = y[i]

    for j in range(1, n):
        for i in range(n - j):
            tabla[i][j] = (tabla[i + 1][j - 1] - tabla[i][j - 1]) / (x[i + j] - x[i])

    t_eval = 48.0
    suma = tabla[0][0]
    prod = 1.0
    for j in range(1, n):
        prod = prod * (t_eval - x[j - 1])
        suma = suma + tabla[0][j] * prod

    return suma


if __name__ == "__main__":
    tiempos, lluvias = leer_datos_lluvia("data/lluvia_talca.csv")

    print("-----5.1 VOLUMEN TOTAL LLOVIDO SOBRE TALCA (4 DIAS)-----")
    p_96 = buscar_valor(tiempos, lluvias, 96.0)
    superficie_talca_m2 = 232.0 * 1e6
    lamina_m = p_96 * 0.001
    volumen_total_m3 = lamina_m * superficie_talca_m2
    piscinas_olimpicas = volumen_total_m3 / 2500.0

    print(f"Lluvia acumulada P(96)    : {p_96:.4f} mm ({lamina_m:.4f} m)")
    print(f"Superficie comuna de Talca: {superficie_talca_m2:.4f} m2")
    print(f"Volumen total llovido     : {volumen_total_m3:.4f} m3")
    print(f"Equivalente en piscinas   : {piscinas_olimpicas:.4f} piscinas olimpicas\n")

    print("-----5.2 LLUVIA DIARIA DEL 23 Y 24 DE JUNIO (ESTIMADA VS REAL)-----")
    p_24 = buscar_valor(tiempos, lluvias, 24.0)
    p_72 = buscar_valor(tiempos, lluvias, 72.0)
    p_48_est = calcular_p48_newton(tiempos, lluvias)
    p_48_real = 82.4

    lluvia_23_est = p_48_est - p_24
    lluvia_24_est = p_72 - p_48_est

    lluvia_23_real = p_48_real - p_24
    lluvia_24_real = p_72 - p_48_real

    cambio_23 = abs(lluvia_23_real - lluvia_23_est)
    cambio_24 = abs(lluvia_24_real - lluvia_24_est)

    print(f"P(24) = {p_24:.4f} mm | P(72) = {p_72:.4f} mm")
    print(f"Con P(48) estimado ({p_48_est:.4f} mm):")
    print(f"  - Lluvia 23 de junio: {lluvia_23_est:.4f} mm")
    print(f"  - Lluvia 24 de junio: {lluvia_24_est:.4f} mm")
    print(f"Con P(48) real ({p_48_real:.4f} mm):")
    print(f"  - Lluvia 23 de junio: {lluvia_23_real:.4f} mm")
    print(f"  - Lluvia 24 de junio: {lluvia_24_real:.4f} mm")
    print(f"Variacion absoluta por dia: {cambio_23:.4f} mm (23 jun) y {cambio_24:.4f} mm (24 jun)")
