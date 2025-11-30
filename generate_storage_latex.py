from storage_calculation import StorageCalculator

def generate_storage_latex():
    """Generar reporte LaTeX para el cálculo de almacenamiento"""
    
    calculator = StorageCalculator()
    
    # Calcular todos los valores
    capacidad_disco = calculator.calcular_capacidad_disco()
    espacio_total = calculator.calcular_espacio_total_necesario()
    discos_necesarios, _, _ = calculator.calcular_discos_necesarios()
    
    # Valores adicionales para el reporte
    espacio_disponible = discos_necesarios * capacidad_disco
    espacio_sobrante = espacio_disponible - espacio_total
    porcentaje_uso = (espacio_total / espacio_disponible) * 100
    
    latex_content = r"""
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[spanish]{babel}
\usepackage{amsmath}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{geometry}
\usepackage{booktabs}
\usepackage{array}
\usepackage{siunitx}

\geometry{margin=2.5cm}

\title{Cálculo de Almacenamiento para Registros de Población}
\author{Problema 2 - Sistemas Operativos}
\date{\today}

\begin{document}

\maketitle

\section{Enunciado del Problema}

Calcular la cantidad de espacio de almacenamiento (en discos) necesarios para almacenar los registros lógicos de la población de Bolivia al 2024.

\subsection{Datos Proporcionados}

\begin{itemize}
    \item \textbf{Población de Bolivia (2024):} """ + f"{calculator.poblacion_bolivia:,}" + r""" habitantes
    \item \textbf{Tamaño del registro lógico:} """ + f"{calculator.bytes_por_registro}" + r""" bytes
    \item \textbf{Características del disco:}
    \begin{itemize}
        \item Bytes por sector: """ + f"{calculator.bytes_por_sector}" + r"""
        \item Sectores por pista: """ + f"{calculator.sectores_por_pista}" + r"""
        \item Pistas por superficie: """ + f"{calculator.pistas_por_superficie}" + r"""
        \item Superficies útiles: """ + f"{calculator.superficies_utiles}" + r"""
    \end{itemize}
\end{itemize}

\section{Desarrollo de la Solución}

\subsection{Paso 1: Cálculo de la Capacidad por Disco}

La capacidad de almacenamiento de un disco se calcula multiplicando todas sus características:

\begin{align}
\text{Capacidad del disco} &= \text{Bytes/sector} \times \text{Sectores/pista} \times \text{Pistas/superficie} \times \text{Superficies útiles}\\
&= """ + f"{calculator.bytes_por_sector} \\times {calculator.sectores_por_pista} \\times {calculator.pistas_por_superficie} \\times {calculator.superficies_utiles}" + r"""\\
&= """ + f"{capacidad_disco:,}" + r""" \text{ bytes}
\end{align}

\textbf{Conversiones:}
\begin{itemize}
    \item En MB: $\frac{""" + f"{capacidad_disco:,}" + r"""}{1024^2} = """ + f"{capacidad_disco / (1024**2):.2f}" + r"""$ MB
    \item En GB: $\frac{""" + f"{capacidad_disco:,}" + r"""}{1024^3} = """ + f"{capacidad_disco / (1024**3):.3f}" + r"""$ GB
\end{itemize}

\subsection{Paso 2: Cálculo del Espacio Total Necesario}

El espacio total requerido se obtiene multiplicando la población por el tamaño de cada registro:

\begin{align}
\text{Espacio total necesario} &= \text{Población} \times \text{Bytes por registro}\\
&= """ + f"{calculator.poblacion_bolivia:,} \\times {calculator.bytes_por_registro}" + r"""\\
&= """ + f"{espacio_total:,}" + r""" \text{ bytes}
\end{align}

\textbf{Conversiones:}
\begin{itemize}
    \item En MB: $\frac{""" + f"{espacio_total:,}" + r"""}{1024^2} = """ + f"{espacio_total / (1024**2):.2f}" + r"""$ MB
    \item En GB: $\frac{""" + f"{espacio_total:,}" + r"""}{1024^3} = """ + f"{espacio_total / (1024**3):.3f}" + r"""$ GB
\end{itemize}

\subsection{Paso 3: Cálculo de Discos Necesarios}

Para determinar la cantidad de discos necesarios, dividimos el espacio total entre la capacidad por disco y aplicamos la función techo:

\begin{align}
\text{Discos necesarios} &= \left\lceil \frac{\text{Espacio total}}{\text{Capacidad por disco}} \right\rceil\\
&= \left\lceil \frac{""" + f"{espacio_total:,}" + r"""}{""" + f"{capacidad_disco:,}" + r"""} \right\rceil\\
&= \left\lceil """ + f"{espacio_total / capacidad_disco:.6f}" + r""" \right\rceil\\
&= """ + f"{discos_necesarios}" + r""" \text{ discos}
\end{align}

\section{Verificación de Resultados}

\subsection{Análisis de Capacidad}

\begin{table}[h]
\centering
\begin{tabular}{|l|r|}
\hline
\textbf{Concepto} & \textbf{Valor} \\
\hline
Discos necesarios & """ + f"{discos_necesarios}" + r""" \\
\hline
Espacio disponible & """ + f"{espacio_disponible:,}" + r""" bytes \\
\hline
Espacio utilizado & """ + f"{espacio_total:,}" + r""" bytes \\
\hline
Espacio sobrante & """ + f"{espacio_sobrante:,}" + r""" bytes \\
\hline
Porcentaje de uso & """ + f"{porcentaje_uso:.2f}" + r"""\% \\
\hline
\end{tabular}
\caption{Análisis de capacidad de almacenamiento}
\end{table}

\subsection{Interpretación}

\begin{itemize}
    \item Se requieren \textbf{""" + f"{discos_necesarios}" + r""" discos} para almacenar todos los registros de la población boliviana.
    \item El espacio sobrante es de """ + f"{espacio_sobrante / (1024**2):.2f}" + r""" MB, lo que representa un """ + f"{100 - porcentaje_uso:.2f}" + r"""\% de capacidad no utilizada.
    \item La eficiencia de uso del almacenamiento es del """ + f"{porcentaje_uso:.2f}" + r"""\%.
\end{itemize}

\section{Conclusiones}

\begin{enumerate}
    \item Para almacenar los registros de """ + f"{calculator.poblacion_bolivia:,}" + r""" habitantes de Bolivia se necesitan \textbf{""" + f"{discos_necesarios}" + r""" discos}.
    \item Cada disco tiene una capacidad de """ + f"{capacidad_disco / (1024**2):.2f}" + r""" MB.
    \item El espacio total requerido es de """ + f"{espacio_total / (1024**3):.3f}" + r""" GB.
    \item La solución es eficiente con un """ + f"{porcentaje_uso:.2f}" + r"""\% de utilización del espacio disponible.
\end{enumerate}

\end{document}
"""

    # Guardar archivo LaTeX
    with open('c:\\Users\\Eddy\\Desktop\\PracticaN3\\reporte_almacenamiento.tex', 'w', encoding='utf-8') as f:
        f.write(latex_content)
    
    print("Archivo LaTeX generado: reporte_almacenamiento.tex")
    return latex_content

if __name__ == "__main__":
    generate_storage_latex()