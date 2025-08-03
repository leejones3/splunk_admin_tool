from setuptools import setup, find_packages

setup(
    name="splunk-admin-tool",
    version="1.0.0",
    author="Advanced Splunk Administrator Tool Team",
    author_email="support@splunkadmin.tool",
    description="A comprehensive GUI-based tool for managing Splunk Cloud and Enterprise environments",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/splunk-admin-tool/splunk-admin-tool",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: System Administrators",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "aiohttp>=3.8.0",
        "cryptography>=3.4.8",
        "requests>=2.25.1",
        "Pillow>=8.3.2",
        "python-dateutil>=2.8.2",
    ],
    entry_points={
        "console_scripts": [
            "splunk-admin-tool=splunk_admin:main",
        ],
    },
)