from setuptools import setup, find_packages

setup(
    name="balorg-mine",
    version="1.0.0",
    description="A fully decorated mining game featuring Balrog's mine",
    author="Balorg Mine Team",
    packages=find_packages(),
    install_requires=[],
    python_requires=">=3.7",
    entry_points={
        "console_scripts": [
            "balorg-mine=balorg_mine.main:main",
        ],
    },
)
