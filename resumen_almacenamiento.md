# Resumen - Cálculo de Almacenamiento para Población de Bolivia

## 📋 Problema
Calcular la cantidad de discos necesarios para almacenar los registros de la población de Bolivia (2024).

## 📊 Datos del Problema
- **Población de Bolivia (2024):** 12,413,871 habitantes
- **Tamaño del registro:** 330 bytes por habitante
- **Características del disco:**
  - Bytes por sector: 512
  - Sectores por pista: 96
  - Pistas por superficie: 110
  - Superficies útiles: 8

## 🔢 Cálculos Paso a Paso

### 1. Capacidad por Disco
```
Capacidad = 512 × 96 × 110 × 8 = 43,253,760 bytes
Capacidad = 41.25 MB = 0.040 GB
```

### 2. Espacio Total Necesario
```
Espacio total = 12,413,871 × 330 = 4,096,577,430 bytes
Espacio total = 3,906.80 MB = 3.815 GB
```

### 3. Discos Necesarios
```
Discos = ⌈4,096,577,430 ÷ 43,253,760⌉
Discos = ⌈94.710320⌉ = 95 discos
```

## ✅ Resultado Final

| Concepto | Valor |
|----------|-------|
| **Discos necesarios** | **95 discos** |
| Espacio disponible | 4,109,107,200 bytes |
| Espacio utilizado | 4,096,577,430 bytes |
| Espacio sobrante | 12,529,770 bytes (11.95 MB) |
| Porcentaje de uso | 99.70% |

## 📝 Conclusiones
1. Se requieren **95 discos** para almacenar todos los registros
2. Cada disco almacena aproximadamente 130,672 registros
3. La eficiencia de uso es del 99.70% (muy eficiente)
4. El espacio sobrante es mínimo (11.95 MB)

## 📁 Archivos Generados
- `storage_calculation.py` - Programa de cálculo
- `generate_storage_latex.py` - Generador LaTeX
- `reporte_almacenamiento.tex` - Reporte LaTeX
- `reporte_almacenamiento.pdf` - Reporte compilado
- `resumen_almacenamiento.md` - Este resumen