"""
System information collector for Quick Ticket.
"""
import os
import socket
import psutil
import getpass

def get_system_info():
    """
    Collect system information including PC details, network info, and user identity.
    """
    info = {
        'hostname': socket.gethostname(),
        'username': getpass.getuser(),
        'ip_address': socket.gethostbyname(socket.gethostname()),
        'os_version': os.name,
        'cpu_usage': psutil.cpu_percent(),
        'memory_usage': psutil.virtual_memory().percent,
        'disk_usage': psutil.disk_usage('/').percent
    }
    return info