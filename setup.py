from setuptools import find_packages, setup


setup(
    name='ultimate-labelimg',
    version='1.8.6',
    description='Ultimate LabelImg annotation and review tool',
    packages=find_packages(),
    install_requires=[
        'PyQt5',
        'lxml',
        'Pillow',
    ],
    python_requires='>=3.9',
    entry_points={
        'console_scripts': [
            'ultimate_labelimg=ultimate_labelimg.labelImg:main',
        ],
    },
)
