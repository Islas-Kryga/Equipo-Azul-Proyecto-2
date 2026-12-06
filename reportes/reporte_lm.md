# Reporte de uso de modelos de lenguaje

**Proyecto:** Buscaminas — Equipo Azul
**Integrantes:** Julio César Islas Espino, Miroslava Mora Espinosa, Jesús Eliuth Martínez Mendoza y Tintos Fabela Leonardo R.

Este reporte documenta usos relevantes de modelos de lenguaje como apoyo. Las
preguntas siguientes están resumidas a partir de la conversación y no se
presentan como transcripciones literales cuando el texto original no se
conservó. El equipo debe revisar que la descripción coincida con lo que cada
integrante recuerda y realizó.

## 1. Elección de tecnología gráfica

**Modelo/herramienta:** Copilot.
**Prompt resumido:** «¿Qué biblioteca gráfica recomiendas para hacer el
Buscaminas en Python, que sea sencilla y fácil de instalar?»

**Por qué se consultó:** el equipo necesitaba escoger una interfaz gráfica
adecuada para un proyecto pequeño de escritorio.

**Qué se aprovechó:** se propuso Tkinter por ser parte de la biblioteca estándar
de Python y se recomendó mantener el motor separado de la interfaz con MVC.
El proyecto utiliza Tkinter y conserva las reglas en el modelo.

**Qué se revisó o descartó:** la recomendación no reemplazó la decisión del
equipo ni la consigna. Se verificó que Tkinter estuviera disponible en el
entorno de desarrollo y que el proyecto pudiera iniciar la ventana.

## 2. Instrucciones de ejecución y pruebas

**Modelo/herramienta:** Copilot.
**Prompt resumido:** «Ayúdame a documentar cómo ejecutar el juego y las pruebas
desde la raíz del repositorio».

**Por qué se consultó:** el README debía permitir que los integrantes instalaran
lo necesario, iniciaran la GUI y comprobaran las pruebas.

**Qué se aprovechó:** se documentó el comando de inicio de la interfaz y el
comando estándar `python -m pytest -q`.

**Error detectado y corrección:** la indicación inicial de correr pytest sin
configurar la ruta de importación no funcionó en el repositorio: la recolección
falló con `ModuleNotFoundError: No module named 'buscaminas'`. Se detectó
ejecutando el comando desde la raíz. Se añadió `pytest.ini` con
`pythonpath = src`; después de esa corrección, la suite volvió a ejecutarse y
pasó. Este error muestra por qué se deben ejecutar y comprobar las instrucciones
propuestas por un modelo.

## 3. Uso de Claude informado por el equipo

En la conversación del equipo, Miroslava indicó que utilizó Claude como apoyo
para elaborar pruebas unitarias de su módulo. No se conservó el prompt literal
ni una bitácora de qué sugerencias se aceptaron o descartaron, por lo que este
reporte no inventa esos detalles ni atribuye a Claude el error de indentación
que después se corrigió en una prueba. Si Miroslava conserva el prompt o
recuerda las correcciones concretas, se pueden agregar antes de entregar.

## 4. Responsabilidad y revisión

Los modelos se usaron como apoyo para explorar opciones, redactar instrucciones
y detectar problemas, no como sustituto de la comprensión del código. El equipo
debe poder explicar por cuenta propia el modelo independiente de Tkinter, el
flujo MVC y la función de Factory, Strategy y Observer. Toda sugerencia se debe
contrastar con el PDF, el código y las pruebas antes de incluirla en la entrega.
