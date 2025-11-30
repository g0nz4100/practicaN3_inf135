from sistema_integrado import SistemaIntegrado

def generate_sistema_latex():
    """Generar reporte LaTeX completo del sistema integrado"""
    
    sistema = SistemaIntegrado()
    resultados = sistema.ejecutar_analisis_completo()
    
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
\usepackage{longtable}
\usepackage{float}
\usepackage{graphicx}
\usepackage{multirow}

\geometry{margin=2cm}

\title{Sistema Operativo Integrado\\Análisis Completo de Gestión de Recursos}
\author{Ejercicio 3 - Sistemas Operativos}
\date{\today}

\begin{document}

\maketitle

\section{Enunciado del Problema}

En el kernel del sistema operativo se tienen las siguientes restricciones:
\begin{itemize}
    \item \textbf{Planificación de procesos:} Round Robin con Q = 1
    \item \textbf{Política de Reemplazo de Página:} OPT (Óptimo)
    \item \textbf{Planificación de Discos:} SCAN (Flanco de subida)
\end{itemize}

\subsection{Recursos del Sistema}

El sistema cuenta con 3 tipos de recursos con las siguientes cantidades:
\begin{itemize}
    \item Recurso X: 12 unidades
    \item Recurso Y: 15 unidades  
    \item Recurso Z: 13 unidades
\end{itemize}

\subsection{Estado Actual de Asignación}

\begin{table}[H]
\centering
\begin{tabular}{|c|c|c|c|}
\hline
\textbf{Proceso} & \textbf{X (asignados)} & \textbf{Y (asignados)} & \textbf{Z (asignados)} \\
\hline
P1 & 4 & 2 & 3 \\
\hline
P2 & 3 & 2 & 2 \\
\hline
P3 & 2 & 1 & 2 \\
\hline
P4 & 1 & 1 & 1 \\
\hline
\end{tabular}
\caption{Recursos actualmente asignados}
\end{table}

\subsection{Demanda Máxima de Recursos}

\begin{table}[H]
\centering
\begin{tabular}{|c|c|c|c|}
\hline
\textbf{Proceso} & \textbf{X (máximo)} & \textbf{Y (máximo)} & \textbf{Z (máximo)} \\
\hline
P1 & 5 & 3 & 4 \\
\hline
P2 & 6 & 4 & 3 \\
\hline
P3 & 4 & 2 & 3 \\
\hline
P4 & 2 & 2 & 2 \\
\hline
\end{tabular}
\caption{Recursos máximos requeridos por cada proceso}
\end{table}

\section{Análisis del Algoritmo del Banquero}

\subsection{Estado Inicial del Sistema}

\textbf{Matriz de Necesidades:}
\begin{table}[H]
\centering
\begin{tabular}{|c|c|c|c|}
\hline
\textbf{Proceso} & \textbf{X} & \textbf{Y} & \textbf{Z} \\
\hline
P1 & 1 & 1 & 1 \\
\hline
P2 & 3 & 2 & 1 \\
\hline
P3 & 2 & 1 & 1 \\
\hline
P4 & 1 & 1 & 1 \\
\hline
\end{tabular}
\caption{Necesidades = Máximo - Asignado}
\end{table}

\textbf{Recursos Disponibles:} X=2, Y=9, Z=5

\textbf{Verificación de Estado Seguro:}

El algoritmo del banquero encuentra la siguiente secuencia segura: \textbf{P1 → P2 → P3 → P4}

\textbf{Conclusión:} El sistema se encuentra en estado \textbf{SEGURO}.

\subsection{Solicitud del Proceso P2}

P2 solicita: +1X, +1Y, +1Z

\textbf{Verificación de recursos disponibles:}
\begin{itemize}
    \item Recursos disponibles: X=2, Y=9, Z=5
    \item Solicitud de P2: X=1, Y=1, Z=1
    \item ¿Solicitud ≤ Disponibles? Sí
\end{itemize}

\textbf{Nueva asignación temporal:}
P2 tendría: X=4, Y=3, Z=3

\textbf{Verificación de estado seguro después de la asignación:}

Nueva secuencia segura: \textbf{P1 → P2 → P3 → P4}

\textbf{Conclusión:} La solicitud puede ser \textbf{CONCEDIDA} ya que el sistema permanece en estado seguro.

\section{Planificación de Procesos - Round Robin}

\subsection{Cálculo de Tiempos de CPU}

Los tiempos de CPU se calculan sumando los recursos máximos de cada proceso:

\begin{table}[H]
\centering
\begin{tabular}{|c|c|}
\hline
\textbf{Proceso} & \textbf{Tiempo CPU} \\
\hline
P1 & 5 + 3 + 4 = 12 \\
\hline
P2 & 6 + 4 + 3 = 13 \\
\hline
P3 & 4 + 2 + 3 = 9 \\
\hline
P4 & 2 + 2 + 2 = 6 \\
\hline
\end{tabular}
\caption{Tiempos de CPU por proceso}
\end{table}

\subsection{Métricas de Planificación}

\begin{table}[H]
\centering
\begin{tabular}{|c|c|c|c|c|}
\hline
\textbf{Proceso} & \textbf{Tiempo CPU} & \textbf{Tiempo Servicio (T)} & \textbf{Tiempo Espera (E)} & \textbf{Índice Servicio (I)} \\
\hline
P1 & 12 & 38 & 26 & 0.316 \\
\hline
P2 & 13 & 40 & 27 & 0.325 \\
\hline
P3 & 9 & 33 & 24 & 0.273 \\
\hline
P4 & 6 & 24 & 18 & 0.250 \\
\hline
\end{tabular}
\caption{Métricas de planificación Round Robin (Q=1)}
\end{table}

\subsection{Diagrama de Gantt}

\begin{figure}[H]
    \centering
    \includegraphics[width=0.9\textwidth]{gantt_rr.png}
    \caption{Diagrama de Gantt - Planificación Round Robin}
\end{figure}

\section{Gestión de Memoria - Paginación}

\subsection{Cálculo de Páginas del Proceso P1}

\begin{align}
\text{Tamaño del proceso P1} &= 6540 \text{ KB}\\
\text{Tamaño del marco} &= 1024 \text{ KB}\\
\text{Número de páginas} &= \left\lceil \frac{6540}{1024} \right\rceil = \left\lceil 6.387 \right\rceil = 7 \text{ páginas}
\end{align}

\subsection{Algoritmo OPT - Reemplazo de Páginas}

\textbf{Configuración:}
\begin{itemize}
    \item Marcos disponibles: 4
    \item Secuencia de páginas: 2, 4, 1, 3, 2, 5, 3, 6, 4, 3, 5, 2
\end{itemize}

\textbf{Resultados:}
\begin{table}[H]
\centering
\begin{tabular}{|c|c|}
\hline
\textbf{Métrica} & \textbf{Valor} \\
\hline
Referencias totales & 12 \\
\hline
Fallos de página & 7 \\
\hline
Frecuencia de fallos & 0.583 \\
\hline
Rendimiento & 41.67\% \\
\hline
\end{tabular}
\caption{Resultados del algoritmo OPT}
\end{table}

\section{Planificación de Disco - SCAN}

\subsection{Conversión de Páginas a Pistas}

Cada página solicitada se convierte a pista multiplicando por 40:

\begin{table}[H]
\centering
\begin{tabular}{|c|c|}
\hline
\textbf{Página} & \textbf{Pista} \\
\hline
2 & 80 \\
4 & 160 \\
1 & 40 \\
3 & 120 \\
2 & 80 \\
5 & 200 \\
3 & 120 \\
6 & 240 \\
4 & 160 \\
3 & 120 \\
5 & 200 \\
2 & 80 \\
\hline
\end{tabular}
\caption{Conversión de páginas a pistas del disco}
\end{table}

\subsection{Algoritmo SCAN (Flanco de Subida)}

\textbf{Configuración:}
\begin{itemize}
    \item Posición inicial del cabezal: 100
    \item Pistas totales: 300
    \item Tiempo entre cilindros: 6 ms
\end{itemize}

\textbf{Secuencia SCAN:} 100 → 120 → 120 → 120 → 160 → 160 → 200 → 200 → 240 → 299 → 80 → 80 → 80 → 40

\textbf{Resultados:}
\begin{table}[H]
\centering
\begin{tabular}{|c|c|}
\hline
\textbf{Métrica} & \textbf{Valor} \\
\hline
Movimiento total & 458 pistas \\
\hline
Longitud media de búsqueda & 38.17 pistas \\
\hline
Tiempo total de búsqueda & 2748 ms \\
\hline
\end{tabular}
\caption{Resultados de la planificación SCAN}
\end{table}

\section{Conclusiones Generales}

\begin{enumerate}
    \item \textbf{Gestión de Recursos:} El sistema se mantiene en estado seguro tanto en el estado inicial como después de conceder la solicitud de P2.
    
    \item \textbf{Planificación de Procesos:} Round Robin con quantum 1 proporciona una distribución equitativa del tiempo de CPU, aunque genera overhead por cambios de contexto frecuentes.
    
    \item \textbf{Gestión de Memoria:} El algoritmo OPT logra un rendimiento del 41.67\% con 7 fallos de página en 12 referencias.
    
    \item \textbf{Planificación de Disco:} SCAN es eficiente para el patrón de acceso dado, con una longitud media de búsqueda de 38.17 pistas.
    
    \item \textbf{Integración:} El sistema demuestra un funcionamiento coordinado entre todos los componentes de gestión de recursos.
\end{enumerate}

\end{document}
"""

    # Guardar archivo LaTeX
    with open('c:\\Users\\Eddy\\Desktop\\PracticaN3\\reporte_sistema_integrado.tex', 'w', encoding='utf-8') as f:
        f.write(latex_content)
    
    print("Archivo LaTeX generado: reporte_sistema_integrado.tex")
    return latex_content

if __name__ == "__main__":
    generate_sistema_latex()