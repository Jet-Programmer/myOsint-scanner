from setuptools import setup, find_packages

setup(
    name="osint_scanner",
    version="1.0",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "osint-scan=osint_scanner.cli:main"
        ]
    },
    install_requires=[
        "requests",
        "shodan",
        "googlesearch-python"
    ],
    description="Advanced OSINT CLI tool for threat intelligence and cybercrime detection",
    author="SAY-B",
)