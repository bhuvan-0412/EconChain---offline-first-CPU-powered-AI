from setuptools import setup, find_packages

setup(
    name="econchain_ai",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "streamlit>=1.54.0,<2.0.0",
        "pypdf>=6.13.3,<8.0.0",
        "pytesseract==0.3.10",
        "bcrypt==4.1.2",
        "requests>=2.33.0,<3.0.0",
        "pandas>=2.0.0",
        "pillow>=12.2.0,<14.0.0",
    ],
)
