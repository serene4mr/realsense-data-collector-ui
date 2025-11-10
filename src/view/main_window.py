from PyQt5.QtWidgets import QMainWindow, QVBoxLayout, QWidget

from src.view.widgets.device_panel import DevicePanel
from src.view.widgets.camera_display import CameraDisplay


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Realsense Data Collector")
        self.setFixedSize(800, 600)

        self._init_ui()
        self.show()

    def _init_ui(self):
        central = QWidget(self)
        layout = QVBoxLayout(central)

        self.device_panel = DevicePanel()
        self.camera_display = CameraDisplay()

        layout.addWidget(self.device_panel)
        layout.addWidget(self.camera_display)

        self.setCentralWidget(central)