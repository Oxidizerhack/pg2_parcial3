from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="jhonny_antoni_quispe_mamani_pg2_tecba",
    version="0.0.1",
    author="Jhonny Antoni Quispe Mamani",
    author_email="jhonnyantoquispe@gmail.com",
    description="Librería básica para validación de datos personales y de contacto con patrón Builder",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Oxidizerhack/pg2_parcial3",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[],
    extras_require={
        "dev": [
            "pytest>=7.4.0",
            "pytest-cov>=4.1.0",
        ],
    },
)