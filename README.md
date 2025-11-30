# Algoritmos de Planificación de Disco - Práctica N°3

Este proyecto implementa y analiza 11 algoritmos de planificación de disco diferentes, calculando la longitud media de búsqueda y el tiempo total para cada uno.

## 📋 Descripción del Problema

- **Pistas disponibles:** 0 a 50
- **Posición inicial del cabezal:** Pista 1
- **Tiempo entre cilindros:** 3 ms
- **Peticiones:** 10, 5, 20, 30, 10, 25, 15, 45, 25, 35, 30, 10, 1, 5, 10, 50, 40, 50

## 🔧 Algoritmos Implementados

1. **FIFO** (First In First Out)
2. **LIFO** (Last In First Out)
3. **SSTF** (Shortest Seek Time First)
4. **SCAN** (flanco de subida y bajada)
5. **C-SCAN** (flanco de subida y bajada)
6. **LOOK** (flanco de subida y bajada)
7. **C-LOOK** (flanco de subida y bajada)

## 📊 Resultados Principales

| Algoritmo | Movimiento Total | Longitud Media | Tiempo Total |
|-----------|------------------|----------------|--------------|
| SSTF | 49 pistas | 2.72 pistas | 147 ms |
| SCAN (subida) | 49 pistas | 2.72 pistas | 147 ms |
| LOOK (subida/bajada) | 49 pistas | 2.72 pistas | 147 ms |
| FIFO | 247 pistas | 13.72 pistas | 741 ms |
| LIFO | 287 pistas | 15.94 pistas | 861 ms |

## 🚀 Uso

```bash
# Ejecutar análisis completo
python disk_scheduling.py

# Generar reporte LaTeX
python generate_latex.py

# Compilar PDF (requiere LaTeX)
pdflatex reporte_disk_scheduling.tex
```

## 📁 Estructura del Proyecto

```
PracticaN3/
├── disk_scheduling.py          # Implementación de algoritmos
├── generate_latex.py           # Generador de reporte LaTeX
├── reporte_disk_scheduling.tex # Reporte completo en LaTeX
├── reporte_disk_scheduling.pdf # Reporte compilado
├── resumen_resultados.md       # Resumen ejecutivo
├── *.png                       # Gráficos de cada algoritmo
└── README.md                   # Este archivo
```

## 📈 Gráficos Generados

El proyecto genera automáticamente gráficos PNG que muestran el movimiento del brazo del disco para cada algoritmo:

- `fifo.png` - Algoritmo FIFO
- `sstf.png` - Algoritmo SSTF
- `scan_subida.png` - SCAN ascendente
- `look_bajada.png` - LOOK descendente
- Y más...

## 🛠️ Requisitos

- Python 3.x
- matplotlib
- numpy
- LaTeX (para compilar el PDF)

## 📝 Instalación

```bash
pip install matplotlib numpy
```

## 🎯 Características

- ✅ Implementación completa de 11 algoritmos
- ✅ Cálculo automático de métricas
- ✅ Generación de gráficos
- ✅ Reporte LaTeX profesional
- ✅ Análisis comparativo detallado

## 📖 Documentación

El reporte completo en PDF incluye:
- Análisis detallado de cada algoritmo
- Gráficos del movimiento del brazo
- Tabla comparativa de resultados
- Conclusiones y recomendaciones

## 👨‍💻 Autor

Práctica de Sistemas Operativos - Algoritmos de Planificación de Disco

## 📄 Licencia

Este proyecto es de uso académico.