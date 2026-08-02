from glob import glob
import os

from setuptools import find_packages, setup


package_name = 'tb3_controller'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='scinolimits',
    maintainer_email='prazwaldutta7@gmail.com',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'wait_for_odom = kinematic_control_turtle_bot_3.wait_for_odom:main',
            'tb3_siegwart_controller = kinematic_control_turtle_bot_3.tb3_siegwart_controller:main',
        ],
    },
)
