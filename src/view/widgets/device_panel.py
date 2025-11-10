from enum import IntEnum

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QComboBox, QHBoxLayout, QGroupBox, QLabel,
    QPushButton
)

class ConnectionState(IntEnum):
    DISCONNECTED = 0
    CONNECTING = 1
    CONNECTED = 2

class ConnectButton(QPushButton):

    def __init__(self):
        super().__init__()
        self.setFixedHeight(30)
        self.set_connect()

    def set_connect(self):
        self.setText("Connect")
        self.setDisabled(False)

    def set_disconnect(self):
        self.setText("Disconnect")
        self.setDisabled(False)

    def set_connecting(self):
        self.setText("Connecting...")
        self.setDisabled(True)


class ConnectStatusIndicator(QLabel):

    def __init__(self):
        super().__init__()
        self.setTextFormat(Qt.RichText)
        self.setFixedHeight(30)
        self.setStyleSheet("border: 1px solid #ccc; padding: 4px 8px; border-radius: 4px;")
        self.set_status(ConnectionState.DISCONNECTED)
    
    def set_status(self, status: ConnectionState):
        status_map = {
            ConnectionState.DISCONNECTED: ("Status: ", "●", "Disconnected", "#6C757D"),
            ConnectionState.CONNECTING: ("Status: ", "◐", "Connecting...", "#0078D7"),
            ConnectionState.CONNECTED: ("Status: ", "●", "Connected", "#28A745"),
        }

        try:
            prefix, symbol, label, color = status_map[status]
        except KeyError as exc:
            raise ValueError(f"Invalid status: {status}") from exc

        self.setText(
            f'{prefix}<span style="color: {color};">{symbol}</span> {label}'
        )


class DevicePanel(QWidget):

    def __init__(self):
        super().__init__()
        self._init_ui() 

        self.connect_state: ConnectionState = ConnectionState.DISCONNECTED

    def _init_ui(self):
        root_layout = QVBoxLayout()
        self.setLayout(root_layout)

        self.group_box = QGroupBox()
        self.group_box.setFixedHeight(100)
        self.group_box.setTitle("Device Connection")
        self.group_box_layout = QVBoxLayout()
        self.group_box.setLayout(self.group_box_layout)

        self.col1_layout = QHBoxLayout()
        self.device_label = QLabel("Camera Device:")
        self.device_cb = QComboBox()
        self.device_cb.setFixedWidth(200)
        self.refresh_btn = QPushButton("Refresh")
        self.refresh_btn.setFixedWidth(100)
        self.device_info_btn = QPushButton("Device Info")
        self.device_info_btn.setFixedWidth(100)

        self.col2_layout = QHBoxLayout()
        self.connect_btn = ConnectButton()
        self.connect_status_indicator = ConnectStatusIndicator()


        self.col1_layout.addWidget(self.device_label)
        self.col1_layout.addSpacing(10)
        self.col1_layout.addWidget(self.device_cb)
        self.col1_layout.addSpacing(10)
        self.col1_layout.addWidget(self.refresh_btn)
        self.col1_layout.addSpacing(10)
        self.col1_layout.addWidget(self.device_info_btn)
        self.col1_layout.addStretch(1)
        self.group_box_layout.addLayout(self.col1_layout)
        self.group_box_layout.addSpacing(10)
        
        self.col2_layout.addWidget(self.connect_btn)
        self.col2_layout.addSpacing(10)
        self.col2_layout.addWidget(self.connect_status_indicator)
        self.col2_layout.addSpacing(10)
        self.col2_layout.addStretch(1)
        self.group_box_layout.addLayout(self.col2_layout)
        
        root_layout.addWidget(self.group_box)
    
    def _on_connect_btn_clicked(self):
        pass

    def _on_refresh_btn_clicked(self):
        pass

    def _on_device_info_btn_clicked(self):
        pass
