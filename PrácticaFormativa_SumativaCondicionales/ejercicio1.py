'''Una empresa de mensajería necesita calcular la distancia entre dos puntos de un mapa 
para organizar sus entregas. 
Crea un programa que solicite al usuario las coordenadas de dos puntos: 
• Coordenada X del primer punto. 
• Coordenada Y del primer punto. 
• Coordenada X del segundo punto. 
• Coordenada Y del segundo punto. '''

import math

coordenadax_punto1=int(input("Introduce la coordenada X del primer punto: "))
coordenaday_punto1=int(input("Introduce la coordenada Y del primer punto: "))
coordenadax_punto2=int(input("Introduce la coordenada X del segundo punto: "))
coordenaday_punto2=int(input("Introduce la coordenada Y del segundo punto: "))

distancia = math.sqrt((coordenadax_punto1 - coordenadax_punto2)**2 + (coordenaday_punto1 - coordenaday_punto2)**2)

print(f"La distancia entre ambos puntos es {distancia:.2f}")