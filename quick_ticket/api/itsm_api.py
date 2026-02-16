"""
ITSM API integration for creating tickets.
"""
import requests

class ITSMApi:
    def __init__(self, api_endpoint):
        self.api_endpoint = api_endpoint

    def create_ticket(self, ticket_data):
        """
        Create a ticket in the ITSM system.
        
        Args:
            ticket_data (dict): Dictionary containing ticket information
                Including: description, system, contact_number, system_info
        
        Returns:
            dict: Response from the ITSM system
        """
        try:
            response = requests.post(
                f"{self.api_endpoint}/tickets",
                json=ticket_data
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise Exception(f"Failed to create ticket: {str(e)}")