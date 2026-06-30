from setuptools import setup, find_packages

setup(
    name="econchain_ai",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "streamlit==1.32.0",
        "pypdf==4.2.0",
        "pytesseract==0.3.10",
        "bcrypt==4.1.2",
        "requests==2.32.3",
        "pandas>=2.0.0",
    ],
)
