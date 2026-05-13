from setuptools import setup, find_packages

setup(
    name='jxplot',
    version='1.0.0',
    packages=find_packages(),
    entry_points={
        'console_scripts': [
            'jxeplot=jxplot.extract_cli:main',
            'jxvplot=jxplot.viz_cli:main',
        ]
    }
)