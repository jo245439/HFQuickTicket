"""
Main application entry point for Quick Ticket ITSM system.
"""
import sys
import os
from PyQt6.QtWidgets import QApplication

# Add the parent directory to Python path to handle imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from quick_ticket.ui.main_window import MainWindow

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()