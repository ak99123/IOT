from setuptools import setup
from glob import glob
import os

package_name = 'xair_execution_layer'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'worlds'), glob('worlds/*.world')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Student',
    maintainer_email='student@example.com',
    description='Temporal validation execution layer with Gazebo.',
    license='MIT',
    entry_points={
        'console_scripts': [
            'ai_simulator = xair_execution_layer.ai_simulator:main',
            'execution_layer = xair_execution_layer.execution_layer:main',
            'gazebo_robot_controller = xair_execution_layer.gazebo_robot_controller:main',
            'robot_controller = xair_execution_layer.robot_controller:main',
        ],
    },
)
