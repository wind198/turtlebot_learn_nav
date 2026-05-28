from setuptools import find_packages, setup

package_name = "tb3_om_cmd_mux"

setup(
    name=package_name,
    version="0.1.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", [f"resource/{package_name}"]),
        (f"share/{package_name}", ["package.xml"]),
    ],
    install_requires=["setuptools"],
    test_suite="test",
    zip_safe=True,
    maintainer="tuanlh",
    maintainer_email="todo@example.com",
    description="Velocity command arbiter.",
    license="Apache-2.0",
    entry_points={
        "console_scripts": [
            "cmd_mux = tb3_om_cmd_mux.cmd_mux:main",
        ],
    },
)
