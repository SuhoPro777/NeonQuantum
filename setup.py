from setuptools import setup, find_packages

setup(
    name="neonquantum",
    version="1.0.0",
    description="NeonQuantum - Quantum computing simulation and education library.",
    author="Neon Team",
    author_email="dev@neonlib.ai",
    packages=find_packages(),
    python_requires=">=3.8",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
