# src/main.py

import logging
import argparse

from PyQt5.QtWidgets import QApplication

from src.view.main_window import MainWindow
from src.controller.main_controller import MainController

logger = logging.getLogger(__name__)

def arg_parser():
    parser = argparse.ArgumentParser(description="Realsense Data Collector")

    return parser.parse_args()


def main():

    args = arg_parser()

    app = QApplication([])

    view = MainWindow()
    controller = MainController(view)

    view.show()
    app.exec_()



if __name__ == "__main__":
    main()