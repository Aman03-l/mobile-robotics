from setuptools import find_packages, setup

package_name = 'lab1_turtle'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Salman Al Ghifary',
    maintainer_email='salmanalghifary05@gmail.com',
    description='Lab 1 package for Mobile Robotics: a circle_driver node that drives the turtlesim turtle in a circle.',
    license='MIT',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'circle_driver = lab1_turtle.circle_driver:main',
        ],
    },
)
