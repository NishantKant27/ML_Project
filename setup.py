from setuptools import find_packages, setup
from typing import List

HYPEN_E_DOT = '-e .'

def get_requirements(file_path: str) -> List[str]:
    requirements = []
    with open(file_path) as f_obj:
        requirements = f_obj.readlines()
        requirements = [req.strip() for req in requirements]

        if HYPEN_E_DOT in requirements:
            requirements.remove(HYPEN_E_DOT)

    return requirements

setup(
    name="ML_Project",
    version="0.0.1",
    author="Nishant Kant",
    author_email="nishantkant27@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements("requirements.txt"),
)