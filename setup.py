from setuptools import setup,find_packages
setup(
    name="mypackage",
    version="0.1",
    packages=find_packages(exclude=['test*']),
    licence='MIT',
    description='EDSA example python package',
    long_description=open('README.md').read(),
    install_requires=['numpy'],
    url='https://github.com/Joshua-A-tech/mypackage',
    author='Joshua Muoringole',
    author_email='muorongolejoshua@gmail.com'
)