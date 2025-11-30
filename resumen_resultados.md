# Resumen de Resultados - Algoritmos de Planificación de Disco

## Datos del Problema
- **Pistas disponibles:** 0 a 50
- **Posición inicial:** Pista 1
- **Tiempo entre cilindros:** 3 ms
- **Peticiones:** 10, 5, 20, 30, 10, 25, 15, 45, 25, 35, 30, 10, 1, 5, 10, 50, 40, 50

## Resultados Comparativos

| Algoritmo | Movimiento Total (pistas) | Longitud Media de Búsqueda (pistas) | Tiempo Total (ms) |
|-----------|---------------------------|-------------------------------------|-------------------|
| **FIFO** | 247 | 13.72 | 741 |
| **LIFO** | 287 | 15.94 | 861 |
| **SSTF** | 49 | 2.72 | 147 |
| **SCAN (subida)** | 49 | 2.72 | 147 |
| **SCAN (bajada)** | 51 | 2.83 | 153 |
| **C-SCAN (subida)** | 49 | 2.72 | 147 |
| **C-SCAN (bajada)** | 96 | 5.33 | 288 |
| **LOOK (subida)** | 49 | 2.72 | 147 |
| **LOOK (bajada)** | 49 | 2.72 | 147 |
| **C-LOOK (subida)** | 49 | 2.72 | 147 |
| **C-LOOK (bajada)** | 94 | 5.22 | 282 |

## Análisis de Resultados

### Mejores Algoritmos (menor movimiento):
1. **SSTF, SCAN (subida), C-SCAN (subida), LOOK (subida/bajada), C-LOOK (subida)**: 49 pistas, 147 ms
2. **SCAN (bajada)**: 51 pistas, 153 ms

### Peores Algoritmos (mayor movimiento):
1. **LIFO**: 287 pistas, 861 ms
2. **FIFO**: 247 pistas, 741 ms

### Observaciones Clave:
- Los algoritmos de elevador (SCAN, LOOK) son muy eficientes para este patrón de peticiones
- SSTF ofrece el mejor rendimiento pero puede causar inanición
- FIFO y LIFO no optimizan el movimiento del cabezal
- Los algoritmos circulares en dirección descendente son menos eficientes debido al patrón de peticiones

## Fórmulas Utilizadas

### Longitud Media de Búsqueda:
```
Longitud Media = Movimiento Total / Número de Peticiones
```

### Tiempo Total de Búsqueda:
```
Tiempo Total = Movimiento Total × Tiempo por Pista (3 ms)
```

## Archivos Generados
- `disk_scheduling.py`: Implementación de todos los algoritmos
- `generate_latex.py`: Generador del reporte LaTeX
- `reporte_disk_scheduling.tex`: Reporte completo en LaTeX
- Gráficos PNG para cada algoritmo
- `resumen_resultados.md`: Este resumen ejecutivo