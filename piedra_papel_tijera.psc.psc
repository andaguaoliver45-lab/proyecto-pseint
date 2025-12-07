Algoritmo papel_piedra_tijera
	partida <- 1
	Mientras partida==1 Hacer
		Escribir 'jugador 1:[1:piedra, 2:papel, 3:tijiera]'
		Leer v1
		Escribir 'jugador 2:[1:piedra, 2:papel, 3:tijera]'
		Leer v2
		Si (v1<>v2) Entonces
			Si (v1==1 Y v2==3) O (v1==2 Y v2==1) O (v1==3 Y v2==2) Entonces
				Escribir 'gana jugador1'
				partida <- 0
			FinSi
		SiNo
			Si (v2==1 Y v1==3) O (v2==2 Y v1==1) O (v2==3 Y v1==2) Entonces
				Escribir 'gana jugador2'
				partida <- 0
			FinSi
			Limpiar Pantalla
			Escribir 'empate'
		FinSi
	FinMientras
	Escribir 'fin del juego'
FinAlgoritmo
