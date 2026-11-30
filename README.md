# Optimizacion-de-Rutas-mediante-Teoria-de-Grafos
Optimización de rutas mediante teoría de grafos y el algoritmo de Dijkstra 

Objetivo 

Implementar un algoritmo capaz de encontrar un recorrido eficiente entre múltiples ubicaciones, reduciendo la distancia total mediante el uso de algoritmos de caminos mínimos y técnicas de optimización. 

Tecnologías utilizadas 

Python 

OSMnx 

Matplotlib 

OpenStreetMap 

Teoría de grafos 

Algoritmo de Dijkstra 

Funcionamiento 

Se descarga la red vial de León, Guanajuato. 

El usuario ingresa las coordenadas geográficas de las ubicaciones. 

El sistema identifica el nodo de la red vial más cercano a cada ubicación. 

Se establece un punto de origen, un destino y las ubicaciones intermedias. 

Se aplica el algoritmo de Dijkstra para calcular los caminos mínimos entre los puntos. 

Se evalúan diferentes órdenes de visita para encontrar el recorrido de menor distancia total. 

Finalmente, se genera una representación gráfica del recorrido optimizado. 

Caso de estudio 

Se utiliza como ejemplo un recorrido que contempla las siguientes ubicaciones: 

Universidad Iberoamericana León (origen). 

Centro Comercial Altacia. 

Plaza Mayor. 

Refugio (destino). 

Uso de inteligencia artificial 

La inteligencia artificial se utilizó únicamente como herramienta de apoyo en aspectos puntuales del desarrollo, principalmente para resolver dudas, revisar algunos fragmentos de código y mejorar la documentación del proyecto. 

Para la implementación del algoritmo de Dijkstra, se tomó como referencia la función trabajada y explicada en el aula durante las actividades de la asignatura, adaptándola a las necesidades del proyecto. 

Asimismo, se utilizó como referencia una actividad realizada previamente en clase en la que se trabajó con la biblioteca OSMnx para obtener y visualizar rutas en la ciudad de León, Guanajuato. Los conocimientos adquiridos en dicha actividad sirvieron como base para descargar y utilizar la red vial de la ciudad en este proyecto. 

La lógica de optimización, la integración de las herramientas y las adaptaciones realizadas permitieron aplicar los conocimientos vistos en clase a un caso práctico de búsqueda de rutas entre múltiples ubicaciones. 

Resultados esperados 

El programa muestra: 

El orden de visita de las ubicaciones. 

La ruta más corta entre cada par de puntos. 

La distancia de cada tramo. 

La distancia total del recorrido. 

Una representación gráfica del recorrido sobre la red vial de León, Guanajuato. 

Limitaciones 

La optimización utiliza como criterio principal la distancia de las calles, expresada en metros. No considera condiciones de tráfico en tiempo real, accidentes, cierres viales, semáforos ni tiempos de espera. 
