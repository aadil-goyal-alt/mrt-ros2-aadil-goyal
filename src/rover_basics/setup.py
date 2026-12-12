from setuptools import find_packages, setup

package_name = 'rover_basics'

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
    maintainer='aadil-goyal',
    maintainer_email='26b2102@iitb.ac.in',
    description='Nodes needed to complete task 1 of mrt assignment 2',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'battery_node = rover_basics.battery_node:main',
            'mode_server = rover_basics.mode_server:main',
            # 'listener = rover_basics.battery_listener:main',
            # 'client = rover_basics.client_member_function:main',
        ],
    },
)
