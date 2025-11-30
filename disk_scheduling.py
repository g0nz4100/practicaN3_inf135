import matplotlib.pyplot as plt
import numpy as np

class DiskScheduling:
    def __init__(self, requests, initial_position, time_per_track=3):
        self.requests = requests
        self.initial_position = initial_position
        self.time_per_track = time_per_track
        self.max_track = 50
        self.min_track = 0
    
    def fifo(self):
        """First In First Out"""
        sequence = [self.initial_position] + self.requests.copy()
        total_movement = sum(abs(sequence[i+1] - sequence[i]) for i in range(len(sequence)-1))
        return sequence, total_movement
    
    def lifo(self):
        """Last In First Out (Stack)"""
        stack_requests = self.requests.copy()
        stack_requests.reverse()
        sequence = [self.initial_position] + stack_requests
        total_movement = sum(abs(sequence[i+1] - sequence[i]) for i in range(len(sequence)-1))
        return sequence, total_movement
    
    def sstf(self):
        """Shortest Seek Time First"""
        sequence = [self.initial_position]
        remaining = self.requests.copy()
        current = self.initial_position
        
        while remaining:
            closest = min(remaining, key=lambda x: abs(x - current))
            sequence.append(closest)
            current = closest
            remaining.remove(closest)
        
        total_movement = sum(abs(sequence[i+1] - sequence[i]) for i in range(len(sequence)-1))
        return sequence, total_movement
    
    def scan_up(self):
        """SCAN ascending"""
        sequence = [self.initial_position]
        remaining = self.requests.copy()
        current = self.initial_position
        
        # Ordenar peticiones
        up_requests = sorted([r for r in remaining if r >= current])
        down_requests = sorted([r for r in remaining if r < current], reverse=True)
        
        # Ir hacia arriba hasta el final
        sequence.extend(up_requests)
        if up_requests:
            current = up_requests[-1]
        
        # Si llegamos al final del disco, ir al extremo
        if up_requests and current < self.max_track:
            sequence.append(self.max_track)
            current = self.max_track
        
        # Bajar atendiendo peticiones restantes
        sequence.extend(down_requests)
        
        total_movement = sum(abs(sequence[i+1] - sequence[i]) for i in range(len(sequence)-1))
        return sequence, total_movement
    
    def scan_down(self):
        """SCAN descending"""
        sequence = [self.initial_position]
        remaining = self.requests.copy()
        current = self.initial_position
        
        # Ordenar peticiones
        down_requests = sorted([r for r in remaining if r <= current], reverse=True)
        up_requests = sorted([r for r in remaining if r > current])
        
        # Ir hacia abajo hasta el inicio
        sequence.extend(down_requests)
        if down_requests:
            current = down_requests[-1]
        
        # Si llegamos al inicio del disco, ir al extremo
        if down_requests and current > self.min_track:
            sequence.append(self.min_track)
            current = self.min_track
        
        # Subir atendiendo peticiones restantes
        sequence.extend(up_requests)
        
        total_movement = sum(abs(sequence[i+1] - sequence[i]) for i in range(len(sequence)-1))
        return sequence, total_movement
    
    def c_scan_up(self):
        """C-SCAN ascending"""
        sequence = [self.initial_position]
        remaining = self.requests.copy()
        current = self.initial_position
        
        # Ordenar peticiones
        up_requests = sorted([r for r in remaining if r >= current])
        down_requests = sorted([r for r in remaining if r < current])
        
        # Ir hacia arriba
        sequence.extend(up_requests)
        if up_requests:
            current = up_requests[-1]
        
        # Ir al final del disco
        if up_requests and current < self.max_track:
            sequence.append(self.max_track)
        
        # Saltar al inicio del disco
        if down_requests:
            sequence.append(self.min_track)
            sequence.extend(down_requests)
        
        total_movement = sum(abs(sequence[i+1] - sequence[i]) for i in range(len(sequence)-1))
        return sequence, total_movement
    
    def c_scan_down(self):
        """C-SCAN descending"""
        sequence = [self.initial_position]
        remaining = self.requests.copy()
        current = self.initial_position
        
        # Ordenar peticiones
        down_requests = sorted([r for r in remaining if r <= current], reverse=True)
        up_requests = sorted([r for r in remaining if r > current], reverse=True)
        
        # Ir hacia abajo
        sequence.extend(down_requests)
        if down_requests:
            current = down_requests[-1]
        
        # Ir al inicio del disco
        if down_requests and current > self.min_track:
            sequence.append(self.min_track)
        
        # Saltar al final del disco
        if up_requests:
            sequence.append(self.max_track)
            sequence.extend(up_requests)
        
        total_movement = sum(abs(sequence[i+1] - sequence[i]) for i in range(len(sequence)-1))
        return sequence, total_movement
    
    def look_up(self):
        """LOOK ascending"""
        sequence = [self.initial_position]
        remaining = self.requests.copy()
        current = self.initial_position
        
        # Ordenar peticiones
        up_requests = sorted([r for r in remaining if r >= current])
        down_requests = sorted([r for r in remaining if r < current], reverse=True)
        
        # Ir hacia arriba hasta la última petición
        sequence.extend(up_requests)
        
        # Bajar atendiendo peticiones restantes
        sequence.extend(down_requests)
        
        total_movement = sum(abs(sequence[i+1] - sequence[i]) for i in range(len(sequence)-1))
        return sequence, total_movement
    
    def look_down(self):
        """LOOK descending"""
        sequence = [self.initial_position]
        remaining = self.requests.copy()
        current = self.initial_position
        
        # Ordenar peticiones
        down_requests = sorted([r for r in remaining if r <= current], reverse=True)
        up_requests = sorted([r for r in remaining if r > current])
        
        # Ir hacia abajo hasta la última petición
        sequence.extend(down_requests)
        
        # Subir atendiendo peticiones restantes
        sequence.extend(up_requests)
        
        total_movement = sum(abs(sequence[i+1] - sequence[i]) for i in range(len(sequence)-1))
        return sequence, total_movement
    
    def c_look_up(self):
        """C-LOOK ascending"""
        sequence = [self.initial_position]
        remaining = self.requests.copy()
        current = self.initial_position
        
        # Ordenar peticiones
        up_requests = sorted([r for r in remaining if r >= current])
        down_requests = sorted([r for r in remaining if r < current])
        
        # Ir hacia arriba
        sequence.extend(up_requests)
        
        # Saltar a la petición más baja y continuar
        if down_requests:
            sequence.extend(down_requests)
        
        total_movement = sum(abs(sequence[i+1] - sequence[i]) for i in range(len(sequence)-1))
        return sequence, total_movement
    
    def c_look_down(self):
        """C-LOOK descending"""
        sequence = [self.initial_position]
        remaining = self.requests.copy()
        current = self.initial_position
        
        # Ordenar peticiones
        down_requests = sorted([r for r in remaining if r <= current], reverse=True)
        up_requests = sorted([r for r in remaining if r > current], reverse=True)
        
        # Ir hacia abajo
        sequence.extend(down_requests)
        
        # Saltar a la petición más alta y continuar
        if up_requests:
            sequence.extend(up_requests)
        
        total_movement = sum(abs(sequence[i+1] - sequence[i]) for i in range(len(sequence)-1))
        return sequence, total_movement
    
    def plot_algorithm(self, sequence, title, filename):
        """Graficar el movimiento del brazo"""
        plt.figure(figsize=(12, 6))
        plt.plot(range(len(sequence)), sequence, 'bo-', linewidth=2, markersize=8)
        plt.title(f'Algoritmo {title}')
        plt.xlabel('Orden de acceso')
        plt.ylabel('Pista')
        plt.grid(True, alpha=0.3)
        plt.ylim(0, 50)
        
        # Anotar cada punto
        for i, track in enumerate(sequence):
            plt.annotate(f'{track}', (i, track), textcoords="offset points", 
                        xytext=(0,10), ha='center')
        
        plt.tight_layout()
        plt.savefig(f'c:\\Users\\Eddy\\Desktop\\PracticaN3\\{filename}.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def run_all_algorithms(self):
        """Ejecutar todos los algoritmos"""
        algorithms = {
            'FIFO': self.fifo,
            'LIFO': self.lifo,
            'SSTF': self.sstf,
            'SCAN (subida)': self.scan_up,
            'SCAN (bajada)': self.scan_down,
            'C-SCAN (subida)': self.c_scan_up,
            'C-SCAN (bajada)': self.c_scan_down,
            'LOOK (subida)': self.look_up,
            'LOOK (bajada)': self.look_down,
            'C-LOOK (subida)': self.c_look_up,
            'C-LOOK (bajada)': self.c_look_down
        }
        
        results = {}
        for name, algorithm in algorithms.items():
            sequence, total_movement = algorithm()
            avg_seek_length = total_movement / len(self.requests)
            total_time = total_movement * self.time_per_track
            
            results[name] = {
                'sequence': sequence,
                'total_movement': total_movement,
                'avg_seek_length': avg_seek_length,
                'total_time': total_time
            }
            
            # Generar gráfico
            filename = name.replace(' ', '_').replace('(', '').replace(')', '').lower()
            self.plot_algorithm(sequence, name, filename)
        
        return results

# Datos del problema
requests = [10, 5, 20, 30, 10, 25, 15, 45, 25, 35, 30, 10, 1, 5, 10, 50, 40, 50]
initial_position = 1

# Crear instancia y ejecutar algoritmos
scheduler = DiskScheduling(requests, initial_position)
results = scheduler.run_all_algorithms()

# Mostrar resultados
print("RESULTADOS DE ALGORITMOS DE PLANIFICACIÓN DE DISCO")
print("=" * 60)
print(f"Peticiones: {requests}")
print(f"Posición inicial: {initial_position}")
print(f"Tiempo por pista: 3 ms")
print("=" * 60)

for algorithm, data in results.items():
    print(f"\n{algorithm}:")
    print(f"  Secuencia: {data['sequence']}")
    print(f"  Movimiento total: {data['total_movement']} pistas")
    print(f"  Longitud media de búsqueda: {data['avg_seek_length']:.2f} pistas")
    print(f"  Tiempo total de búsqueda: {data['total_time']} ms")