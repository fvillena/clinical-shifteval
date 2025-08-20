from setuptools import setup

setup(
    name="clinical_shifteval",
    version="0.1.0",
    description="# Clinical-ShiftEval: A framework for evaluating clinical language models",
    url="https://github.com/fvillena/clinical-shifteval",
    author="Fabián Villena",
    author_email="fvillena@dcc.uchile.cl",
    license="BSD 2-clause",
    packages=["clinical_shifteval"],
    install_requires=[],
    python_requires=">=3.10",
    extras_require={"dev": ["ipykernel==6.25.2"]},
    classifiers=[
        "Development Status :: 1 - Planning",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: BSD License",
        "Operating System :: POSIX :: Linux",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
)