from disk_scheduling import DiskScheduling

def generate_latex_report():
    """Generar reporte completo en LaTeX"""
    
    # Datos del problema
    requests = [10, 5, 20, 30, 10, 25, 15, 45, 25, 35, 30, 10, 1, 5, 10, 50, 40, 50]
    initial_position = 1
    
    # Ejecutar algoritmos
    scheduler = DiskScheduling(requests, initial_position)
    results = scheduler.run_all_algorithms()
    
    latex_content = r"""
\documentclass[12pt,a4paper]{article}
\usepackage[utf8]{inputenc}
\usepackage[spanish]{babel}
\usepackage{amsmath}
\usepackage{amsfonts}
\usepackage{amssymb}
\usepackage{graphicx}
\usepackage{geometry}
\usepackage{booktabs}
\usepackage{array}
\usepackage{longtable}
\usepackage{float}

\geometry{margin=2cm}

\title{Algoritmos de Planificación de Disco}
\author{Práctica N°3}
\date{\today}

\begin{document}

\maketitle

\section{Enunciado del Problema}

Consideramos un disco que tiene acceso a las pistas que van desde la 0 hasta la 50. Se debe calcular la longitud media de búsqueda y el tiempo de búsqueda total para cada algoritmo, si el tiempo que se tarda en mover el cabezal de una pista a la siguiente es de 3 ms.

\subsection{Datos del Problema}
\begin{itemize}
    \item \textbf{Pistas disponibles:} 0 a 50
    \item \textbf{Posición inicial del cabezal:} Pista 1
    \item \textbf{Tiempo entre cilindros:} 3 ms
    \item \textbf{Peticiones:} """ + str(requests).replace('[', '').replace(']', '') + r"""
\end{itemize}

\section{Resultados por Algoritmo}

"""

    # Generar tabla resumen
    latex_content += r"""
\subsection{Tabla Resumen de Resultados}

\begin{longtable}{|l|c|c|c|}
\hline
\textbf{Algoritmo} & \textbf{Movimiento Total} & \textbf{Longitud Media} & \textbf{Tiempo Total} \\
\textbf{} & \textbf{(pistas)} & \textbf{de Búsqueda (pistas)} & \textbf{(ms)} \\
\hline
"""

    for algorithm, data in results.items():
        latex_content += f"{algorithm} & {data['total_movement']} & {data['avg_seek_length']:.2f} & {data['total_time']} \\\\\n\\hline\n"

    latex_content += r"""
\end{longtable}

"""

    # Generar sección detallada para cada algoritmo
    for algorithm, data in results.items():
        safe_name = algorithm.replace(' ', '_').replace('(', '').replace(')', '').lower()
        
        latex_content += f"""
\\subsection{{{algorithm}}}

\\textbf{{Secuencia de acceso:}} {str(data['sequence']).replace('[', '').replace(']', '')}

\\textbf{{Cálculos:}}
\\begin{{itemize}}
    \\item Movimiento total: {data['total_movement']} pistas
    \\item Longitud media de búsqueda: $\\frac{{{data['total_movement']}}}{{{len(requests)}}} = {data['avg_seek_length']:.2f}$ pistas
    \\item Tiempo total de búsqueda: ${data['total_movement']} \\times 3 = {data['total_time']}$ ms
\\end{{itemize}}

\\begin{{figure}}[H]
    \\centering
    \\includegraphics[width=0.8\\textwidth]{{{safe_name}.png}}
    \\caption{{Movimiento del brazo del disco - {algorithm}}}
    \\label{{fig:{safe_name}}}
\\end{{figure}}

"""

    # Análisis comparativo
    latex_content += r"""
\section{Análisis Comparativo}

\subsection{Mejor Rendimiento}
"""
    
    # Encontrar el mejor algoritmo
    best_algorithm = min(results.items(), key=lambda x: x[1]['total_movement'])
    worst_algorithm = max(results.items(), key=lambda x: x[1]['total_movement'])
    
    latex_content += f"""
El algoritmo con mejor rendimiento es \\textbf{{{best_algorithm[0]}}} con un movimiento total de {best_algorithm[1]['total_movement']} pistas y un tiempo total de {best_algorithm[1]['total_time']} ms.

El algoritmo con peor rendimiento es \\textbf{{{worst_algorithm[0]}}} con un movimiento total de {worst_algorithm[1]['total_movement']} pistas y un tiempo total de {worst_algorithm[1]['total_time']} ms.

\\subsection{{Observaciones}}
\\begin{{itemize}}
    \\item Los algoritmos SCAN y LOOK tienden a ser más eficientes que FIFO y LIFO
    \\item C-SCAN y C-LOOK proporcionan tiempos de respuesta más uniformes
    \\item SSTF puede sufrir de inanición pero es eficiente en términos de movimiento total
\\end{{itemize}}

\\section{{Conclusiones}}

Los algoritmos de planificación de disco muestran diferentes comportamientos según el patrón de peticiones. En este caso particular:

\\begin{{enumerate}}
    \\item Los algoritmos basados en elevador (SCAN, LOOK) muestran un buen balance entre eficiencia y equidad
    \\item SSTF ofrece el menor movimiento total pero puede causar inanición
    \\item FIFO y LIFO son simples pero no optimizan el movimiento del cabezal
    \\item Los algoritmos circulares (C-SCAN, C-LOOK) proporcionan tiempos de respuesta más predecibles
\\end{{enumerate}}

\\end{{document}}
"""

    # Guardar archivo LaTeX
    with open('c:\\Users\\Eddy\\Desktop\\PracticaN3\\reporte_disk_scheduling.tex', 'w', encoding='utf-8') as f:
        f.write(latex_content)
    
    print("Archivo LaTeX generado: reporte_disk_scheduling.tex")
    return latex_content

if __name__ == "__main__":
    generate_latex_report()