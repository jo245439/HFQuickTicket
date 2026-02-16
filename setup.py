from setuptools import setup, find_packages

setup(
    name="quick_ticket",
    version="0.1",
    packages=find_packages(),
    install_requires=[
        'PyQt6',
        'requests',
        'psutil',
    ],
    entry_points={
        'console_scripts': [
            'quick-ticket=quick_ticket.main:main',
        ],
    },
)