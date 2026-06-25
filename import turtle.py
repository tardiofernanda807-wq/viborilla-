import turtle
import time
import random

# Configuración de la velocidad del juego (en segundos)
retraso = 0.1

# Marcador de puntos MODIFICADO PARA LA TAREA
puntuacion = 0
puntuacion_alta = 1500  # El récord ahora inicia en 500

# --- CONFIGURACIÓN DE LA PANTALLA ---
ventana = turtle.Screen()
ventana.title("Juego de la Viborita")
ventana.bgcolor("black")
ventana.setup(width=600, height=600)
ventana.tracer(0) 

# --- CABEZA DE LA VIBORITA ---
cabeza = turtle.Turtle()
cabeza.speed(0)
cabeza.shape("square")
cabeza.color("pink")
cabeza.penup() 
cabeza.goto(0, 0)
cabeza.direction = "stop"

# --- COMIDA ---
comida = turtle.Turtle()
comida.speed(0)
comida.shape("circle")
comida.color("orange")
comida.penup()
comida.goto(0, 100)

# --- CUERPO ---
segmentos = []

# --- TEXTO DEL MARCADOR ---
texto = turtle.Turtle()
texto.speed(0)
texto.color("white")
texto.penup()
texto.hideturtle()
texto.goto(0, 260)
# Se actualiza el texto inicial para que muestre el nuevo récord
texto.write(f"Puntos: {puntuacion}   Record: {puntuacion_alta}", align="center", font=("Courier", 24, "normal"))

# --- FUNCIONES DE MOVIMIENTO ---
def ir_arriba():
    if cabeza.direction != "down":
        cabeza.direction = "up"

def ir_abajo():
    if cabeza.direction != "up":
        cabeza.direction = "down"

def ir_izquierda():
    if cabeza.direction != "right":
        cabeza.direction = "left"

def ir_derecha():
    if cabeza.direction != "left":
        cabeza.direction = "right"

def mover():
    if cabeza.direction == "up":
        y = cabeza.ycor()
        cabeza.sety(y + 20)

    if cabeza.direction == "down":
        y = cabeza.ycor()
        cabeza.sety(y - 20)

    if cabeza.direction == "left":
        x = cabeza.xcor()
        cabeza.setx(x - 20)

    if cabeza.direction == "right":
        x = cabeza.xcor()
        cabeza.setx(x + 20)

# --- CONTROLES DEL TECLADO ---
ventana.listen()
ventana.onkeypress(ir_arriba, "Up")
ventana.onkeypress(ir_abajo, "Down")
ventana.onkeypress(ir_izquierda, "Left")
ventana.onkeypress(ir_derecha, "Right")

# --- BUCLE PRINCIPAL DEL JUEGO ---
while True:
    ventana.update()

    # 1. Colisiones con los bordes
    if cabeza.xcor() > 290 or cabeza.xcor() < -290 or cabeza.ycor() > 290 or cabeza.ycor() < -290:
        time.sleep(1)
        cabeza.goto(0, 0)
        cabeza.direction = "stop"

        for segmento in segmentos:
            segmento.goto(1000, 1000)
        segmentos.clear()

        # Al reiniciar el juego por perder, mantiene el récord en 500 (o más si lo superaste)
        puntuacion = 0
        texto.clear()
        texto.write(f"Puntos: {puntuacion}   Record: {puntuacion_alta}", align="center", font=("Courier", 24, "normal"))

    # 2. Colisión con la comida
    if cabeza.distance(comida) < 20:
        x = random.randint(-280, 280) // 20 * 20
        y = random.randint(-280, 280) // 20 * 20
        comida.goto(x, y)

        nuevo_segmento = turtle.Turtle()
        nuevo_segmento.speed(0)
        nuevo_segmento.shape("square")
        nuevo_segmento.color("lightgreen")
        nuevo_segmento.penup()
        segmentos.append(nuevo_segmento)

        puntuacion += 10
        if puntuacion > puntuacion_alta:
            puntuacion_alta = puntuacion
        
        texto.clear()
        texto.write(f"Puntos: {puntuacion}   Record: {puntuacion_alta}", align="center", font=("Courier", 24, "normal"))

    # 3. Mover el cuerpo
    for indice in range(len(segmentos) - 1, 0, -1):
        x = segmentos[indice - 1].xcor()
        y = segmentos[indice - 1].ycor()
        segmentos[indice].goto(x, y)

    if len(segmentos) > 0:
        x = cabeza.xcor()
        y = cabeza.ycor()
        segmentos[0].goto(x, y)

    mover()

    # 4. Colisiones con el propio cuerpo
    for segmento in segmentos:
        if segmento.distance(cabeza) < 20:
            time.sleep(1)
            cabeza.goto(0, 0)
            cabeza.direction = "stop"

            for seg in segmentos:
                seg.goto(1000, 1000)
            segmentos.clear()

            puntuacion = 0
            texto.clear()
            texto.write(f"Puntos: {puntuacion}   Record: {puntuacion_alta}", align="center", font=("Courier", 24, "normal"))

    time.sleep(retraso)