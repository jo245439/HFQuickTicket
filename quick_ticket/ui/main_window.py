"""
Main window UI for Quick Ticket application.
"""
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QTextEdit, QComboBox,
    QPushButton, QMessageBox, QFrame
)
from PyQt6.QtGui import QFont, QPalette, QColor, QPixmap
from PyQt6.QtCore import Qt
import os
from quick_ticket.system_info.collector import get_system_info
from quick_ticket.api.itsm_api import ITSMApi
from quick_ticket.config.config import Config

class StyledFrame(QFrame):
    def __init__(self):
        super().__init__()
        self.setFrameShape(QFrame.Shape.StyledPanel)
        self.setFrameShadow(QFrame.Shadow.Raised)
        self.setStyleSheet("""
            StyledFrame {
                background-color: #ffffff;
                border-radius: 8px;
                border: 2px solid #5B2C6F;
                box-shadow: 0 2px 4px rgba(91, 44, 111, 0.08);
            }
        """)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.config = Config()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle('Quick Ticket - ITSM')
        self.setMinimumWidth(700)
        self.setMinimumHeight(600)
        self.setStyleSheet("""
            QMainWindow {
                background-color: #F6F3FA;
            }
            QLabel {
                font-size: 12px;
                font-weight: bold;
                color: #44235C;
            }
            QComboBox, QLineEdit {
                padding: 8px;
                border: 1px solid #5B2C6F;
                border-radius: 4px;
                background-color: white;
                min-width: 200px;
                color: #44235C;
            }
            QComboBox:focus, QLineEdit:focus, QTextEdit:focus {
                border: 2px solid #5B2C6F;
            }
            QComboBox::drop-down {
                border: none;
                background: #5B2C6F;
                width: 30px;
            }
            QComboBox::down-arrow {
                image: none;
                width: 18px;
                height: 18px;
            }
            QComboBox::down-arrow {
                background: transparent;
            }
            QComboBox::down-arrow {
                qproperty-pixmap: url(:/qt-project.org/styles/commonstyle/images/arrowdown-16.png);
            }
            QTextEdit {
                padding: 8px;
                border: 2px solid #5B2C6F;
                border-radius: 4px;
                background-color: white;
                color: #44235C;
                box-shadow: 0 0 0 2px #e5d6f3;
            }
            QPushButton {
                background-color: #5B2C6F;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 4px;
                font-weight: bold;
                min-width: 100px;
                letter-spacing: 0.5px;
            }
            QPushButton:hover {
                background-color: #44235C;
            }
            QPushButton:pressed {
                background-color: #32194B;
            }
        """)
        
        # Create central widget and layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)

        # Logo
        logo_label = QLabel()
        logo_path = os.path.join(os.path.dirname(__file__), 'RGB_Logo_Purple_Health_First_smaller.png')
        logo_pixmap = QPixmap(logo_path)
        # Scale the logo to a reasonable size while maintaining aspect ratio
        logo_pixmap = logo_pixmap.scaled(300, 100, Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
        logo_label.setPixmap(logo_pixmap)
        logo_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(logo_label)

        # Title
        title_label = QLabel('Create Support Ticket')
        title_label.setStyleSheet("""
            font-size: 24px;
            color: #5B2C6F;
            margin-bottom: 20px;
            font-weight: bold;
            letter-spacing: 1px;
        """)
        main_layout.addWidget(title_label, alignment=Qt.AlignmentFlag.AlignTop)

        # Content frame
        content_frame = StyledFrame()
        content_layout = QVBoxLayout(content_frame)
        content_layout.setSpacing(15)
        content_layout.setContentsMargins(20, 20, 20, 20)

        # System selection
        system_layout = QHBoxLayout()
        system_label = QLabel('System:')
        system_label.setMinimumWidth(120)
        self.system_combo = QComboBox()
        self.system_combo.addItems(self.config.get_systems())
        system_layout.addWidget(system_label)
        system_layout.addWidget(self.system_combo)
        system_layout.addStretch()
        content_layout.addLayout(system_layout)

        # Contact number
        contact_layout = QHBoxLayout()
        contact_label = QLabel('Contact Number:')
        contact_label.setMinimumWidth(120)
        self.contact_input = QLineEdit()
        self.contact_input.setPlaceholderText('Enter your contact number')
        contact_layout.addWidget(contact_label)
        contact_layout.addWidget(self.contact_input)
        contact_layout.addStretch()
        content_layout.addLayout(contact_layout)

        # Impacted User ID
        impacted_layout = QHBoxLayout()
        impacted_label = QLabel('Impacted User ID:')
        impacted_label.setMinimumWidth(120)
        self.impacted_user_input = QLineEdit()
        self.impacted_user_input.setPlaceholderText('Enter impacted user ID (e.g., AD ID or username)')
        impacted_layout.addWidget(impacted_label)
        impacted_layout.addWidget(self.impacted_user_input)
        impacted_layout.addStretch()
        content_layout.addLayout(impacted_layout)

        # Issue description
        desc_label = QLabel('Issue Description:')
        content_layout.addWidget(desc_label)
        self.description_text = QTextEdit()
        self.description_text.setPlaceholderText('Please describe your issue in detail...')
        self.description_text.setMinimumHeight(200)
        content_layout.addWidget(self.description_text)

        # Add content frame to main layout
        main_layout.addWidget(content_frame)

        # Submit button container
        button_container = QWidget()
        button_layout = QHBoxLayout(button_container)
        button_layout.setContentsMargins(0, 0, 0, 0)
        
        # Submit button
        self.submit_button = QPushButton('Submit Ticket')
        self.submit_button.setFixedWidth(200)
        self.submit_button.clicked.connect(self.submit_ticket)
        button_layout.addWidget(self.submit_button, alignment=Qt.AlignmentFlag.AlignCenter)
        
        main_layout.addWidget(button_container)

    def show_message(self, title, message, icon=QMessageBox.Icon.Information):
        msg = QMessageBox(self)
        msg.setWindowTitle(title)
        msg.setText(message)
        msg.setIcon(icon)
        msg.setStyleSheet("""
            QMessageBox {
                background-color: #f5f5f5;
            }
            QMessageBox QLabel {
                color: #333333;
                font-size: 12px;
                padding: 10px;
            }
            QPushButton {
                background-color: #007AFF;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
                min-width: 80px;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
        """)
        msg.exec()

    def submit_ticket(self):
        # Gather input data
        description = self.description_text.toPlainText()
        system = self.system_combo.currentText()
        contact_number = self.contact_input.text()

        if not description:
            self.show_message('Error', 'Please enter an issue description', QMessageBox.Icon.Warning)
            return

        # Get system information
        system_info = get_system_info()

        # Prepare ticket data
        ticket_data = {
            'description': description,
            'system': system,
            'contact_number': contact_number,
            'impacted_user_id': self.impacted_user_input.text(),
            'system_info': system_info
        }

        import json
        print("--- Ticket JSON Payload ---")
        print(json.dumps(ticket_data, indent=2))
        print("--------------------------")
        self.show_message('Success', 'Ticket JSON payload printed to command line.')
        self.description_text.clear()
        self.contact_input.clear()
        self.impacted_user_input.clear()
    