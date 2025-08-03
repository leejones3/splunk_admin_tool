# Advanced Splunk Administrator Tool

A comprehensive, professional-grade GUI application for managing Splunk Cloud and Enterprise environments.

## Features
- Multi-environment management with secure credential storage
- Complete CRUD operations on all Splunk objects
- Advanced GUI with tooltips and tabbed interface
- Backup/restore capabilities
- Performance optimizations with async operations
- Professional packaging for .DEB and .MSI

## Installation

### From Packages
- **Linux**: `sudo dpkg -i splunk-admin-tool_1.0.0_amd64.deb`
- **Windows**: Run `SplunkAdminTool_v1.0.0_Setup.msi`

### From Source
```bash
pip install -r requirements.txt
python splunk_admin.py
```

## Building Packages
```bash
# Build all packages
python build_packages.py all

# Linux DEB package
python build_packages.py deb

# Windows MSI package  
python build_packages.py msi
```

## Requirements
- Python 3.8+
- tkinter (usually included with Python)
- See requirements.txt for full list

## License
MIT License - see LICENSE file for details.