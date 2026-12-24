import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'robot_navigation'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        (
            "share/ament_index/resource_index/packages",
            ["resource/" + package_name],
        ),
        (
            "share/" + package_name,
            ["package.xml"],
        ),
        (
            os.path.join("share", package_name, "launch"),
            glob("launch/*.launch.py"),
        ),
        (
            os.path.join("share", package_name, "config"),
            glob("config/*"),
        ),
        
        (
            os.path.join(
                "share",
                package_name,
                "maps",
                "rooms",
            ),
            [
                "maps/rooms/room_map.pgm",
                "maps/rooms/room_map.yaml",
            ],
        ),
        (
            os.path.join("share", package_name, "rviz"),
            glob("rviz/*"),
        ),
    ],
    
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='aniket',
    maintainer_email='aniketp7272@gmail.com',
    description='Robot Navigation package for Assignment 3',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'auto_patrol = robot_navigation.scripts.auto_patrol:main',
        ],
    },
)