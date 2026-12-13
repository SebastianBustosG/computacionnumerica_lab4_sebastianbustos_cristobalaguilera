# Evaluación Cálculo Numérico: Sistema frontal de junio 2023 en el Maule

* **Estudiantes:** Sebastián Bustos - Cristóbal Aguilera
* **Asignatura:** Computación Numérica (INF-321)

## Descripción
Aplicación de métodos numéricos de interpolación (Newton, Vandermonde y Lagrange), diferenciación numérica (3 puntos central) e integración por bloques (Newton-Cotes) sobre registros reales de precipitación acumulada en Talca y caudal medio diario del río Maule durante el temporal del 22 al 26 de junio de 2023.

## Estructura del repositorio
```text
computacionnumerica_lab4_sebastianbustos_cristobalaguilera/
├── README.md
├── informe.md
├── requirements.txt
├── .gitignore
├── data/
│   ├── lluvia_talca.csv
│   └── caudal_maule.csv
├── src/
│   ├── p1_newton.py
│   ├── p2_vandermonde_lagrange.py
│   ├── p3_derivacion.py
│   ├── p4_integracion.py
│   └── p5_volumenes.py
└── results/

Cómo ejecutar
Versión de Python: Python 3.10 o superior.

Instalación de dependencias:

Bash
pip install -r requirements.txt
Comandos de ejecución (desde la raíz del proyecto):

Bash
python src/p1_newton.py
python src/p2_vandermonde_lagrange.py
python src/p3_derivacion.py
python src/p4_integracion.py
python src/p5_volumenes.py

Herramientas de IA utilizadas
Google Gemini: Apoyo en la estructuración modular de los scripts en Python, formato de tablas Markdown y redacción técnica del informe (detalle completo en informe.md).
