from setuptools import find_packages, setup

package_name = 'rover_brain'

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
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'mode_server_c1 = rover_brain.c1_mode_server:main_mode',
            'health_node_c1 = rover_brain.c1_mode_server:main_health',

            'mode_server_c2 = rover_brain.c2_mode_server:main',

            'counter_pub_c3 = rover_brain.c3_counter_pub:main',
            'counter_sub_c3 = rover_brain.c3_counter_sub:main',

            'waypoint_driver_c5 = rover_brain.c5_waypoint_driver:main',
        ],
    },
)
