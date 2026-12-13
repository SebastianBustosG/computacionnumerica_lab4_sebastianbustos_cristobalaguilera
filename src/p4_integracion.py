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


def extraer_tramo(dias, caudales, t_inicio, t_fin):
    q_tramo = []
    for i in range(len(dias)):
        if t_inicio <= dias[i] <= t_fin:
            q_tramo.append(caudales[i])
    return q_tramo


def regla_trapecio_compuesta(y, h):
    suma = 0.0
    for i in range(len(y) - 1):
        tramo = (h / 2.0) * (y[i] + y[i + 1])
        suma = suma + tramo
    return suma


def regla_simpson_13_bloques(y, h):
    suma = 0.0
    for i in range(0, len(y) - 1, 2):
        bloque = (h / 3.0) * (y[i] + 4.0 * y[i + 1] + y[i + 2])
        suma = suma + bloque
    return suma


def regla_simpson_38_bloques(y, h):
    suma = 0.0
    for i in range(0, len(y) - 1, 3):
        bloque = (3.0 * h / 8.0) * (y[i] + 3.0 * y[i + 1] + 3.0 * y[i + 2] + y[i + 3])
        suma = suma + bloque
    return suma


def regla_newton_cotes_n4_bloques(y, h):
    suma = 0.0
    for i in range(0, len(y) - 1, 4):
        bloque = (2.0 * h / 45.0) * (
            7.0 * y[i] + 32.0 * y[i + 1] + 12.0 * y[i + 2] + 32.0 * y[i + 3] + 7.0 * y[i + 4]
        )
        suma = suma + bloque
    return suma


if __name__ == "__main__":
    dias, caudales = leer_datos_caudal("data/caudal_maule.csv")
    q_12dias = extraer_tramo(dias, caudales, 0.0, 12.0)
    h_segundos = 86400.0
    factor_mm3 = 1e6

    print("-----4.1 REGLA DEL TRAPECIO (12 TRAMOS)-----")
    v_trap_m3 = regla_trapecio_compuesta(q_12dias, h_segundos)
    v_trap_mm3 = v_trap_m3 / factor_mm3
    print(f"Volumen Trapecio: {v_trap_m3:.4f} m3 = {v_trap_mm3:.4f} Mm3\n")

    print("-----4.2 REGLA DE SIMPSON 1/3 (6 BLOQUES DE 2 TRAMOS)-----")
    v_simp13_m3 = regla_simpson_13_bloques(q_12dias, h_segundos)
    v_simp13_mm3 = v_simp13_m3 / factor_mm3
    print(f"Volumen Simpson 1/3: {v_simp13_m3:.4f} m3 = {v_simp13_mm3:.4f} Mm3\n")

    print("-----4.3 REGLA DE SIMPSON 3/8 (4 BLOQUES DE 3 TRAMOS)-----")
    v_simp38_m3 = regla_simpson_38_bloques(q_12dias, h_segundos)
    v_simp38_mm3 = v_simp38_m3 / factor_mm3
    print(f"Volumen Simpson 3/8: {v_simp38_m3:.4f} m3 = {v_simp38_mm3:.4f} Mm3\n")

    print("-----4.4 FORMULA CERRADA NEWTON-COTES n=4 (3 BLOQUES DE 4 TRAMOS)-----")
    v_nc4_m3 = regla_newton_cotes_n4_bloques(q_12dias, h_segundos)
    v_nc4_mm3 = v_nc4_m3 / factor_mm3
    print(f"Volumen Newton-Cotes n=4: {v_nc4_m3:.4f} m3 = {v_nc4_mm3:.4f} Mm3\n")

    print("-----4.5 EXCESO DE VOLUMEN Y COMPARACION CON EMBALSE COLBUN-----")
    caudal_base = 268.15
    tiempo_total_s = 12.0 * h_segundos
    v_base_mm3 = (caudal_base * tiempo_total_s) / factor_mm3
    exceso_mm3 = v_simp13_mm3 - v_base_mm3
    capacidad_colbun_mm3 = 1544.0
    porcentaje_colbun = (exceso_mm3 / capacidad_colbun_mm3) * 100.0

    print(f"Volumen base sin temporal (12 dias): {v_base_mm3:.4f} Mm3")
    print(f"Exceso evacuado (Simpson 1/3 - Base): {exceso_mm3:.4f} Mm3")
    print(f"Capacidad embalse Colbun            : {capacidad_colbun_mm3:.4f} Mm3")
    print(f"Porcentaje respecto a Colbun        : {porcentaje_colbun:.4f} %")
