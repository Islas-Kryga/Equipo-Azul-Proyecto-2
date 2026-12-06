# Reporte técnico — Proyecto 2: Buscaminas

**Equipo:** Equipo Azul
**Integrantes:** Julio César Islas Espino, Miroslava Mora Espinosa, Jesús Eliuth Martínez Mendoza y Tintos Fabela Leonardo R.
**Repositorio:** [Equipo-Azul-Proyecto-2](https://github.com/Islas-Kryga/Equipo-Azul-Proyecto-2)

## 1. Definición del problema

El programa implementa Buscaminas para una persona. La entrada consiste en la
dificultad seleccionada y las acciones del ratón: clic izquierdo para descubrir
una casilla y clic derecho para colocar o retirar una bandera. La salida es el
estado visible del tablero, los números de minas vecinas, el contador de
banderas disponibles, el tiempo transcurrido y el resultado final de la partida.

La aplicación debe ofrecer Fácil (9 × 9, 10 minas), Medio (16 × 16, 40 minas) y
Difícil (16 × 30, 99 minas). El motor aplica las reglas sin depender de Tkinter,
para que la lógica se pueda probar y reutilizar con otra interfaz.

## 2. Arsenal

- **Python 3:** permite expresar las reglas y separar el modelo, la vista y el
  controlador en módulos pequeños. La biblioteca estándar incluye tipos,
  enumeraciones, estructuras de datos y temporizadores suficientes para el
  motor.
- **Tkinter:** se eligió para la interfaz de escritorio porque está disponible
  con las distribuciones habituales de Python y permite recibir los eventos del
  ratón sin agregar una dependencia gráfica externa.
- **pytest:** ejecuta pruebas automatizadas del modelo, la fábrica, las
  estrategias, el controlador y el temporizador. `pytest.ini` configura el
  directorio `src` para que las pruebas se ejecuten desde la raíz del proyecto.

La aplicación no requiere paquetes externos para ejecutarse; pytest es una
dependencia de desarrollo.

## 3. Análisis del problema

### 3.1 Supuestos y reglas

- El tablero es rectangular y cada casilla contiene como máximo una mina.
- Las minas se distribuyen aleatoriamente al crear una partida normal.
- La primera casilla descubierta puede contener una mina; en ese caso se pierde.
- El número de una casilla segura cuenta las minas entre sus hasta ocho vecinos.
- Al descubrir una casilla sin minas vecinas, se expanden las casillas seguras
  contiguas; las casillas con número detienen la expansión y las marcadas con
  bandera no se descubren.
- Las banderas son marcas del jugador: se pueden colocar en una casilla segura
  y no son requisito para ganar.
- Se gana al descubrir todas las casillas sin mina y se pierde al descubrir una
  mina. Al perder se revelan las minas y la partida deja de aceptar acciones.
- El temporizador comienza con la primera acción válida (descubrir una casilla
  o colocar/quitar una bandera) y se detiene al terminar la partida.

### 3.2 Requisitos funcionales

1. Crear los tres tamaños y cantidades de minas indicados en la consigna.
2. Calcular las minas vecinas y revelar casillas seguras.
3. Expandir las áreas vacías sin revelar las casillas con bandera.
4. Colocar y quitar banderas sin que estas decidan por sí solas la victoria.
5. Detectar victoria y derrota, mostrar el resultado y bloquear acciones después
   del final.
6. Mostrar una interfaz gráfica controlable con el ratón y un temporizador.
7. Probar el motor sin abrir la ventana.

### 3.3 Requisitos de diseño y calidad

- **Separación MVC:** la lógica del juego reside en el modelo, no en Tkinter.
- **Extensibilidad:** la fábrica concentra la configuración de dificultades y
  la estrategia de minas se puede intercambiar.
- **Pruebas reproducibles:** la estrategia fija permite crear tableros
  deterministas en las pruebas; la estrategia aleatoria se utiliza en el juego.
- **Claridad:** la vista representa snapshots, mientras que el controlador
  traduce eventos a operaciones del modelo.
- **Desempeño:** el conteo de vecinos y la expansión visitan un número acotado
  de vecinos por casilla; para un tablero de `R × C`, estas operaciones son
  `O(R × C)` y no dependen del tamaño de la imagen ni de librerías externas.

### 3.4 Casos límite considerados

Se validan coordenadas y configuraciones inválidas; el conteo de vecinos en
bordes y esquinas; tableros sin minas; expansión de regiones vacías; banderas
dentro de una región expandida; descubrir una mina en el primer movimiento;
ganar al revelar la última casilla segura; y evitar cambios tras terminar la
partida. El contador puede volverse negativo si se colocan más banderas que
minas: eso representa banderas excedentes y no debe cambiar las reglas del juego.

## 4. Arquitectura y patrones de diseño

### 4.1 MVC

- **Modelo — `MinesweeperGame`:** administra casillas, estados, minas vecinas,
  expansión, victoria y derrota. `snapshot()` devuelve una representación
  inmutable que no revela minas ocultas.
- **Vista — `GameWindow`:** dibuja la cuadrícula, los controles y los mensajes.
  Convierte los eventos de ratón en llamadas al controlador y representa el
  estado recibido; no implementa las reglas.
- **Controlador — `GameController`:** crea partidas, recibe eventos de la vista,
  invoca las operaciones del modelo, calcula las banderas restantes y controla
  el temporizador.

### 4.2 Factory — creación de tableros

`MinesweeperGameFactory` centraliza la creación de partidas desde una
dificultad o configuración. La tabla `DIFFICULTY_CONFIGS` asocia cada nivel con
sus dimensiones y cantidad de minas. Esto evita repartir condicionales de
dificultad por la vista y permite agregar configuraciones desde un punto
centralizado.

### 4.3 Strategy — colocación de minas

`MinePlacementStrategy` define la operación de colocación. La fábrica puede
recibir `RandomMinePlacementStrategy` para partidas normales o
`FixedMinePlacementStrategy` para tableros deterministas. Se eligió esta
separación en lugar de incluir la aleatoriedad directamente en el motor porque
permite probar casos concretos sin depender de una distribución aleatoria.

### 4.4 Observer — actualización del estado

`MinesweeperGame.subscribe()` registra una función observadora. Después de un
cambio, el modelo envía un `GameSnapshot`; el controlador está suscrito y
actualiza la vista. El modelo no importa Tkinter ni conoce `GameWindow`. El
patrón se implementa con callbacks, no con una clase `Observer` separada.

Se usan tres patrones porque resuelven responsabilidades distintas: creación
configurable, selección de algoritmo de minas y comunicación de cambios. El
diagrama muestra las clases y sus relaciones:

![Diagrama de clases MVC del Buscaminas](../diagramas/diagrama_clases.png)

También se entregan el [archivo fuente Mermaid](../diagramas/diagrama_clases.mmd)
y el [diagrama en PDF](../diagramas/diagrama_clases.pdf).

## 5. Pruebas y estado de validación

Las pruebas unitarias cubren el modelo, las configuraciones y estrategias de la
fábrica, además del controlador y el temporizador. Para ejecutarlas desde la
raíz:

```powershell
python -m pytest -q
```

En la validación del 5 de diciembre de 2026, la suite terminó con **45 pruebas
aprobadas y 11 subtests aprobados**. La compilación de `src` y `tests` también
terminó correctamente. También se hizo una prueba de integración de la ventana
Tkinter enviando eventos al selector de dificultad y a los botones: se
comprobaron los tres tamaños y contadores, colocar una bandera con clic derecho,
el inicio del temporizador, una derrota con mina visible, una nueva partida y
una victoria; en ambos resultados se comprobó que el temporizador se detuviera
y apareciera el diálogo correspondiente. Para hacer reproducibles los resultados
se usó una fábrica de prueba con minas fijas en los flujos de victoria y derrota.
Esta fue una simulación automatizada de eventos de la GUI, no una prueba manual
con clics físicos ni una evaluación visual en distintos tamaños de pantalla.

## 6. Organización del equipo

- **Julio César Islas Espino:** estructura MVC y motor del juego.
- **Miroslava Mora Espinosa:** configuraciones de dificultad, fábrica y
  estrategias de colocación de minas.
- **Jesús Eliuth Martínez Mendoza:** interfaz gráfica.
- **Tintos Fabela Leonardo R.:** controlador, eventos y temporizador.

La integración se realizó en `main` mediante Pull Requests.
