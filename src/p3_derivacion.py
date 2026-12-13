def leer_csv_dos_columnas(ruta, col_x, col_y):
    lista_x = []
    lista_y = []
    archivo = open(ruta, "r", encoding="utf-8")
    lineas = archivo.readlines()
    archivo.close()

    for i in range(1, len(lineas)):
        linea_limpia = lineas[i].strip()
        if len(linea_limpia) > 0:
            partes = linea_limpia.split(",")
            lista_x.append(float(partes[col_x]))
            if partes[col_y] == "NaN":
                lista_y.append(None)
            else:
                lista_y.append(float(partes[col_y]))

    return lista_x, lista_y


def buscar_dato(lista_x, lista_y, x_obj):
    for i in range(len(lista_x)):
        if lista_x[i] == x_obj:
            return lista_y[i]
    return None


def derivada_central_3puntos(f_menos, f_mas, h):
    return (f_mas - f_menos) / (2.0 * h)


if __name__ == "__main__":
    tiempos_p, lluvias = leer_csv_dos_columnas("data/lluvia_talca.csv", 0, 1)
    dias_q, caudales = leer_csv_dos_columnas("data/caudal_maule.csv", 1, 2)

    print("-----3.1 INTENSIDAD DE LLUVIA P'(t) CON h = 3 h-----")
    t_eval_p = [6.0, 18.0, 30.0, 54.0, 78.0]
    h_p = 3.0
    intensidades = []

    for t in t_eval_p:
        p_menos = buscar_dato(tiempos_p, lluvias, t - h_p)
        p_mas = buscar_dato(tiempos_p, lluvias, t + h_p)
        dp = derivada_central_3puntos(p_menos, p_mas, h_p)
        intensidades.append(dp)
        print(f"t = {t:4.0f} h -> P'({t:.0f}) = ({p_mas:.1f} - {p_menos:.1f}) / 6 = {dp:.4f} mm/h")

    max_intensidad = max(intensidades)
    idx_max = intensidades.index(max_intensidad)
    t_max_lluvia = t_eval_p[idx_max]
    print(f"\nMaxima intensidad registrada: {max_intensidad:.4f} mm/h en t = {t_max_lluvia:.0f} h\n")

    print("-----3.2 COMPARACION EN t = 78 h CON h = 1 h vs h = 3 h-----")
    p_77 = 141.5
    p_79 = 148.7
    h_p1 = 1.0
    dp_78_h1 = derivada_central_3puntos(p_77, p_79, h_p1)
    dp_78_h3 = intensidades[4]

    print(f"P'(78) con h = 1 h: ({p_79:.1f} - {p_77:.1f}) / 2 = {dp_78_h1:.4f} mm/h")
    print(f"P'(78) con h = 3 h: {dp_78_h3:.4f} mm/h")
    print(f"Diferencia absoluta: {abs(dp_78_h1 - dp_78_h3):.4f} mm/h\n")

    print("-----3.3 CONVERSION DE MAXIMA INTENSIDAD A CAUDAL SOBRE TALCA-----")
    area_talca_m2 = 232.0 * 1000000.0
    metros_lluvia_hora = max_intensidad * 0.001
    volumen_hora_talca = metros_lluvia_hora * area_talca_m2
    print(f"Superficie Talca : {area_talca_m2:.0f} m2")
    print(f"Lamina de agua   : {metros_lluvia_hora:.6f} m/h")
    print(f"Agua caida/hora  : {volumen_hora_talca:.4f} m3/h\n")

    print("-----3.4 TASA DE VARIACION DEL CAUDAL Q'(t) CON h = 1 dia-----")
    t_eval_q = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0]
    h_q = 1.0
    tasas_q = []

    for t in t_eval_q:
        q_menos = buscar_dato(dias_q, caudales, t - h_q)
        q_mas = buscar_dato(dias_q, caudales, t + h_q)
        dq = derivada_central_3puntos(q_menos, q_mas, h_q)
        tasas_q.append(dq)
        print(f"t = {t:2.0f} dias -> Q'({t:.0f}) = ({q_mas:7.2f} - {q_menos:7.2f}) / 2 = {dq:9.4f} (m3/s)/dia")

    max_subida = max(tasas_q)
    dia_subida = t_eval_q[tasas_q.index(max_subida)]
    max_bajada = min(tasas_q)
    dia_bajada = t_eval_q[tasas_q.index(max_bajada)]

    print(f"\nDia de subida mas rapida: t = {dia_subida:.0f} ({max_subida:.4f} (m3/s)/dia)")
    print(f"Dia de bajada mas rapida: t = {dia_bajada:.0f} ({max_bajada:.4f} (m3/s)/dia)")
    for i in range(len(tasas_q) - 1):
        if tasas_q[i] > 0 and tasas_q[i + 1] < 0:
            print(f"Cambio de signo de Q'(t): entre t = {t_eval_q[i]:.0f} y t = {t_eval_q[i+1]:.0f} dias")
