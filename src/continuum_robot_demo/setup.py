from setuptools import find_packages, setup

package_name = "continuum_robot_demo"

setup(
    name=package_name,
    version="0.0.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Michael Behrens",
    maintainer_email="uxvhg@student.kit.edu",
    description="TODO: Package description",
    license="TODO: License declaration",
    tests_require=["pytest"],
    entry_points={
        "console_scripts": [
            "cos_joint_broadcaster = continuum_robot_demo.cos_joint_broadcaster:main",
            "forward_controller_demo = continuum_robot_demo.forward_controller_demo:main",
            "softjtc_demo = continuum_robot_demo.softjtc_demo:main",
            "gamepad_controller = continuum_robot_demo.gamepad_controller:main",
        ],
    },
)
