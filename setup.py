from setuptools import setup, find_packages

setup(
    name="rhizome-ai",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "torch>=2.0.0",
        "networkx>=3.0",
        "numpy>=1.24.0",
        "flask>=2.0.0",
    ],
    author="Project Mycelium",
    description="A self-morphing neural substrate for AGI.",
    long_description_content_type="text/markdown",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    python_requires='>=3.8',
)
