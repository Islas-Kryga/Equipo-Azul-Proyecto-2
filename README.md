# Equipo Azul — Proyecto 2: Buscaminas

Proyecto de Modelado y Programación para desarrollar una versión gráfica del
juego Buscaminas. La consigna completa se encuentra en
[`Proyecto2_MyP20271.pdf`](Proyecto2_MyP20271.pdf).

## Nombre del equipo

Equipo Azul

## Objetivo

Desarrollar un Buscaminas para una persona con interfaz gráfica y control por
ratón. El motor del juego debe estar separado de la interfaz, de modo que las
reglas puedan probarse sin abrir la ventana del juego.

El programa ofrecerá al menos estas dificultades:

| Nivel | Tablero | Minas |
|---|---:|---:|
| Fácil | 9 × 9 | 10 |
| Medio | 16 × 16 | 40 |
| Difícil | 16 × 30 | 99 |

Durante una partida se podrán descubrir casillas, colocar y quitar banderas,
ver la expansión automática de las casillas vacías y consultar el temporizador.
La partida termina al descubrir una mina o al revelar todas las casillas sin
mina.

## Estructura

El código se organiza separando el motor de las capas de interfaz:

```text
.
├── diagramas/  # Fuente Mermaid, PNG y PDF del diagrama MVC
├── reportes/   # Reportes técnico y de uso de modelos de lenguaje
├── src/
│   └── buscaminas/
│       ├── model/       # Estado del tablero y reglas independientes de Tkinter
│       ├── view/        # Ventana y componentes gráficos
│       └── controller/  # Eventos y comunicación entre modelo y vista
├── tests/      # Pruebas unitarias del motor
├── .gitignore
├── pytest.ini
├── requirements-dev.txt
├── Proyecto2_MyP20271.pdf
└── README.md
```

## Tecnologías

- **Python 3:** permite mantener las reglas del motor claras y fáciles de probar.
- **Tkinter:** biblioteca gráfica estándar de Python para construir la ventana
  y recibir eventos del ratón, sin agregar dependencias gráficas externas.
- **pytest:** herramienta de desarrollo para ejecutar las pruebas unitarias.

El modelo no importa Tkinter. La interfaz se comunica con el motor mediante
acciones y snapshots; el modelo publica cambios a observadores registrados sin
depender de una ventana concreta.

## Ejecución

Desde la raíz del repositorio, inicia el juego con uno de estos comandos:

**Windows PowerShell:**

```powershell
$env:PYTHONPATH = "src"
python -m buscaminas.view.game_window
```

**Linux/macOS:**

```bash
PYTHONPATH=src python3 -m buscaminas.view.game_window
```

Al ejecutar el comando se abrirá la interfaz gráfica del Buscaminas, desde la cual se podrá seleccionar la dificultad, iniciar una nueva partida, descubrir casillas y colocar o quitar banderas.

El juego cuenta con tres niveles de dificultad:

| Nivel | Tablero | Minas |
|---|---:|---:|
| Fácil | 9 × 9 | 10 |
| Medio | 16 × 16 | 40 |
| Difícil | 16 × 30 | 99 |

## Preparación y pruebas

Se necesita Python 3. Para instalar las dependencias de desarrollo:

```bash
python -m pip install -r requirements-dev.txt
```

Para ejecutar las pruebas desde la raíz del repositorio:

```bash
python -m pytest -q
```

La configuración de `pytest.ini` permite ejecutar las pruebas sin establecer
manualmente `PYTHONPATH`. Las pruebas no necesitan abrir la interfaz gráfica.

## Motor del juego

`MinesweeperGame` recibe filas, columnas y posiciones de minas, de modo que
puede usarse con la estrategia aleatoria de la partida o con posiciones fijas
en pruebas. Su API principal es:

- `reveal(row, column)`: descubre una casilla, expande los espacios vacíos y
  actualiza el estado de victoria o derrota.
- `toggle_flag(row, column)`: coloca o quita una bandera en una casilla cubierta.
- `snapshot()`: devuelve una vista inmutable del tablero sin revelar la ubicación
  de minas ocultas.
- `subscribe(callback)`: registra un observador para recibir snapshots después
  de cambios; devuelve una función para cancelar la suscripción.

`MoveResult` informa si la acción cambió el tablero, qué casillas se
descubrieron y si fue el primer descubrimiento. El controlador inicia el
temporizador con la primera acción válida (descubrir o colocar/quitar una
bandera) y lo detiene al finalizar la partida.

## Integrantes

- Julio César Islas Espino
- Jesús Eliuth Martínez Mendoza
- Miroslava Mora Espinosa
- Tintos Fabela Leonardo R.

## Entregables

- Código fuente del juego.
- Pruebas unitarias del motor.
- README con instrucciones para instalar, ejecutar y probar.
- [Reporte técnico](reportes/reporte_tecnico.md), con los patrones seleccionados
  y el diagrama de clases MVC.
- [Reporte de uso de modelo de lenguaje](reportes/reporte_lm.md).
- Diagrama de clases: [Mermaid](diagramas/diagrama_clases.mmd),
  [PNG](diagramas/diagrama_clases.png) y [PDF](diagramas/diagrama_clases.pdf).
- [Consigna del proyecto](Proyecto2_MyP20271.pdf).

## Cómo colaborar

1. Clona el repositorio:

   ```bash
   git clone https://github.com/Islas-Kryga/Equipo-Azul-Proyecto-2.git
   cd Equipo-Azul-Proyecto-2
   ```

2. Crea una rama para tu parte:

   ```bash
   git checkout -b nombre-de-tu-rama
   ```

3. Guarda los cambios y crea un commit:

   ```bash
   git add .
   git commit -m "Describe el cambio"
   ```

4. Sube la rama y abre un Pull Request hacia `main`:

   ```bash
   git push -u origin nombre-de-tu-rama
   ```

Para facilitar la integración, acuerden las interfaces entre el modelo, la
vista y el controlador antes de conectar sus módulos. No trabajen directamente
en `main`; integren los cambios mediante Pull Requests revisados por el equipo.
