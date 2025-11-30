import math

class StorageCalculator:
    def __init__(self):
        # Datos del problema
        self.poblacion_bolivia = 12413871
        self.bytes_por_sector = 512
        self.sectores_por_pista = 96
        self.pistas_por_superficie = 110
        self.superficies_utiles = 8
        self.bytes_por_registro = 330
        
    def calcular_capacidad_disco(self):
        """Calcular la capacidad total de un disco"""
        capacidad = (self.bytes_por_sector * 
                    self.sectores_por_pista * 
                    self.pistas_por_superficie * 
                    self.superficies_utiles)
        return capacidad
    
    def calcular_espacio_total_necesario(self):
        """Calcular el espacio total necesario para todos los registros"""
        espacio_total = self.poblacion_bolivia * self.bytes_por_registro
        return espacio_total
    
    def calcular_discos_necesarios(self):
        """Calcular la cantidad de discos necesarios"""
        capacidad_disco = self.calcular_capacidad_disco()
        espacio_total = self.calcular_espacio_total_necesario()
        discos_necesarios = math.ceil(espacio_total / capacidad_disco)
        return discos_necesarios, capacidad_disco, espacio_total
    
    def mostrar_calculos_detallados(self):
        """Mostrar todos los cálculos paso a paso"""
        print("CALCULO DE ALMACENAMIENTO PARA REGISTROS DE POBLACION DE BOLIVIA")
        print("=" * 70)
        
        print("\n1. DATOS DEL PROBLEMA:")
        print(f"   - Poblacion de Bolivia (2024): {self.poblacion_bolivia:,} habitantes")
        print(f"   - Tamano de cada registro: {self.bytes_por_registro} bytes")
        print(f"   - Bytes por sector: {self.bytes_por_sector}")
        print(f"   - Sectores por pista: {self.sectores_por_pista}")
        print(f"   - Pistas por superficie: {self.pistas_por_superficie}")
        print(f"   - Superficies utiles: {self.superficies_utiles}")
        
        print("\n2. CALCULO DE CAPACIDAD POR DISCO:")
        capacidad_disco = self.calcular_capacidad_disco()
        print(f"   Capacidad = {self.bytes_por_sector} × {self.sectores_por_pista} × {self.pistas_por_superficie} × {self.superficies_utiles}")
        print(f"   Capacidad = {capacidad_disco:,} bytes")
        print(f"   Capacidad = {capacidad_disco / (1024**2):.2f} MB")
        print(f"   Capacidad = {capacidad_disco / (1024**3):.3f} GB")
        
        print("\n3. CALCULO DE ESPACIO TOTAL NECESARIO:")
        espacio_total = self.calcular_espacio_total_necesario()
        print(f"   Espacio total = {self.poblacion_bolivia:,} × {self.bytes_por_registro}")
        print(f"   Espacio total = {espacio_total:,} bytes")
        print(f"   Espacio total = {espacio_total / (1024**2):.2f} MB")
        print(f"   Espacio total = {espacio_total / (1024**3):.3f} GB")
        
        print("\n4. CALCULO DE DISCOS NECESARIOS:")
        discos_necesarios, _, _ = self.calcular_discos_necesarios()
        print(f"   Discos necesarios = ceil({espacio_total:,} / {capacidad_disco:,})")
        print(f"   Discos necesarios = ceil({espacio_total / capacidad_disco:.6f})")
        print(f"   Discos necesarios = {discos_necesarios}")
        
        print("\n5. VERIFICACION:")
        espacio_disponible = discos_necesarios * capacidad_disco
        espacio_sobrante = espacio_disponible - espacio_total
        porcentaje_uso = (espacio_total / espacio_disponible) * 100
        
        print(f"   - Espacio disponible con {discos_necesarios} discos: {espacio_disponible:,} bytes")
        print(f"   - Espacio utilizado: {espacio_total:,} bytes")
        print(f"   - Espacio sobrante: {espacio_sobrante:,} bytes ({espacio_sobrante / (1024**2):.2f} MB)")
        print(f"   - Porcentaje de uso: {porcentaje_uso:.2f}%")
        
        return {
            'poblacion': self.poblacion_bolivia,
            'bytes_por_registro': self.bytes_por_registro,
            'capacidad_disco_bytes': capacidad_disco,
            'capacidad_disco_mb': capacidad_disco / (1024**2),
            'capacidad_disco_gb': capacidad_disco / (1024**3),
            'espacio_total_bytes': espacio_total,
            'espacio_total_mb': espacio_total / (1024**2),
            'espacio_total_gb': espacio_total / (1024**3),
            'discos_necesarios': discos_necesarios,
            'espacio_disponible': espacio_disponible,
            'espacio_sobrante': espacio_sobrante,
            'porcentaje_uso': porcentaje_uso
        }

# Ejecutar cálculos
if __name__ == "__main__":
    calculator = StorageCalculator()
    resultados = calculator.mostrar_calculos_detallados()