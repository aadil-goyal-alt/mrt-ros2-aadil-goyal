from setuptools import find_packages, setup

package_name = 'rover_gazebo'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/model/', ['model/robot.urdf.xacro', 'model/robot.gazebo']),
        ('share/' + package_name + '/launch/', ['launch/gazebo_model.launch.py']),
        ('share/' + package_name + '/parameters/', ['parameters/bridge_parameters.yaml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='aadil-goyal',
    maintainer_email='26b2102@iitb.ac.in',
    description='This package handles gazebo stuff',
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
