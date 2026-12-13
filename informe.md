# Informe Laboratorio 4: Sistema frontal de junio 2023 en el Maule

* **Asignatura:** Computación Numérica (INF-321)
* **Integrantes:** Sebastián Bustos - Cristóbal Aguilera
* **Fecha:** Diciembre 2026

---

## Pregunta 1: Recuperar el dato perdido (Interpolación de Newton)

### 1.1. Tabla de diferencias divididas hasta orden 4

Considerando los 5 nodos no equiespaciados $S = \{39, 42, 45, 51, 54\}\text{ h}$ y sus respectivos registros de precipitación acumulada $P(t)$ de la Tabla 1, se aplica la relación de recurrencia:

$$f[x_i, \dots, x_{i+j}] = \frac{f[x_{i+1}, \dots, x_{i+j}] - f[x_i, \dots, x_{i+j-1}]}{x_{i+j} - x_i}$$

| $i$ | $x_i\text{ [h]}$ | $f[x_i]\text{ [mm]}$ | Orden 1 $[\text{mm/h}]$ | Orden 2 $[\text{mm/h}^2]$ | Orden 3 $[\text{mm/h}^3]$ | Orden 4 $[\text{mm/h}^4]$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0 | 39 | 74.4000 | 0.9000 | -0.0778 | 0.0213 | -0.0024 |
| 1 | 42 | 77.1000 | 0.4333 | 0.1778 | -0.0145 | — |
| 2 | 45 | 78.4000 | 2.0333 | 0.0037 | — | — |
| 3 | 51 | 90.6000 | 2.0667 | — | — | — |
| 4 | 54 | 96.8000 | — | — | — | — |

**Interpretación:** La tabla refleja una aceleración marcada de la precipitación acumulada a partir de $t = 45\text{ h}$, donde las pendientes de primer orden suben desde $0.4333\text{ mm/h}$ a más de $2.0333\text{ mm/h}$.

---

### 1.2. Elección de fórmula y estimación de $P(48)$

* **Cercanía a los extremos:** La distancia de $t = 48\text{ h}$ al nodo inicial $x_0 = 39\text{ h}$ es $\vert{}48 - 39\vert{} = 9.0\text{ h}$, mientras que al nodo final $x_4 = 54\text{ h}$ es $\vert{}48 - 54\vert{} = 6.0\text{ h}$. Al estar más cerca del extremo superior, corresponde utilizar la **fórmula regresiva de Newton**:

$$N_4(t) = f[x_4] + f[x_3, x_4](t - x_4) + f[x_2, x_3, x_4](t - x_4)(t - x_3) + f[x_1, \dots, x_4](t - x_4)(t - x_3)(t - x_2) + f[x_0, \dots, x_4](t - x_4)(t - x_3)(t - x_2)(t - x_1)$$

* **Reemplazo de valores para $t = 48\text{ h}$:**

$$N_4(48) = 96.8000 + (2.0667)(48 - 54) + (0.0037)(48 - 54)(48 - 51) + (-0.0145)(48 - 54)(48 - 51)(48 - 45) + (-0.0024)(48 - 54)(48 - 51)(48 - 45)(48 - 42)$$

$$N_4(48) = 96.8000 - 12.4000 + 0.0667 - 0.7833 - 0.7733 = 82.9100\text{ mm}$$

* **¿Cambiaría el resultado si se usara la fórmula progresiva?** **No.** Al evaluar la fórmula progresiva se obtiene exactamente el mismo valor ($82.9100\text{ mm}$), ya que por el teorema de unicidad existe un único polinomio interpolador de grado $\le 4$ que pasa por los 5 nodos dados; ambas fórmulas son reordenamientos algebraicos del mismo polinomio.

---

### 1.3. Estimación del error agregando $t = 57\text{ h}$

Incorporando el nodo adicional $x_5 = 57\text{ h}$ ($P(57) = 102.2000\text{ mm}$), la diferencia dividida de orden 5 es $f[x_0, \dots, x_5] = 0.000171\text{ mm/h}^5$ ($0.0002\text{ mm/h}^5$ a 4 decimales). Aplicando la fórmula del error de interpolación:

$$R_4(t) \approx f[x_0, x_1, x_2, x_3, x_4, x_5] \prod_{i=0}^{4} (t - x_i)$$

$$R_4(48) \approx (0.00017147) \cdot (48 - 39)(48 - 42)(48 - 45)(48 - 51)(48 - 54)$$

$$R_4(48) \approx (0.00017147) \cdot (9)(6)(3)(-3)(-6) = (0.00017147) \cdot (2916.0000) = 0.5000\text{ mm}$$

**Interpretación:** El término corrector de quinto orden estima una desviación de $0.5000\text{ mm}$ respecto al polinomio de grado 4.

---

### 1.4. Comparación con el dato real ($P(48) = 82.4000\text{ mm}$)

* **Error real (con signo):** $E_{\text{real}} = P_{\text{real}}(48) - N_4(48) = 82.4000 - 82.9100 = -0.5100\text{ mm}$
* **Error absoluto:** $\vert{}E_{\text{real}}\vert{} = \vert{}82.4000 - 82.9100\vert{} = 0.5100\text{ mm}$
* **Error relativo:** $E_{\text{rel}} = \frac{0.5100}{82.4000} \times 100\% = 0.6189\%$

**Análisis de magnitud, signo e hipótesis:**
* **Magnitud y signo:** En magnitud, el error estimado ($0.5000\text{ mm}$) predice con gran precisión el error real ($0.5100\text{ mm}$), difiriendo en apenas $0.0100\text{ mm}$. Sin embargo, tienen **signos opuestos** ($+0.5000\text{ mm}$ frente a $-0.5100\text{ mm}$), debido a que el polinomio sobreestimó la lluvia al proyectar la fuerte pendiente del tramo $[45, 51]\text{ h}$.
* **Hipótesis incumplida:** La fórmula teórica del error exige que la función sea continua y diferenciable hasta orden 5 ($P \in C^5$). La lluvia acumulada es un registro discreto de un proceso atmosférico que presenta cambios bruscos de intensidad ("quiebres" en la pendiente), por lo que sus derivadas superiores no son continuas ni constantes en el intervalo.

---

## Pregunta 2: ¿Cuándo y cuánto fue el peak de la crecida? (Vandermonde y Lagrange)

### 2.1. Sistema $4 \times 4$ de Vandermonde y coeficientes de $P_3(t)$

Con los nodos $S = \{0, 1, 2, 3\}\text{ días}$ y caudales $Q = \{1072.9900, 3442.5000, 5481.7700, 5210.9500\}\text{ m}^3/\text{s}$, el sistema $AX = B$ para $P_3(t) = a_3 t^3 + a_2 t^2 + a_1 t + a_0$ es:

$$\begin{bmatrix} 0.0 & 0.0 & 0.0 & 1.0 \\ 1.0 & 1.0 & 1.0 & 1.0 \\ 8.0 & 4.0 & 2.0 & 1.0 \\ 27.0 & 9.0 & 3.0 & 1.0 \end{bmatrix} \begin{bmatrix} a_3 \\ a_2 \\ a_1 \\ a_0 \end{bmatrix} = \begin{bmatrix} 1072.9900 \\ 3442.5000 \\ 5481.7700 \\ 5210.9500 \end{bmatrix}$$

Resolviendo mediante eliminación gaussiana con pivoteo parcial se obtienen los coeficientes:
* $a_3 = -329.9750\text{ m}^3/(\text{s}\cdot\text{día}^3)$
* $a_2 = 824.8050\text{ m}^3/(\text{s}\cdot\text{día}^2)$
* $a_1 = 1874.6800\text{ m}^3/(\text{s}\cdot\text{día})$
* $a_0 = 1072.9900\text{ m}^3/\text{s}$

$$P_3(t) = -329.9750t^3 + 824.8050t^2 + 1874.6800t + 1072.9900\text{ [m}^3/\text{s]}$$

---

### 2.2. Polinomio de Lagrange y verificación en $t = 2.5\text{ días}$

La forma de Lagrange $L_3(t) = \sum_{i=0}^{3} Q(t_i) \prod_{j \neq i} \frac{t - t_j}{t_i - t_j}$ es:

$$L_3(t) = 1072.9900\frac{(t-1)(t-2)(t-3)}{-6} + 3442.5000\frac{t(t-2)(t-3)}{2} + 5481.7700\frac{t(t-1)(t-3)}{-2} + 5210.9500\frac{t(t-1)(t-2)}{6}$$

* **Evaluación en $t = 2.5\text{ días}$:**
  * **Vandermonde:** $P_3(2.5) = -329.9750(15.6250) + 824.8050(6.2500) + 1874.6800(2.5000) + 1072.9900 = 5758.8619\text{ m}^3/\text{s}$
  * **Lagrange:** $L_3(2.5) = -67.0619 - 537.8906 + 2569.5797 + 3794.2347 = 5758.8619\text{ m}^3/\text{s}$

**Interpretación:** Ambas representaciones entregan exactamente el mismo caudal ($5758.8619\text{ m}^3/\text{s}$, diferencia numérica de $1.82 \times 10^{-12}\text{ m}^3/\text{s}$), confirmando la equivalencia del polinomio interpolador.

---

### 2.3. Derivada $P_3'(t) = 0$ y peak de crecida

Derivando $P_3(t)$ e igualando a cero:

$$P_3'(t) = -989.9250t^2 + 1649.6100t + 1874.6800 = 0$$

Aplicando la fórmula cuadrática $t = \frac{-1649.6100 \pm \sqrt{1649.6100^2 - 4(-989.9250)(1874.6800)}}{2(-989.9250)}$ se obtienen dos raíces:
* $t_1 = -0.7755\text{ días}$
* $t_2 = 2.4419\text{ días}$

* **Elección física:** Se selecciona **$t^* = 2.4419\text{ días}$** porque se encuentra dentro del dominio físico de la crecida $[0, 3]\text{ días}$, mientras que $t_1 = -0.7755\text{ días}$ corresponde a un instante previo al temporal fuera del rango de ajuste.
* **Caudal máximo:** $P_3(2.4419) = 5764.2986\text{ m}^3/\text{s}$
* **Fecha y hora aproximada:** Como $t = 2$ corresponde al 24 de junio a las 00:00 hrs y $0.4419\text{ días} \times 24\text{ h/día} = 10.6056\text{ h}$, el peak ocurrió el **24 de junio de 2023 a las 10:36 hrs**.

---

### 2.4. Comparación con polinomio de grado 2 ($S = \{1, 2, 3\}$)

Ajustando $P_2(t) = b_2 t^2 + b_1 t + b_0$ sobre $\{1, 2, 3\}$ se obtiene $P_2(t) = -1155.0450t^2 + 5504.4050t - 906.8600$:

* **Instante del peak cuadrático:** $t^* = -\frac{5504.4050}{2(-1155.0450)} = 2.3828\text{ días}$ (**24 de junio de 2023 a las 09:11 hrs**).
* **Caudal máximo cuadrático:** $P_2(2.3828) = 5650.9958\text{ m}^3/\text{s}$.

| Modelo | $t^*\text{ [días]}$ | Fecha y hora | Caudal peak $[\text{m}^3/\text{s}]$ | Tipo de cálculo |
| :--- | :---: | :---: | :---: | :---: |
| Cúbico $P_3(t)$ | 2.4419 | 24 jun, 10:36 hrs | 5764.2986 | Interpolación ($t^* \in [0, 3]$) |
| Cuadrático $P_2(t)$ | 2.3828 | 24 jun, 09:11 hrs | 5650.9958 | Interpolación ($t^* \in [1, 3]$) |

**Interpretación:** El polinomio cúbico estima un peak $113.3027\text{ m}^3/\text{s}$ superior y desplazado $1\text{ hora y } 25\text{ minutos}$ más tarde que el cuadrático, capturando mejor la asimetría del hidrograma. Ambos cálculos corresponden a **interpolación** porque los instantes $t^*$ caen dentro de sus respectivos intervalos de nodos.

---

## Pregunta 3: Tasas de variación (Diferenciación numérica)

### 3.1. Intensidad de lluvia $P'(t)$ con fórmula central de 3 puntos ($h = 3\text{ h}$)

Utilizando $P'(t) \approx \frac{P(t + h) - P(t - h)}{2h}$ con $2h = 6.0\text{ h}$:

| $t\text{ [h]}$ | Fórmula aplicada $\frac{P(t+3) - P(t-3)}{6}$ | $P'(t)\text{ [mm/h]}$ |
| :---: | :---: | :---: |
| 6 | $\frac{23.6000 - 1.4000}{6.0000}$ | 3.7000 |
| 18 | $\frac{53.0000 - 36.7000}{6.0000}$ | 2.7167 |
| 30 | $\frac{70.7000 - 55.8000}{6.0000}$ | 2.4833 |
| 54 | $\frac{102.2000 - 90.6000}{6.0000}$ | 1.9333 |
| 78 | $\frac{149.7000 - 122.7000}{6.0000}$ | 4.5000 |

**Interpretación:** La lluvia alcanzó su mayor intensidad en **$t = 78\text{ h}$** (25 de junio a las 06:00 hrs) con una tasa de **$4.5000\text{ mm/h}$**.

---

### 3.2. Comparación en $t = 78\text{ h}$ con $h = 1\text{ h}$ vs $h = 3\text{ h}$

* **Cálculo con $h = 1\text{ h}$** (usando $P(77) = 141.5000\text{ mm}$ y $P(79) = 148.7000\text{ mm}$):

$$P'(78) \approx \frac{148.7000 - 141.5000}{2(1.0000)} = 3.6000\text{ mm/h}$$

* **Comparación:** El valor con $h = 1\text{ h}$ ($3.6000\text{ mm/h}$) es $0.9000\text{ mm/h}$ menor que el obtenido con $h = 3\text{ h}$ ($4.5000\text{ mm/h}$).
* **¿Cuál representa mejor la intensidad a las 06:00 del 25 de junio?** **El cálculo con $h = 1\text{ h}$ ($3.6000\text{ mm/h}$).** El error de truncamiento de la fórmula central es de orden $O(h^2)$, por lo que reducir el paso de $3\text{ h}$ a $1\text{ h}$ disminuye el error teórico en un factor de 9 y evita promediar el pulso de lluvia torrencial ocurrido entre $t = 75\text{ h}$ y $t = 77\text{ h}$ (donde cayeron $18.8000\text{ mm}$ en dos horas).

---

### 3.3. Conversión de máxima intensidad a caudal sobre Talca

Con $i_{\max} = 4.5000\text{ mm/h} = 0.0045\text{ m/h}$ y superficie $A = 232\text{ km}^2 = 232\,000\,000.0000\text{ m}^2$:

$$Q_{\text{lluvia}} = 0.0045\text{ m/h} \times 232\,000\,000.0000\text{ m}^2 = 1\,044\,000.0000\text{ m}^3/\text{h}$$

**Interpretación:** Durante el pulso más intenso cayeron más de un millón de metros cúbicos de agua por hora sobre la superficie de la comuna.

---

### 3.4. Tasa de variación del caudal $Q'(t)$ con $h = 1\text{ día}$

Aplicando $Q'(t) \approx \frac{Q(t+1) - Q(t-1)}{2(1.0000)}$:

| $t\text{ [días]}$ | Fecha | Fórmula aplicada $\frac{Q(t+1) - Q(t-1)}{2}$ | $Q'(t)\text{ [(m}^3/\text{s)/día]}$ |
| :---: | :---: | :---: | :---: |
| 1 | 23 jun | $\frac{5481.7700 - 1072.9900}{2.0000}$ | 2204.3900 |
| 2 | 24 jun | $\frac{5210.9500 - 3442.5000}{2.0000}$ | 884.2250 |
| 3 | 25 jun | $\frac{3530.8300 - 5481.7700}{2.0000}$ | -975.4700 |
| 4 | 26 jun | $\frac{2414.4600 - 5210.9500}{2.0000}$ | -1398.2450 |
| 5 | 27 jun | $\frac{1980.5300 - 3530.8300}{2.0000}$ | -775.1500 |
| 6 | 28 jun | $\frac{1658.5900 - 2414.4600}{2.0000}$ | -377.9350 |
| 7 | 29 jun | $\frac{1457.8100 - 1980.5300}{2.0000}$ | -261.3600 |

* **Subida más rápida:** Día **$t = 1$** (23 de junio) con $+2204.3900\text{ (m}^3/\text{s})/\text{día}$.
* **Bajada más rápida:** Día **$t = 4$** (26 de junio) con $-1398.2450\text{ (m}^3/\text{s})/\text{día}$.
* **Cambio de signo y relación con el peak:** $Q'(t)$ cambia de positivo ($+884.2250$) a negativo ($-975.4700$) **entre $t = 2$ y $t = 3\text{ días}$**. Por el criterio de la primera derivada, este cambio de signo confirma que el máximo caudal ($Q'(t^*) = 0$) se ubica en dicho intervalo, coincidiendo con $t^* = 2.4419\text{ días}$ obtenido en la Pregunta 2.

---

## Pregunta 4: ¿Cuántos metros cúbicos evacuó el Maule? (Integración de Newton-Cotes)

Integrando $V = \int_{0}^{12} Q(t)\,dt$ con $h = 1\text{ día} = 86\,400.0000\text{ s}$ y dividiendo por $10^6$ para expresar en millones de metros cúbicos ($\text{Mm}^3$):

### 4.1 a 4.4. Resultados por regla de integración

| Inciso | Regla de Newton-Cotes | Bloques aplicados | Volumen $[\text{m}^3]$ | Volumen $[\text{Mm}^3]$ |
| :---: | :--- | :---: | :---: | :---: |
| **4.1** | Trapecio compuesta | 12 tramos de 1 día | 2\,652\,254\,928.0000 | **2652.2549** |
| **4.2** | Simpson $1/3$ | 6 bloques ($[0,2], \dots, [10,12]$) | 2\,666\,129\,184.0000 | **2666.1292** |
| **4.3** | Simpson $3/8$ | 4 bloques ($[0,3], \dots, [9,12]$) | 2\,666\,214\,792.0000 | **2666.2148** |
| **4.4** | Cerrada $n = 4$ (Boole) | 3 bloques ($[0,4], [4,8], [8,12]$) | 2\,659\,963\,276.8000 | **2659.9633** |

* **Fórmulas utilizadas:**
  * **Trapecio:** $V = \frac{h}{2}\sum_{i=0}^{11}[Q(t_i) + Q(t_{i+1})] = 2652.2549\text{ Mm}^3$
  * **Simpson $1/3$:** $V = \frac{h}{3}\sum_{k=0}^{5}[Q(t_{2k}) + 4Q(t_{2k+1}) + Q(t_{2k+2})] = 2666.1292\text{ Mm}^3$
  * **Simpson $3/8$:** $V = \frac{3h}{8}\sum_{k=0}^{3}[Q(t_{3k}) + 3Q(t_{3k+1}) + 3Q(t_{3k+2}) + Q(t_{3k+3})] = 2666.2148\text{ Mm}^3$
  * **Newton-Cotes $n=4$:** $V = \frac{2h}{45}\sum_{k=0}^{2}[7Q(t_{4k}) + 32Q(t_{4k+1}) + 12Q(t_{4k+2}) + 32Q(t_{4k+3}) + 7Q(t_{4k+4})] = 2659.9633\text{ Mm}^3$

---

### 4.5. Exceso de volumen y comparación con el embalse Colbún

* **Volumen base sin temporal (12 días a $268.1500\text{ m}^3/\text{s}$):**

$$V_{\text{base}} = \frac{268.1500\text{ m}^3/\text{s} \times (12 \times 86\,400.0000\text{ s})}{10^6} = 278.0179\text{ Mm}^3$$

* **Exceso evacuado (usando Simpson $1/3$):**

$$V_{\text{exceso}} = 2666.1292\text{ Mm}^3 - 278.0179\text{ Mm}^3 = 2388.1113\text{ Mm}^3$$

* **Porcentaje respecto a la capacidad del embalse Colbún ($1544.0000\text{ Mm}^3$):**

$$\text{Porcentaje} = \frac{2388.1113\text{ Mm}^3}{1544.0000\text{ Mm}^3} \times 100\% = 154.6704\%$$

**Interpretación:** Solo el agua adicional aportada por el temporal en 12 días ($2388.1113\text{ Mm}^3$) equivale a **1.5467 veces** la capacidad máxima total del embalse Colbún.

---

## Pregunta 5: Metros cúbicos llovidos sobre Talca y análisis crítico

### 5.1. Volumen total llovido sobre Talca en 4 días

Con $P(96) = 155.8000\text{ mm} = 0.1558\text{ m}$ y superficie $A = 232\text{ km}^2 = 232\,000\,000.0000\text{ m}^2$:

$$V_{\text{lluvia}} = 0.1558\text{ m} \times 232\,000\,000.0000\text{ m}^2 = 36\,145\,600.0000\text{ m}^3$$

* **Equivalente en piscinas olímpicas ($2500.0000\text{ m}^3$):**

$$N_{\text{piscinas}} = \frac{36\,145\,600.0000\text{ m}^3}{2500.0000\text{ m}^3} = 14\,458.2400\text{ piscinas olímpicas}$$

**Interpretación:** En 4 días cayeron más de $36.14\text{ millones de m}^3$ de agua sobre Talca, volumen suficiente para llenar $14\,458.2400$ piscinas olímpicas.

---

### 5.2. Lluvia diaria del 23 y 24 de junio (Estimada vs Real)

Sabiendo que $P(24) = 54.6000\text{ mm}$ y $P(72) = 114.8000\text{ mm}$:

| Escenario | $P(48)\text{ [mm]}$ | Lluvia 23 jun ($P(48)-P(24)$) | Lluvia 24 jun ($P(72)-P(48)$) |
| :--- | :---: | :---: | :---: |
| **Con $P(48)$ estimado** | 82.9100 | 28.3100 mm | 31.8900 mm |
| **Con $P(48)$ real** | 82.4000 | 27.8000 mm | 32.4000 mm |
| **Variación absoluta** | 0.5100 | $-0.5100\text{ mm}$ | $+0.5100\text{ mm}$ |

**Interpretación:** Al usar el dato real, la lluvia del 23 de junio disminuye en $0.5100\text{ mm}$ y la del 24 de junio aumenta exactamente en $0.5100\text{ mm}$, manteniéndose inalterada la acumulación conjunta de ambos días ($60.2000\text{ mm}$).

---

### 5.3. Relación con el Teorema Fundamental del Cálculo

Dado que la intensidad de precipitación $i(t)$ se define como la tasa instantánea de cambio de la lluvia acumulada ($i(t) = P'(t)$), el **Teorema Fundamental del Cálculo** establece que la integral definida de la tasa recupera la variación neta del acumulado:

$$\int_{0}^{96} i(t)\,dt = \int_{0}^{96} P'(t)\,dt = P(96) - P(0)$$

Esto conecta directamente las dos operaciones centrales del laboratorio: en la **Pregunta 3** aplicamos diferenciación numérica sobre $P(t)$ y $Q(t)$ para obtener tasas de variación instantáneas ($i(t)$ y $Q'(t)$), mientras que en la **Pregunta 4** realizamos el proceso inverso mediante integración numérica de la tasa de flujo $Q(t)$ para obtener el volumen total acumulado $V$.

---

### 5.4. Confiabilidad de los volúmenes de la Pregunta 4

Los resultados más confiables son **Simpson 1/3 ($2666.1292\text{ Mm}^3$)** y **Simpson 3/8 ($2666.2148\text{ Mm}^3$)**, que coinciden dentro del $0.003\%$. Aunque la regla cerrada de Boole ($n=4$) tiene un orden de error teórico superior ($O(h^6)$ frente a $O(h^4)$ de Simpson), la Tabla 2 contiene promedios diarios con quiebres abruptos y no una función suave de clase $C^6$, lo que hace que polinomios de grado 4 introduzcan oscilaciones locales de Runge. Simpson 1/3 logra el mejor equilibrio entre precisión y estabilidad numérica.

---

## Prompts utilizados

| N° | Pregunta e inciso | Herramienta y modelo | Prompt (textual) | Qué se usó de la respuesta | Cómo lo verifiqué |
| :---: | :---: | :--- | :--- | :--- | :--- |
| 1 | P1.1 – P1.4 | Gemini | *"¿Cómo puedo programar una tabla de diferencias divididas de orden 4 en Python usando solo listas y ciclos for anidados sin librerías externas, y cómo evaluar la fórmula regresiva de Newton?"* | La lógica de índices `tabla[i+1][j-1] - tabla[i][j-1]` y el ciclo multiplicativo para evaluar el polinomio desde el extremo superior. | Contrasté el valor obtenido ($82.9100\text{ mm}$) usando `np.polyfit` y `np.polyval`, y comprobé a mano las diferencias de orden 1 y 2. |
| 2 | P2.1 – P2.4 | Gemini | *"¿Cómo planteo la matriz de Vandermonde de 4x4 en Python para un polinomio cúbico y cómo convierto una fracción de días (2.4419) a fecha y hora exacta?"* | La construcción de potencias decrecientes para Vandermonde y la función auxiliar con `math.floor` para transformar decimales de día a horas y minutos. | Resolví el sistema con `np.linalg.solve` para validar los coeficientes y verifiqué que Lagrange diera el mismo caudal en $t=2.5$ ($5758.8619\text{ m}^3/\text{s}$). |
| 3 | P3.1 – P3.4 | Gemini | *"En diferenciación numérica central de 3 puntos, ¿por qué cambia tanto la intensidad P'(78) al pasar de h=3 a h=1 y cómo afecta el error de truncamiento O(h²)?"* | La explicación teórica sobre el suavizado de picos locales cuando el paso $h$ es mayor y la reducción del error en un factor de $9$ al usar $h=1\text{ h}$. | Calculé manualmente con calculadora $(148.7 - 141.5)/2 = 3.6000\text{ mm/h}$ y $(149.7 - 122.7)/6 = 4.5000\text{ mm/h}$. |
| 4 | P4.1 – P4.5 | Gemini | *"¿Cuáles son los pesos exactos de la regla cerrada de Newton-Cotes para n=4 (Boole) y cómo se agrupan los 12 tramos en 3 bloques de 4?"* | Los coeficientes $(2h/45)[7, 32, 12, 32, 7]$ y el salto de índice `range(0, len(y) - 1, 4)` para recorrer los bloques sin solapamiento. | Verifiqué que los extremos de cada bloque (`t=0, 4, 8, 12`) coincidieran con los nodos del CSV y comparé el volumen con Simpson $1/3$ y $3/8$. |
| 5 | P5.1 – P5.4 | Gemini | *"¿Cómo estructuro en Markdown las tablas de resultados de caudales y volúmenes para que mantengan 4 decimales y unidades claras en el informe?"* | El formato de alineación de columnas en Markdown (`:---:`) y la organización por incisos con fórmula, reemplazo e interpretación. | Revisé cifra por cifra que los valores transcritos en las tablas coincidieran exactamente con la salida en consola de los 5 scripts. |

**Nota sobre verificación y límites de la IA (Criterio H2):** En una primera sugerencia, el modelo propuso leer los archivos CSV mediante `csv.DictReader` y calcular la interpolación directamente con funciones de `NumPy`. Se descartó ese enfoque porque la rúbrica prohíbe reemplazar los métodos numéricos con librerías (Criterio T8), reescribiendo la lectura de datos con listas básicas (`split(",")`) y programando cada algoritmo desde cero.
