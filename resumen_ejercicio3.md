# Resumen - Sistema Operativo Integrado (Ejercicio 3)

## 📋 Problema
Análisis completo de un sistema operativo con gestión integrada de recursos, procesos, memoria y disco.

## 🔧 Configuración del Sistema
- **Planificación de procesos:** Round Robin (Q=1)
- **Reemplazo de páginas:** Algoritmo OPT
- **Planificación de disco:** SCAN (flanco de subida)

## 📊 Recursos del Sistema
- **Recurso X:** 12 unidades
- **Recurso Y:** 15 unidades  
- **Recurso Z:** 13 unidades

## ✅ Resultados Principales

### 1. Algoritmo del Banquero
| Estado | Resultado |
|--------|-----------|
| **Estado inicial** | **SEGURO** |
| Secuencia segura | P1 → P2 → P3 → P4 |
| **Después de solicitud P2** | **SEGURO** |
| Solicitud P2 (+1X,+1Y,+1Z) | **CONCEDIDA** |

### 2. Planificación Round Robin (Q=1)
| Proceso | Tiempo CPU | Tiempo Servicio (T) | Tiempo Espera (E) | Índice Servicio (I) |
|---------|------------|---------------------|-------------------|---------------------|
| P1 | 12 | 38 | 26 | 0.316 |
| P2 | 13 | 40 | 27 | 0.325 |
| P3 | 9 | 33 | 24 | 0.273 |
| P4 | 6 | 24 | 18 | 0.250 |

### 3. Paginación - Algoritmo OPT
| Métrica | Valor |
|---------|-------|
| Proceso P1 | 6540 KB → 7 páginas |
| Referencias | 12 |
| Fallos | 7 |
| Frecuencia de fallos | 0.583 |
| **Rendimiento** | **41.67%** |

### 4. Planificación de Disco SCAN
| Métrica | Valor |
|---------|-------|
| Posición inicial | 100 |
| Movimiento total | 458 pistas |
| **Longitud media** | **38.17 pistas** |
| **Tiempo total** | **2748 ms** |

## 🔢 Cálculos Clave

### Tiempos CPU (suma recursos máximos):
- P1: 5+3+4 = 12
- P2: 6+4+3 = 13  
- P3: 4+2+3 = 9
- P4: 2+2+2 = 6

### Conversión páginas a pistas:
- Página × 40 = Pista del disco
- Secuencia: [2,4,1,3,2,5,3,6,4,3,5,2] → [80,160,40,120,80,200,120,240,160,120,200,80]

## 📁 Archivos Generados
- `sistema_integrado.py` - Implementación completa
- `generate_sistema_latex.py` - Generador LaTeX
- `reporte_sistema_integrado.tex` - Reporte LaTeX
- `gantt_rr.png` - Diagrama de Gantt
- `resumen_ejercicio3.md` - Este resumen

## 🎯 Conclusiones
1. **Sistema seguro** en ambos estados (inicial y post-solicitud)
2. **Round Robin** distribuye equitativamente el tiempo de CPU
3. **Algoritmo OPT** logra 41.67% de rendimiento en paginación
4. **SCAN** es eficiente con 38.17 pistas de longitud media
5. **Integración exitosa** de todos los componentes del SO