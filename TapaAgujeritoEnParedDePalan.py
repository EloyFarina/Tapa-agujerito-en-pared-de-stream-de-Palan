import sys
import numpy as np
import mss
import pygetwindow as gw
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QComboBox, QPushButton, QLabel, QRadioButton, QButtonGroup
)
from PyQt6.QtCore import Qt, QTimer, QRect, pyqtSignal
from PyQt6.QtGui import QImage, QPixmap, QPainter, QColor, QPen


# --- 1. Overlay visual multi-monitor para seleccionar el rectángulo ---
class RegionSelector(QWidget):
    region_selected = pyqtSignal(QRect)

    def __init__(self):
        super().__init__()
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )
        # virtualGeometry() abarca TODOS los monitores conectados (incluyendo coords negativas)
        virtual_screen = QApplication.primaryScreen().virtualGeometry()
        self.setGeometry(virtual_screen)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setCursor(Qt.CursorShape.CrossCursor)
        self.start_point = None
        self.end_point = None

    def paintEvent(self, event):
        painter = QPainter(self)
        # Fondo oscuro sutil en todos los monitores
        painter.fillRect(self.rect(), QColor(0, 0, 0, 50))
        if self.start_point and self.end_point:
            rect = QRect(self.start_point, self.end_point).normalized()
            painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_Clear)
            painter.fillRect(rect, Qt.GlobalColor.transparent)
            painter.setCompositionMode(QPainter.CompositionMode.CompositionMode_SourceOver)
            painter.setPen(QPen(QColor(255, 230, 0), 2))
            painter.drawRect(rect)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.start_point = event.pos()
            self.end_point = event.pos()
            self.update()

    def mouseMoveEvent(self, event):
        if self.start_point:
            self.end_point = event.pos()
            self.update()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and self.start_point:
            local_rect = QRect(self.start_point, self.end_point).normalized()
            self.close()
            if local_rect.width() > 2 and local_rect.height() > 2:
                # Convertir a coordenadas globales reales (clave si hay monitores a la izquierda/arriba)
                global_top_left = self.mapToGlobal(local_rect.topLeft())
                global_rect = QRect(global_top_left, local_rect.size())
                self.region_selected.emit(global_rect)


# --- 2. El Parche (Overlay de píxeles clonados) ---
class ClonePatch(QWidget):
    def __init__(self, target_window_title, rel_rect, side="right"):
        super().__init__()
        self.target_title = target_window_title
        self.rel_rect = rel_rect  # Posición relativa a la ventana de Chrome/Firefox
        self.side = side          # "left" o "right"

        # Sin bordes, siempre arriba y deja pasar los clics
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool |
            Qt.WindowType.WindowTransparentForInput
        )
        self.label = QLabel(self)
        self.sct = mss.mss()

        # Timer a ~60 FPS
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_patch)
        self.timer.start(16)

    def update_patch(self):
        windows = gw.getWindowsWithTitle(self.target_title)
        if not windows:
            self.hide()
            return

        win = windows[0]
        if win.isMinimized:
            self.hide()
            return

        dest_x = win.left + self.rel_rect.x()
        dest_y = win.top + self.rel_rect.y()
        w = self.rel_rect.width()
        h = self.rel_rect.height()

        if self.side == "right":
            src_x = dest_x + w
        else:
            src_x = dest_x - w
        src_y = dest_y

        self.setGeometry(dest_x, dest_y, w, h)
        self.label.setGeometry(0, 0, w, h)
        if not self.isVisible():
            self.show()

        monitor = {"top": src_y, "left": src_x, "width": w, "height": h}
        try:
            sct_img = self.sct.grab(monitor)
            img_np = np.array(sct_img)
            q_img = QImage(
                img_np.data, w, h, img_np.strides[0], QImage.Format.Format_ARGB32
            )
            self.label.setPixmap(QPixmap.fromImage(q_img))
        except Exception:
            pass


# --- 3. Panel de Control Principal ---
class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Tapa agujerito pared de Palan")
        self.setFixedSize(400, 220)
        self.patch = None
        self.selector = None

        layout = QVBoxLayout()

        # Selector de ventana
        layout.addWidget(QLabel("1. Elegí la ventana (Chrome/Firefox):"))
        win_row = QHBoxLayout()
        self.win_combo = QComboBox()
        self.refresh_btn = QPushButton("↻")
        self.refresh_btn.setFixedWidth(30)
        self.refresh_btn.clicked.connect(self.load_windows)
        win_row.addWidget(self.win_combo)
        win_row.addWidget(self.refresh_btn)
        layout.addLayout(win_row)

        # Selector de lado
        layout.addWidget(QLabel("2. ¿De qué lado copiar la pared?"))
        side_row = QHBoxLayout()
        self.radio_left = QRadioButton("Izquierda")
        self.radio_right = QRadioButton("Derecha")
        self.radio_right.setChecked(True)
        group = QButtonGroup(self)
        group.addButton(self.radio_left)
        group.addButton(self.radio_right)
        side_row.addWidget(self.radio_left)
        side_row.addWidget(self.radio_right)
        layout.addLayout(side_row)

        # Botones de acción
        self.select_btn = QPushButton("3. Marcar rectángulo sobre el agujero")
        self.select_btn.setStyleSheet(
            "background-color: #ffd700; color: black; font-weight: bold; padding: 8px;"
        )
        self.select_btn.clicked.connect(self.start_selection)
        layout.addWidget(self.select_btn)

        self.stop_btn = QPushButton("Quitar parche")
        self.stop_btn.clicked.connect(self.stop_patch)
        self.stop_btn.setEnabled(False)
        layout.addWidget(self.stop_btn)

        self.setLayout(layout)
        self.load_windows()

    def load_windows(self):
        self.win_combo.clear()
        titles = [w.title for w in gw.getAllWindows() if w.title.strip()]
        browser_titles = [
            t for t in titles
            if "chrome" in t.lower() or "firefox" in t.lower() or "youtube" in t.lower()
        ]
        for t in (browser_titles or titles):
            self.win_combo.addItem(t)

    def start_selection(self):
        self.stop_patch()
        self.hide()
        QTimer.singleShot(200, self._open_selector)

    def _open_selector(self):
        self.selector = RegionSelector()
        self.selector.region_selected.connect(self.on_region_selected)
        self.selector.show()

    def on_region_selected(self, abs_rect):
        self.show()
        title = self.win_combo.currentText()
        windows = gw.getWindowsWithTitle(title)
        if not windows:
            return

        win = windows[0]
        rel_rect = QRect(
            abs_rect.x() - win.left,
            abs_rect.y() - win.top,
            abs_rect.width(),
            abs_rect.height()
        )
        side = "right" if self.radio_right.isChecked() else "left"
        self.patch = ClonePatch(title, rel_rect, side)
        self.patch.show()
        self.stop_btn.setEnabled(True)

    def stop_patch(self):
        if self.patch:
            self.patch.timer.stop()
            self.patch.close()
            self.patch = None
        self.stop_btn.setEnabled(False)

    def closeEvent(self, event):
        self.stop_patch()
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())