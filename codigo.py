import threading
import time
import random

class Cocinero(threading.Thread):
    def __init__(self, id_cocinero, estudiantes, barrera):
        super().__init__()
        self.id_cocinero = id_cocinero
        self.estudiantes = estudiantes
        self.barrera = barrera

    def run(self):
        while self.estudiantes:
            if self.estudiantes:
                estudiante = self.estudiantes.pop(0)
                # Tiempo de preparación aleatorio (0.5 a 2 segundos)
                tiempo_preparacion = random.uniform(0.5, 2.0)
                print(f"👨‍🍳 Cocinero {self.id_cocinero}: Preparando burrito para {estudiante.nombre} (tardará {tiempo_preparacion:.2f}s)")
                time.sleep(tiempo_preparacion)
                estudiante.recibir_burrito()

class Estudiante(threading.Thread):
    def __init__(self, nombre, barrera):
        super().__init__()
        self.nombre = nombre
        self.tiene_burrito = False
        self.barrera = barrera
        self.foto_hecha = False

    def recibir_burrito(self):
        self.tiene_burrito = True
        print(f"🎓 {self.nombre}: ¡He recibido mi burrito!")

    def hacer_foto(self):
        self.foto_hecha = True
        print(f"📸 {self.nombre}: ¡Foto hecha!")

    def comer_burrito(self):
        print(f"🌯 {self.nombre}: ¡A comer! ñam ñam...")
        time.sleep(random.uniform(1, 3))  # Tiempo comiendo
        print(f"✅ {self.nombre}: He terminado de comer")

    def run(self):
        # Esperar a recibir el burrito (el cocinero lo notificará)
        while not self.tiene_burrito:
            time.sleep(0.1)

        # Esperar en la barrera hasta que todos tengan su burrito
        print(f"⏳ {self.nombre}: Esperando a que todos tengan su burrito...")
        self.barrera.wait()

        # Hacer la foto (todos llegan aquí al mismo tiempo)
        self.hacer_foto()
        time.sleep(0.5)  # Tiempo para la foto

        # Comer
        self.comer_burrito()

def main():
    print("🌯 BURRITO SALVADOR - GRUPO DE ESTUDIANTES 🌯\n")

    # Crear estudiantes
    nombres = ["Ana", "Carlos", "María", "Javier", "Laura", "David"]
    num_estudiantes = len(nombres)

    # Crear la barrera para que todos esperen hasta tener su burrito
    # Acción cuando se libera la barrera (todos han llegado)
    def cuando_todos_listos():
        print("\n🎉 ¡TODOS TIENEN SU BURRITO! PREPARANDO FOTO... 🎉\n")

    barrera = threading.Barrier(num_estudiantes, action=cuando_todos_listos)

    # Crear estudiantes
    estudiantes = []
    for nombre in nombres:
        estudiante = Estudiante(nombre, barrera)
        estudiantes.append(estudiante)

    print("🔹 ESCENARIO 1: UN COCINERO 🔹")
    print("-" * 40)

    # Crear copia de estudiantes para el cocinero
    estudiantes_por_atender = estudiantes.copy()

    # Crear cocinero
    cocinero = Cocinero(1, estudiantes_por_atender, barrera)

    # Iniciar estudiantes y cocinero
    for estudiante in estudiantes:
        estudiante.start()

    cocinero.start()

    # Esperar a que terminen
    for estudiante in estudiantes:
        estudiante.join()
    cocinero.join()

    print("\n" + "="*50 + "\n")

    # ESCENARIO 2: DOS COCINEROS
    print("🔹 ESCENARIO 2: DOS COCINEROS 🔹")
    print("-" * 40)

    # Resetear estudiantes
    estudiantes = []
    for nombre in nombres:
        estudiante = Estudiante(nombre, barrera)
        estudiantes.append(estudiante)

    # Crear copia de estudiantes para los cocineros (compartida)
    estudiantes_por_atender = estudiantes.copy()

    # Crear dos cocineros
    cocinero1 = Cocinero(1, estudiantes_por_atender, barrera)
    cocinero2 = Cocinero(2, estudiantes_por_atender, barrera)

    # Iniciar estudiantes y cocineros
    for estudiante in estudiantes:
        estudiante.start()

    cocinero1.start()
    cocinero2.start()

    # Esperar a que terminen
    for estudiante in estudiantes:
        estudiante.join()
    cocinero1.join()
    cocinero2.join()

    print("\n✨ ¡PROGRAMA FINALIZADO! ✨")

if __name__ == "__main__":
    main()
