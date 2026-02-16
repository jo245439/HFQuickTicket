# Quick Ticket ITSM

A desktop application for creating ITSM incident tickets with system information.

## Features

- Simple form interface for creating tickets
- Automatic collection of system information
- Integration with ITSM system via API
- Configurable system list

## Requirements

- Python 3.x
- PyQt6
- requests
- psutil

## Installation

1. Clone this repository
2. Install dependencies:
   ```bash
   pip install PyQt6 requests psutil
   ```

## Configuration

Edit `quick_ticket/config/config.json` to set:
- API endpoint for your ITSM system
- List of available systems

## Running the Application

```bash
python -m quick_ticket.main
```