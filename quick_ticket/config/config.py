"""
Configuration management for the Quick Ticket application.
"""
import json
import os

CONFIG_FILE = 'config.json'

class Config:
    def __init__(self):
        self.config_path = os.path.join(os.path.dirname(__file__), CONFIG_FILE)
        self.load_config()

    def load_config(self):
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r') as f:
                self.settings = json.load(f)
        else:
            self.settings = {
                'api_endpoint': '',
                'systems': ['Epic', 'PACS', 'M365', 'Hardware'],
            }
            self.save_config()

    def save_config(self):
        with open(self.config_path, 'w') as f:
            json.dump(self.settings, f, indent=4)

    def get_systems(self):
        return self.settings.get('systems', [])