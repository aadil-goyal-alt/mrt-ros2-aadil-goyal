from setuptools import find_packages, setup

package_name = 'rover_description'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch/', ['launch/display.launch.py']),
        ('share/' + package_name + '/urdf/', ['urdf/my_robot.urdf.xacro']),
        ('share/' + package_name + '/rviz/', ['rviz/urdf.rviz']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='aadil-goyal',
    maintainer_email='26b2102@iitb.ac.in',
    description='Contains urdf and related files used to describe the rover',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        ],
    },
)
