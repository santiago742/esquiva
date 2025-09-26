import sys
import random
from PyQt5.QtWidgets import QApplication, QWidget, QMessageBox
from PyQt5.QtGui import QPainter, QColor, QFont, QPixmap
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtMultimedia import QSound

class EsquivaBloques(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Esquiva los Bloques Mejorado")
        self.setGeometry(300, 200, 400, 500)

        # Jugador
        self.jugador_x = 180
        self.jugador_y = 450
        self.velocidad_jugador = 20

        # Imágenes
        self.img_jugador = QPixmap("Ha.png")
        self.img_bloque = QPixmap("renegul.png")

        # Bloques
        self.bloques = []
        self.velocidad_bloques = 5

        # Puntuación y vidas
        self.puntos = 0
        self.vidas = 3

        # Sonidos (pon archivos .wav en la misma carpeta)
        self.sonido_choque = QSound("choque.wav")
        self.sonido_punto = QSound("punto.wav")

        # Temporizador del juego
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.actualizar_juego)
        self.timer.start(30)

        # Temporizador para crear bloques
        self.timer_bloques = QTimer(self)
        self.timer_bloques.timeout.connect(self.crear_bloque)
        self.timer_bloques.start(1000)

    def crear_bloque(self):
        x = random.randint(0, self.width() - 40)
        self.bloques.append([x, 0])

    def actualizar_juego(self):
        # Mover bloques hacia abajo
        for bloque in self.bloques:
            bloque[1] += self.velocidad_bloques

        # Eliminar bloques fuera de pantalla
        self.bloques = [b for b in self.bloques if b[1] < self.height()]

        # Colisiones
        for bloque in self.bloques:
            if (self.jugador_x < bloque[0] + 40 and
                self.jugador_x + 40 > bloque[0] and
                self.jugador_y < bloque[1] + 40 and
                self.jugador_y + 40 > bloque[1]):
                self.vidas -= 1
                self.sonido_choque.play()
                self.bloques.remove(bloque)
                if self.vidas == 0:
                    self.game_over()
                break

        # Aumentar puntos y dificultad
        self.puntos += 1
        if self.puntos % 100 == 0:
            self.velocidad_bloques += 1
            self.sonido_punto.play()

        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)

        # Cambiar color de fondo según dificultad
        if self.velocidad_bloques < 8:
            painter.fillRect(self.rect(), QColor(200, 255, 200))
        elif self.velocidad_bloques < 12:
            painter.fillRect(self.rect(), QColor(255, 255, 200))
        else:
            painter.fillRect(self.rect(), QColor(255, 200, 200))

        # Dibujar jugador (imagen)
        painter.drawPixmap(self.jugador_x, self.jugador_y, 40, 40, self.img_jugador)

        # Dibujar bloques (imagen)
        for bloque in self.bloques:
            painter.drawPixmap(bloque[0], bloque[1], 40, 40, self.img_bloque)

        # Dibujar puntaje y vidas
        painter.setPen(QColor(0, 0, 0))
        painter.setFont(QFont("Arial", 12))
        painter.drawText(10, 20, f"Puntos: {self.puntos}")
        painter.drawText(10, 40, f"Vidas: {self.vidas}")

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Left and self.jugador_x > 0:
            self.jugador_x -= self.velocidad_jugador
        elif event.key() == Qt.Key_Right and self.jugador_x < self.width() - 40:
            self.jugador_x += self.velocidad_jugador

    def game_over(self):
        self.timer.stop()
        self.timer_bloques.stop()
        QMessageBox.information(self, "Game Over", f"¡Has perdido!\nPuntos: {self.puntos}")
        self.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    juego = EsquivaBloques()
    juego.show()
    sys.exit(app.exec_())
