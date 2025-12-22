from graphviz import Digraph

# Crear un objeto de diagrama dirigido
diagrama = Digraph(comment="Flujo del juego Piedra, Papel o Tijera")

# Nodos (etapas del juego)
diagrama.node('A', 'Inicio')
diagrama.node('B', 'Jugador elige')
diagrama.node('C', 'Computadora elige')
diagrama.node('D', 'Determinar ganador')
diagrama.node('E', 'Mostrar resultado')
diagrama.node('F', 'Actualizar puntaje')
diagrama.node('G', '¿Jugar otra vez?')
diagrama.node('H', 'Fin')

# Conexiones (flechas entre etapas)
diagrama.edges(['AB', 'BC', 'CD', 'DE', 'EF'])
diagrama.edge('F', 'G')
diagrama.edge('G', 'B', label="Sí")
diagrama.edge('G', 'H', label="No")

# Exportar a archivo .png
diagrama.render('flujo_juego', format='png', cleanup=True)

print("Diagrama de flujo generado como 'flujo_juego.png'")