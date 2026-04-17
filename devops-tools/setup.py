from setuptools import setup, find_packages

setup(
    name="devops-tools",
    version="0.1",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "deploy=tools.deploy:main",
            "backup=tools.backup:main",
            "monitor=tools.monitor:main",
        ],
    },
    install_requires=[
        "psutil"
    ],
    
)