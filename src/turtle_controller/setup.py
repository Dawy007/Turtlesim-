import os
from setuptools import find_packages, setup

package_name = 'turtle_controller'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # Install all launch files
        (os.path.join('share', package_name, 'launch'),
            ['launch/' + f for f in os.listdir('launch')]),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='dawy',
    maintainer_email='dawy@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': ['pytest'],
    },
    entry_points={
        'console_scripts': [
            "shape_Node = turtle_controller.shape_Node:main",
            "turtle_Commander = turtle_controller.turtle_Commander:main",
        ],
    },
)
