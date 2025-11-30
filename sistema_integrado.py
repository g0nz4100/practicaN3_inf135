import matplotlib.pyplot as plt
import numpy as np

class SistemaIntegrado:
    def __init__(self):
        # Recursos disponibles
        self.recursos_totales = {'X': 12, 'Y': 15, 'Z': 13}
        
        # Recursos asignados actualmente
        self.asignados = {
            'P1': {'X': 4, 'Y': 2, 'Z': 3},
            'P2': {'X': 3, 'Y': 2, 'Z': 2},
            'P3': {'X': 2, 'Y': 1, 'Z': 2},
            'P4': {'X': 1, 'Y': 1, 'Z': 1}
        }
        
        # Recursos máximos (demanda)
        self.maximos = {
            'P1': {'X': 5, 'Y': 3, 'Z': 4},
            'P2': {'X': 6, 'Y': 4, 'Z': 3},
            'P3': {'X': 4, 'Y': 2, 'Z': 3},
            'P4': {'X': 2, 'Y': 2, 'Z': 2}
        }
        
        # Configuración de paginación
        self.tamano_proceso_p1 = 6540  # KB
        self.tamano_marco = 1024  # KB
        self.marcos_disponibles = 4
        self.secuencia_paginas = [2, 4, 1, 3, 2, 5, 3, 6, 4, 3, 5, 2]
        
        # Configuración de disco
        self.pistas_totales = 300
        self.tiempo_entre_cilindros = 6  # ms
        self.posicion_inicial_cabezal = 100
    
    def calcular_necesidades(self):
        """Calcular matriz de necesidades"""
        necesidades = {}
        for proceso in self.asignados:
            necesidades[proceso] = {}
            for recurso in ['X', 'Y', 'Z']:
                necesidades[proceso][recurso] = self.maximos[proceso][recurso] - self.asignados[proceso][recurso]
        return necesidades
    
    def calcular_disponibles(self):
        """Calcular recursos disponibles"""
        disponibles = self.recursos_totales.copy()
        for proceso in self.asignados:
            for recurso in ['X', 'Y', 'Z']:
                disponibles[recurso] -= self.asignados[proceso][recurso]
        return disponibles
    
    def algoritmo_banquero(self, asignados_temp=None):
        """Implementar algoritmo del banquero"""
        if asignados_temp is None:
            asignados_temp = self.asignados.copy()
        
        # Calcular necesidades y disponibles
        necesidades = {}
        for proceso in asignados_temp:
            necesidades[proceso] = {}
            for recurso in ['X', 'Y', 'Z']:
                necesidades[proceso][recurso] = self.maximos[proceso][recurso] - asignados_temp[proceso][recurso]
        
        disponibles = self.recursos_totales.copy()
        for proceso in asignados_temp:
            for recurso in ['X', 'Y', 'Z']:
                disponibles[recurso] -= asignados_temp[proceso][recurso]
        
        # Algoritmo del banquero
        procesos = list(asignados_temp.keys())
        secuencia_segura = []
        terminados = set()
        
        while len(terminados) < len(procesos):
            encontrado = False
            for proceso in procesos:
                if proceso not in terminados:
                    # Verificar si puede ejecutarse
                    puede_ejecutar = True
                    for recurso in ['X', 'Y', 'Z']:
                        if necesidades[proceso][recurso] > disponibles[recurso]:
                            puede_ejecutar = False
                            break
                    
                    if puede_ejecutar:
                        # Liberar recursos
                        for recurso in ['X', 'Y', 'Z']:
                            disponibles[recurso] += asignados_temp[proceso][recurso]
                        terminados.add(proceso)
                        secuencia_segura.append(proceso)
                        encontrado = True
                        break
            
            if not encontrado:
                return False, [], necesidades, disponibles
        
        return True, secuencia_segura, necesidades, disponibles
    
    def verificar_solicitud_p2(self):
        """Verificar solicitud de P2: +1X, +1Y, +1Z"""
        # Crear copia con la nueva asignación
        asignados_temp = {}
        for proceso in self.asignados:
            asignados_temp[proceso] = self.asignados[proceso].copy()
        
        # Aplicar solicitud de P2
        asignados_temp['P2']['X'] += 1
        asignados_temp['P2']['Y'] += 1
        asignados_temp['P2']['Z'] += 1
        
        # Verificar si hay recursos suficientes
        disponibles_actuales = self.calcular_disponibles()
        if (disponibles_actuales['X'] >= 1 and 
            disponibles_actuales['Y'] >= 1 and 
            disponibles_actuales['Z'] >= 1):
            
            # Verificar estado seguro con nueva asignación
            return self.algoritmo_banquero(asignados_temp), asignados_temp
        else:
            return (False, [], {}, {}), asignados_temp
    
    def calcular_tiempos_cpu(self):
        """Calcular tiempos de CPU sumando recursos máximos"""
        tiempos_cpu = {}
        for proceso in self.maximos:
            tiempos_cpu[proceso] = sum(self.maximos[proceso].values())
        return tiempos_cpu
    
    def planificacion_rr(self, quantum=1):
        """Planificación Round Robin con quantum = 1"""
        tiempos_cpu = self.calcular_tiempos_cpu()
        procesos = list(tiempos_cpu.keys())
        
        # Inicializar variables
        tiempo_actual = 0
        cola = procesos.copy()
        tiempos_restantes = tiempos_cpu.copy()
        gantt = []
        tiempos_finalizacion = {}
        
        while cola:
            proceso_actual = cola.pop(0)
            
            # Ejecutar por quantum o tiempo restante
            tiempo_ejecucion = min(quantum, tiempos_restantes[proceso_actual])
            gantt.append((proceso_actual, tiempo_actual, tiempo_actual + tiempo_ejecucion))
            tiempo_actual += tiempo_ejecucion
            tiempos_restantes[proceso_actual] -= tiempo_ejecucion
            
            # Si no ha terminado, volver a la cola
            if tiempos_restantes[proceso_actual] > 0:
                cola.append(proceso_actual)
            else:
                tiempos_finalizacion[proceso_actual] = tiempo_actual
        
        # Calcular métricas
        metricas = {}
        for proceso in procesos:
            T = tiempos_finalizacion[proceso]  # Tiempo de servicio
            E = T - tiempos_cpu[proceso]  # Tiempo de espera
            I = tiempos_cpu[proceso] / T  # Índice de servicio
            
            metricas[proceso] = {
                'tiempo_cpu': tiempos_cpu[proceso],
                'tiempo_servicio': T,
                'tiempo_espera': E,
                'indice_servicio': I
            }
        
        return gantt, metricas
    
    def calcular_paginas_p1(self):
        """Calcular páginas del proceso P1"""
        return np.ceil(self.tamano_proceso_p1 / self.tamano_marco)
    
    def algoritmo_opt(self):
        """Algoritmo OPT para reemplazo de páginas"""
        marcos = [-1] * self.marcos_disponibles
        fallos = 0
        referencias = len(self.secuencia_paginas)
        historial = []
        
        for i, pagina in enumerate(self.secuencia_paginas):
            if pagina in marcos:
                # Hit
                historial.append((pagina, marcos.copy(), 'HIT'))
            else:
                # Miss
                fallos += 1
                if -1 in marcos:
                    # Hay marco libre
                    idx = marcos.index(-1)
                    marcos[idx] = pagina
                else:
                    # Reemplazar usando OPT
                    # Encontrar la página que se usará más tarde o nunca
                    futuro = {}
                    for marco_pagina in marcos:
                        try:
                            futuro[marco_pagina] = self.secuencia_paginas[i+1:].index(marco_pagina) + i + 1
                        except ValueError:
                            futuro[marco_pagina] = float('inf')
                    
                    # Reemplazar la página con mayor distancia futura
                    pagina_reemplazar = max(futuro, key=futuro.get)
                    idx = marcos.index(pagina_reemplazar)
                    marcos[idx] = pagina
                
                historial.append((pagina, marcos.copy(), 'MISS'))
        
        frecuencia_fallos = fallos / referencias
        rendimiento = ((referencias - fallos) / referencias) * 100
        
        return {
            'referencias': referencias,
            'fallos': fallos,
            'frecuencia_fallos': frecuencia_fallos,
            'rendimiento': rendimiento,
            'historial': historial
        }
    
    def planificacion_scan_disco(self):
        """Planificación SCAN para disco"""
        # Convertir páginas a pistas (página * 40)
        pistas_solicitadas = [pagina * 40 for pagina in self.secuencia_paginas]
        
        # Algoritmo SCAN (flanco de subida)
        posicion_actual = self.posicion_inicial_cabezal
        secuencia = [posicion_actual]
        
        # Separar pistas mayores y menores a la posición actual
        pistas_mayores = sorted([p for p in pistas_solicitadas if p >= posicion_actual])
        pistas_menores = sorted([p for p in pistas_solicitadas if p < posicion_actual], reverse=True)
        
        # Ir hacia arriba primero
        secuencia.extend(pistas_mayores)
        
        # Si llegamos al final, ir hacia abajo
        if pistas_mayores and pistas_mayores[-1] < self.pistas_totales - 1:
            secuencia.append(self.pistas_totales - 1)
        
        # Atender pistas menores
        secuencia.extend(pistas_menores)
        
        # Calcular movimiento total
        movimiento_total = sum(abs(secuencia[i+1] - secuencia[i]) for i in range(len(secuencia)-1))
        longitud_media = movimiento_total / len(self.secuencia_paginas)
        tiempo_total = movimiento_total * self.tiempo_entre_cilindros
        
        return {
            'secuencia': secuencia,
            'pistas_solicitadas': pistas_solicitadas,
            'movimiento_total': movimiento_total,
            'longitud_media': longitud_media,
            'tiempo_total': tiempo_total
        }
    
    def generar_diagrama_gantt(self, gantt, filename='gantt_rr.png'):
        """Generar diagrama de Gantt"""
        fig, ax = plt.subplots(figsize=(12, 6))
        
        colores = {'P1': 'red', 'P2': 'blue', 'P3': 'green', 'P4': 'orange'}
        
        for proceso, inicio, fin in gantt:
            ax.barh(proceso, fin - inicio, left=inicio, color=colores[proceso], alpha=0.7, edgecolor='black')
            ax.text((inicio + fin) / 2, proceso, f'{inicio}-{fin}', ha='center', va='center', fontweight='bold')
        
        ax.set_xlabel('Tiempo')
        ax.set_ylabel('Procesos')
        ax.set_title('Diagrama de Gantt - Round Robin (Q=1)')
        ax.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(f'c:\\Users\\Eddy\\Desktop\\PracticaN3\\{filename}', dpi=300, bbox_inches='tight')
        plt.close()
    
    def ejecutar_analisis_completo(self):
        """Ejecutar análisis completo del sistema"""
        print("ANÁLISIS COMPLETO DEL SISTEMA INTEGRADO")
        print("=" * 60)
        
        # 1. Algoritmo del Banquero - Estado inicial
        print("\n1. ALGORITMO DEL BANQUERO - ESTADO INICIAL")
        print("-" * 50)
        seguro, secuencia, necesidades, disponibles = self.algoritmo_banquero()
        
        print(f"Estado del sistema: {'SEGURO' if seguro else 'INSEGURO'}")
        if seguro:
            print(f"Secuencia segura: {' -> '.join(secuencia)}")
        
        print(f"Recursos disponibles: {disponibles}")
        print("Matriz de necesidades:")
        for proceso in necesidades:
            print(f"  {proceso}: {necesidades[proceso]}")
        
        # 2. Solicitud de P2
        print("\n2. SOLICITUD DE P2 (+1X, +1Y, +1Z)")
        print("-" * 50)
        (seguro_nuevo, secuencia_nueva, necesidades_nueva, disponibles_nueva), asignados_nueva = self.verificar_solicitud_p2()
        
        print(f"Estado después de la solicitud: {'SEGURO' if seguro_nuevo else 'INSEGURO'}")
        if seguro_nuevo:
            print(f"Nueva secuencia segura: {' -> '.join(secuencia_nueva)}")
        
        # 3. Planificación Round Robin
        print("\n3. PLANIFICACIÓN ROUND ROBIN (Q=1)")
        print("-" * 50)
        tiempos_cpu = self.calcular_tiempos_cpu()
        print("Tiempos de CPU (suma de recursos máximos):")
        for proceso, tiempo in tiempos_cpu.items():
            print(f"  {proceso}: {tiempo}")
        
        gantt, metricas = self.planificacion_rr()
        print("\nMétricas de planificación:")
        for proceso, datos in metricas.items():
            print(f"  {proceso}: T={datos['tiempo_servicio']}, E={datos['tiempo_espera']}, I={datos['indice_servicio']:.3f}")
        
        self.generar_diagrama_gantt(gantt)
        
        # 4. Paginación con OPT
        print("\n4. PAGINACIÓN - ALGORITMO OPT")
        print("-" * 50)
        paginas_p1 = self.calcular_paginas_p1()
        print(f"Proceso P1: {self.tamano_proceso_p1} KB")
        print(f"Tamaño de marco: {self.tamano_marco} KB")
        print(f"Páginas de P1: {int(paginas_p1)}")
        
        resultado_opt = self.algoritmo_opt()
        print(f"Secuencia de páginas: {self.secuencia_paginas}")
        print(f"Referencias: {resultado_opt['referencias']}")
        print(f"Fallos: {resultado_opt['fallos']}")
        print(f"Frecuencia de fallos: {resultado_opt['frecuencia_fallos']:.3f}")
        print(f"Rendimiento: {resultado_opt['rendimiento']:.2f}%")
        
        # 5. Planificación de disco SCAN
        print("\n5. PLANIFICACIÓN DE DISCO - SCAN")
        print("-" * 50)
        resultado_scan = self.planificacion_scan_disco()
        print(f"Pistas solicitadas: {resultado_scan['pistas_solicitadas']}")
        print(f"Secuencia SCAN: {resultado_scan['secuencia']}")
        print(f"Movimiento total: {resultado_scan['movimiento_total']} pistas")
        print(f"Longitud media: {resultado_scan['longitud_media']:.2f} pistas")
        print(f"Tiempo total: {resultado_scan['tiempo_total']} ms")
        
        return {
            'banquero_inicial': (seguro, secuencia, necesidades, disponibles),
            'solicitud_p2': (seguro_nuevo, secuencia_nueva, asignados_nueva),
            'planificacion': (gantt, metricas),
            'paginacion': resultado_opt,
            'disco': resultado_scan
        }

# Ejecutar análisis
if __name__ == "__main__":
    sistema = SistemaIntegrado()
    resultados = sistema.ejecutar_analisis_completo()