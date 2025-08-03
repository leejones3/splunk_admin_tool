# setup.py - Python package setup script
"""
Setup script for Advanced Splunk Administrator Tool
"""

from setuptools import setup, find_packages
import os

# Read requirements
def read_requirements():
    req_path = os.path.join(os.path.dirname(__file__), 'requirements.txt')
    if os.path.exists(req_path):
        with open(req_path, 'r') as f:
            return [line.strip() for line in f if line.strip() and not line.startswith('#')]
    return []

# Read long description
def read_long_description():
    readme_path = os.path.join(os.path.dirname(__file__), 'README.md')
    if os.path.exists(readme_path):
        with open(readme_path, 'r', encoding='utf-8') as f:
            return f.read()
    return "Advanced Splunk Administrator Tool"

setup(
    name="splunk-admin-tool",
    version="1.0.0",
    author="Advanced Splunk Administrator Tool Team",
    author_email="support@splunkadmin.tool",
    description="A comprehensive GUI-based tool for managing Splunk Cloud and Enterprise environments",
    long_description=read_long_description(),
    long_description_content_type="text/markdown",
    url="https://github.com/splunk-admin-tool/splunk-admin-tool",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: System Administrators",
        "Intended Audience :: Information Technology",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: System :: Systems Administration",
        "Topic :: Internet :: WWW/HTTP :: Dynamic Content",
        "Topic :: Software Development :: Libraries :: Application Frameworks",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    entry_points={
        "console_scripts": [
            "splunk-admin-tool=splunk_admin.main:main",
        ],
        "gui_scripts": [
            "splunk-admin-gui=splunk_admin.main:main",
        ],
    },
    include_package_data=True,
    package_data={
        "splunk_admin": [
            "assets/*",
            "templates/*",
            "config/*",
        ],
    },
    extras_require={
        "dev": [
            "pytest>=6.0",
            "pytest-asyncio>=0.18.0",
            "black>=22.0",
            "flake8>=4.0",
            "mypy>=0.910",
        ],
        "build": [
            "pyinstaller>=5.0",
            "cx_Freeze>=6.0",
        ],
    },
    project_urls={
        "Bug Reports": "https://github.com/splunk-admin-tool/splunk-admin-tool/issues",
        "Source": "https://github.com/splunk-admin-tool/splunk-admin-tool",
        "Documentation": "https://splunk-admin-tool.readthedocs.io/",
    },
)

# ==============================================================================
# requirements.txt - Python dependencies
# ==============================================================================

"""
# Core dependencies
tkinter>=8.6  # GUI framework (usually included with Python)
aiohttp>=3.8.0  # Async HTTP client
asyncio>=3.4.4  # Async programming support
cryptography>=3.4.8  # Encryption and security
requests>=2.25.1  # HTTP requests (fallback)
sqlite3>=3.35.0  # Database (usually included with Python)

# Optional dependencies for enhanced features
Pillow>=8.3.2  # Image processing for icons and UI
aiofiles>=0.7.0  # Async file operations
python-dateutil>=2.8.2  # Date/time utilities
configparser>=5.0.2  # Configuration file parsing

# Development and testing
pytest>=6.2.4
pytest-asyncio>=0.15.1
pytest-cov>=2.12.1
black>=21.6b0
flake8>=3.9.2
mypy>=0.910

# Packaging and distribution
pyinstaller>=4.5.1
cx_Freeze>=6.8
wheel>=0.36.2
twine>=3.4.2
"""

# ==============================================================================
# MANIFEST.in - Package manifest for additional files
# ==============================================================================

"""
include README.md
include LICENSE
include requirements.txt
include CHANGELOG.md
recursive-include splunk_admin/assets *
recursive-include splunk_admin/templates *
recursive-include splunk_admin/config *
recursive-include docs *
recursive-exclude * __pycache__
recursive-exclude * *.py[co]
"""

# ==============================================================================
# build_packages.py - Main packaging script
# ==============================================================================

#!/usr/bin/env python3
"""
Build script for creating .DEB and .MSI packages
"""

import os
import sys
import subprocess
import shutil
import platform
from pathlib import Path
import tempfile
import json

class PackageBuilder:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.dist_dir = self.project_root / "dist"
        self.build_dir = self.project_root / "build"
        self.temp_dir = None
        
    def clean_build_dirs(self):
        """Clean previous build artifacts"""
        print("Cleaning build directories...")
        for dir_path in [self.dist_dir, self.build_dir]:
            if dir_path.exists():
                shutil.rmtree(dir_path)
            dir_path.mkdir(parents=True, exist_ok=True)
    
    def create_pyinstaller_spec(self):
        """Create PyInstaller spec file"""
        spec_content = '''
# -*- mode: python ; coding: utf-8 -*-
import sys
from pathlib import Path

block_cipher = None

# Additional files to include
added_files = [
    ('splunk_admin/assets', 'assets'),
    ('splunk_admin/config', 'config'),
    ('README.md', '.'),
    ('LICENSE', '.'),
]

a = Analysis(
    ['splunk_admin.py'],
    pathex=[],
    binaries=[],
    datas=added_files,
    hiddenimports=[
        'tkinter',
        'tkinter.ttk',
        'tkinter.scrolledtext',
        'tkinter.filedialog',
        'tkinter.messagebox',
        'tkinter.simpledialog',
        'aiohttp',
        'asyncio',
        'cryptography',
        'sqlite3',
        'json',
        'base64',
        'hashlib',
        'logging',
        'threading',
        'datetime',
        'pathlib',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='splunk-admin-tool',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,  # Set to True for debug console
    disable_windowed_traceback=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='assets/splunk_admin.ico' if Path('assets/splunk_admin.ico').exists() else None,
)

# For Windows, create installer-friendly structure
if sys.platform.startswith('win'):
    coll = COLLECT(
        exe,
        a.binaries,
        a.zipfiles,
        a.datas,
        strip=False,
        upx=True,
        upx_exclude=[],
        name='splunk-admin-tool'
    )
'''
        
        spec_file = self.project_root / "splunk_admin_tool.spec"
        with open(spec_file, 'w') as f:
            f.write(spec_content)
        
        return spec_file
    
    def build_executable(self):
        """Build standalone executable using PyInstaller"""
        print("Building standalone executable...")
        
        spec_file = self.create_pyinstaller_spec()
        
        cmd = [
            sys.executable, "-m", "PyInstaller",
            "--clean",
            "--noconfirm",
            str(spec_file)
        ]
        
        try:
            subprocess.run(cmd, check=True, cwd=self.project_root)
            print("✓ Executable built successfully")
            return True
        except subprocess.CalledProcessError as e:
            print(f"✗ Failed to build executable: {e}")
            return False
    
    def build_deb_package(self):
        """Build .DEB package for Debian/Ubuntu"""
        if platform.system() != "Linux":
            print("⚠ DEB package building is only supported on Linux")
            return False
        
        print("Building .DEB package...")
        
        # Create debian package structure
        deb_dir = self.build_dir / "debian_package"
        
        # Package metadata
        package_name = "splunk-admin-tool"
        version = "1.0.0"
        architecture = "amd64"
        
        # Create directory structure
        debian_dirs = [
            deb_dir / "DEBIAN",
            deb_dir / "usr" / "local" / "bin",
            deb_dir / "usr" / "local" / "lib" / package_name,
            deb_dir / "usr" / "share" / "applications",
            deb_dir / "usr" / "share" / "doc" / package_name,
            deb_dir / "usr" / "share" / "pixmaps",
        ]
        
        for dir_path in debian_dirs:
            dir_path.mkdir(parents=True, exist_ok=True)
        
        # Create control file
        control_content = f"""Package: {package_name}
Version: {version}
Section: admin
Priority: optional
Architecture: {architecture}
Depends: python3 (>= 3.8), python3-tk, python3-pip
Maintainer: Splunk Admin Tool Team <support@splunkadmin.tool>
Description: Advanced Splunk Administrator Tool
 A comprehensive GUI-based tool for managing Splunk Cloud and Enterprise
 environments. Features include multi-environment management, object CRUD
 operations, backup/restore capabilities, and advanced security features.
 .
 This tool supports both Splunk Cloud and Enterprise installations with
 secure credential storage and comprehensive audit logging.
Homepage: https://github.com/splunk-admin-tool/splunk-admin-tool
"""
        
        with open(deb_dir / "DEBIAN" / "control", 'w') as f:
            f.write(control_content)
        
        # Create postinst script
        postinst_content = """#!/bin/bash
set -e

# Install Python dependencies
pip3 install --user aiohttp cryptography requests || true

# Create application directory if it doesn't exist
mkdir -p /usr/local/lib/splunk-admin-tool

# Set proper permissions
chmod 755 /usr/local/bin/splunk-admin-tool
chmod -R 755 /usr/local/lib/splunk-admin-tool

echo "Splunk Admin Tool installation completed successfully!"
echo "Run 'splunk-admin-tool' to start the application."

exit 0
"""
        
        with open(deb_dir / "DEBIAN" / "postinst", 'w') as f:
            f.write(postinst_content)
        os.chmod(deb_dir / "DEBIAN" / "postinst", 0o755)
        
        # Create prerm script
        prerm_content = """#!/bin/bash
set -e

echo "Removing Splunk Admin Tool..."

exit 0
"""
        
        with open(deb_dir / "DEBIAN" / "prerm", 'w') as f:
            f.write(prerm_content)
        os.chmod(deb_dir / "DEBIAN" / "prerm", 0o755)
        
        # Copy application files
        app_lib_dir = deb_dir / "usr" / "local" / "lib" / package_name
        
        # Copy main application
        shutil.copy2(self.project_root / "splunk_admin.py", app_lib_dir)
        
        # Copy additional files
        for file_name in ["requirements.txt", "README.md", "LICENSE"]:
            file_path = self.project_root / file_name
            if file_path.exists():
                shutil.copy2(file_path, app_lib_dir)
        
        # Create launcher script
        launcher_content = f"""#!/bin/bash
# Splunk Admin Tool Launcher

export PYTHONPATH="/usr/local/lib/{package_name}:$PYTHONPATH"
cd "/usr/local/lib/{package_name}"

# Check for Python 3
if command -v python3 &> /dev/null; then
    python3 splunk_admin.py "$@"
elif command -v python &> /dev/null; then
    python splunk_admin.py "$@"
else
    echo "Error: Python 3 is required but not found."
    echo "Please install Python 3.8 or later."
    exit 1
fi
"""
        
        with open(deb_dir / "usr" / "local" / "bin" / package_name, 'w') as f:
            f.write(launcher_content)
        os.chmod(deb_dir / "usr" / "local" / "bin" / package_name, 0o755)
        
        # Create desktop entry
        desktop_content = f"""[Desktop Entry]
Version=1.0
Type=Application
Name=Splunk Admin Tool
Comment=Advanced Splunk Administrator Tool
Exec=/usr/local/bin/{package_name}
Icon=splunk-admin-tool
Terminal=false
StartupNotify=true
Categories=System;Monitor;Network;
Keywords=splunk;admin;management;monitoring;
"""
        
        with open(deb_dir / "usr" / "share" / "applications" / f"{package_name}.desktop", 'w') as f:
            f.write(desktop_content)
        
        # Copy documentation
        doc_dir = deb_dir / "usr" / "share" / "doc" / package_name
        
        # Create changelog
        changelog_content = f"""splunk-admin-tool ({version}) stable; urgency=medium

  * Initial release
  * Multi-environment Splunk management
  * Secure credential storage
  * Object CRUD operations
  * Backup and restore capabilities
  * Advanced GUI with tooltips
  * Comprehensive audit logging

 -- Splunk Admin Tool Team <support@splunkadmin.tool>  {subprocess.check_output(['date', '-R']).decode().strip()}
"""
        
        with open(doc_dir / "changelog", 'w') as f:
            f.write(changelog_content)
        
        # Create copyright file
        copyright_content = """Format: https://www.debian.org/doc/packaging-manuals/copyright-format/1.0/
Upstream-Name: splunk-admin-tool
Upstream-Contact: support@splunkadmin.tool
Source: https://github.com/splunk-admin-tool/splunk-admin-tool

Files: *
Copyright: 2024 Splunk Admin Tool Team
License: MIT

License: MIT
 Permission is hereby granted, free of charge, to any person obtaining a copy
 of this software and associated documentation files (the "Software"), to deal
 in the Software without restriction, including without limitation the rights
 to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
 copies of the Software, and to permit persons to whom the Software is
 furnished to do so, subject to the following conditions:
 .
 The above copyright notice and this permission notice shall be included in all
 copies or substantial portions of the Software.
 .
 THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
 IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
 FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
 AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
 LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
 OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
 SOFTWARE.
"""
        
        with open(doc_dir / "copyright", 'w') as f:
            f.write(copyright_content)
        
        # Compress changelog
        subprocess.run(["gzip", "-9", str(doc_dir / "changelog")], check=True)
        
        # Build the package
        deb_filename = f"{package_name}_{version}_{architecture}.deb"
        deb_path = self.dist_dir / deb_filename
        
        try:
            subprocess.run([
                "dpkg-deb", "--build", "--root-owner-group",
                str(deb_dir), str(deb_path)
            ], check=True)
            
            print(f"✓ DEB package created: {deb_path}")
            
            # Verify package
            subprocess.run(["dpkg", "--info", str(deb_path)], check=True)
            
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"✗ Failed to build DEB package: {e}")
            return False
    
    def build_msi_package(self):
        """Build .MSI package for Windows"""
        if platform.system() != "Windows":
            print("⚠ MSI package building requires Windows and WiX Toolset")
            return False
        
        print("Building .MSI package...")
        
        # Check for WiX toolset
        wix_paths = [
            "C:\\Program Files (x86)\\WiX Toolset v3.11\\bin",
            "C:\\Program Files\\WiX Toolset v3.11\\bin",
            "C:\\WiX\\bin",
        ]
        
        candle_exe = None
        light_exe = None
        
        for wix_path in wix_paths:
            candle_path = Path(wix_path) / "candle.exe"
            light_path = Path(wix_path) / "light.exe"
            if candle_path.exists() and light_path.exists():
                candle_exe = str(candle_path)
                light_exe = str(light_path)
                break
        
        if not candle_exe:
            print("✗ WiX Toolset not found. Please install WiX Toolset v3.11 or later.")
            print("  Download from: https://wixtoolset.org/releases/")
            return False
        
        # Create WiX source file
        wxs_content = '''<?xml version="1.0" encoding="UTF-8"?>
<Wix xmlns="http://schemas.microsoft.com/wix/2006/wi">
  
  <!-- Product definition -->
  <Product Id="*" 
           Name="Advanced Splunk Administrator Tool" 
           Language="1033" 
           Version="1.0.0" 
           Manufacturer="Splunk Admin Tool Team" 
           UpgradeCode="12345678-1234-1234-1234-123456789012">
    
    <Package InstallerVersion="200" 
             Compressed="yes" 
             InstallScope="perMachine" 
             Description="Advanced Splunk Administrator Tool Installer"
             Comments="A comprehensive GUI-based tool for managing Splunk environments" />
    
    <!-- Installation medium -->
    <MediaTemplate EmbedCab="yes" />
    
    <!-- Features -->
    <Feature Id="ProductFeature" Title="Main Application" Level="1">
      <ComponentGroupRef Id="ProductComponents" />
      <ComponentRef Id="ApplicationShortcut" />
      <ComponentRef Id="ApplicationShortcutDesktop" />
    </Feature>
    
    <!-- Installation directory structure -->
    <Directory Id="TARGETDIR" Name="SourceDir">
      <Directory Id="ProgramFilesFolder">
        <Directory Id="INSTALLFOLDER" Name="Splunk Admin Tool" />
      </Directory>
      
      <!-- Start Menu -->
      <Directory Id="ProgramMenuFolder">
        <Directory Id="ApplicationProgramsFolder" Name="Splunk Admin Tool" />
      </Directory>
      
      <!-- Desktop -->
      <Directory Id="DesktopFolder" Name="Desktop" />
    </Directory>
    
    <!-- Start Menu shortcut -->
    <DirectoryRef Id="ApplicationProgramsFolder">
      <Component Id="ApplicationShortcut" Guid="12345678-1234-1234-1234-123456789013">
        <Shortcut Id="ApplicationStartMenuShortcut"
                  Name="Splunk Admin Tool"
                  Description="Advanced Splunk Administrator Tool"
                  Target="[INSTALLFOLDER]splunk-admin-tool.exe"
                  WorkingDirectory="INSTALLFOLDER" />
        <RemoveFolder Id="CleanUpShortCut" Directory="ApplicationProgramsFolder" On="uninstall" />
        <RegistryValue Root="HKCU" 
                       Key="Software\\SplunkAdminTool" 
                       Name="installed" 
                       Type="integer" 
                       Value="1" 
                       KeyPath="yes" />
      </Component>
    </DirectoryRef>
    
    <!-- Desktop shortcut -->
    <DirectoryRef Id="DesktopFolder">
      <Component Id="ApplicationShortcutDesktop" Guid="12345678-1234-1234-1234-123456789014">
        <Shortcut Id="ApplicationDesktopShortcut"
                  Name="Splunk Admin Tool"
                  Description="Advanced Splunk Administrator Tool"
                  Target="[INSTALLFOLDER]splunk-admin-tool.exe"
                  WorkingDirectory="INSTALLFOLDER" />
        <RegistryValue Root="HKCU" 
                       Key="Software\\SplunkAdminTool" 
                       Name="desktop" 
                       Type="integer" 
                       Value="1" 
                       KeyPath="yes" />
      </Component>
    </DirectoryRef>
    
    <!-- Application files -->
    <ComponentGroup Id="ProductComponents" Directory="INSTALLFOLDER">
      <Component Id="MainExecutable" Guid="12345678-1234-1234-1234-123456789015">
        <File Id="SplunkAdminToolExe"
              Source="dist\\splunk-admin-tool\\splunk-admin-tool.exe"
              KeyPath="yes"
              Checksum="yes" />
      </Component>
      
      <!-- Additional files from PyInstaller output -->
      <Component Id="SupportingFiles" Guid="12345678-1234-1234-1234-123456789016">
        <File Id="ReadmeFile"
              Source="README.md"
              KeyPath="yes" />
        <File Id="LicenseFile"
              Source="LICENSE"
              KeyPath="no" />
      </Component>
    </ComponentGroup>
    
    <!-- Registry entries -->
    <Component Id="RegistryEntries" Directory="INSTALLFOLDER" Guid="12345678-1234-1234-1234-123456789017">
      <RegistryKey Root="HKLM" Key="Software\\SplunkAdminTool">
        <RegistryValue Name="InstallDir" Type="string" Value="[INSTALLFOLDER]" KeyPath="yes" />
        <RegistryValue Name="Version" Type="string" Value="1.0.0" />
      </RegistryKey>
    </Component>
    
    <!-- Upgrade handling -->
    <MajorUpgrade DowngradeErrorMessage="A newer version of [ProductName] is already installed." />
    
    <!-- UI -->
    <UIRef Id="WixUI_InstallDir" />
    <Property Id="WIXUI_INSTALLDIR" Value="INSTALLFOLDER" />
    
    <!-- License agreement -->
    <WixVariable Id="WixUILicenseRtf" Value="license.rtf" />
    
  </Product>
</Wix>'''
        
        wxs_file = self.build_dir / "installer.wxs"
        with open(wxs_file, 'w') as f:
            f.write(wxs_content)
        
        # Create license RTF file
        license_rtf = r'''{\rtf1\ansi\deff0 {\fonttbl {\f0 Times New Roman;}}
\f0\fs24
MIT License

Copyright (c) 2024 Splunk Admin Tool Team

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
}'''
        
        license_file = self.build_dir / "license.rtf"
        with open(license_file, 'w') as f:
            f.write(license_rtf)
        
        # Create README and LICENSE if they don't exist
        if not (self.project_root / "README.md").exists():
            with open(self.project_root / "README.md", 'w') as f:
                f.write("# Advanced Splunk Administrator Tool\n\nA comprehensive GUI-based tool for managing Splunk environments.")
        
        if not (self.project_root / "LICENSE").exists():
            with open(self.project_root / "LICENSE", 'w') as f:
                f.write("MIT License\n\nCopyright (c) 2024 Splunk Admin Tool Team\n\n[Full license text...]")
        
        try:
            # Compile WiX source
            wixobj_file = self.build_dir / "installer.wixobj"
            
            candle_cmd = [
                candle_exe,
                "-out", str(wixobj_file),
                str(wxs_file)
            ]
            
            subprocess.run(candle_cmd, check=True, cwd=self.build_dir)
            
            # Link to create MSI
            msi_file = self.dist_dir / "SplunkAdminTool_v1.0.0_Setup.msi"
            
            light_cmd = [
                light_exe,
                "-ext", "WixUIExtension",
                "-cultures:en-us",
                "-out", str(msi_file),
                str(wixobj_file)
            ]
            
            subprocess.run(light_cmd, check=True, cwd=self.build_dir)
            
            print(f"✓ MSI package created: {msi_file}")
            return True
            
        except subprocess.CalledProcessError as e:
            print(f"✗ Failed to build MSI package: {e}")
            return False
    
    def build_all(self):
        """Build all packages"""
        print("Starting package build process...")
        
        self.clean_build_dirs()
        
        success = True
        
        # Build executable first
        if not self.build_executable():
            success = False
        
        # Build platform-specific packages
        if platform.system() == "Linux":
            if not self.build_deb_package():
                success = False
        elif platform.system() == "Windows":
            if not self.build_msi_package():
                success = False
        else:
            print(f"⚠ Package building not supported on {platform.system()}")
        
        if success:
            print("🎉 All packages built successfully!")
            print(f"📦 Packages available in: {self.dist_dir}")
        else:
            print("❌ Some packages failed to build. Check the output above.")
        
        return success

def main():
    """Main build script entry point"""
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
    else:
        command = "all"
    
    builder = PackageBuilder()
    
    if command == "clean":
        builder.clean_build_dirs()
        print("✓ Build directories cleaned")
    elif command == "exe":
        builder.build_executable()
    elif command == "deb":
        builder.build_deb_package()
    elif command == "msi":
        builder.build_msi_package()
    elif command == "all":
        builder.build_all()
    else:
        print("Usage: python build_packages.py [clean|exe|deb|msi|all]")
        print("")
        print("Commands:")
        print("  clean  - Clean build directories")
        print("  exe    - Build standalone executable")
        print("  deb    - Build .DEB package (Linux only)")
        print("  msi    - Build .MSI package (Windows only)")
        print("  all    - Build all packages for current platform")

if __name__ == "__main__":
    main()

# ==============================================================================
# install.sh - Linux installation script
# ==============================================================================

"""
#!/bin/bash
# Advanced Splunk Administrator Tool - Linux Installation Script

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
INSTALL_PREFIX="${1:-/usr/local}"
PACKAGE_NAME="splunk-admin-tool"

echo "=========================================="
echo "Advanced Splunk Administrator Tool"
echo "Installation Script for Linux"
echo "=========================================="

# Check for root privileges for system-wide installation
if [[ "$INSTALL_PREFIX" == "/usr"* ]] && [[ $EUID -ne 0 ]]; then
   echo "This script requires root privileges for system-wide installation."
   echo "Please run with sudo or specify a user directory:"
   echo "  sudo $0"
   echo "  $0 \$HOME/.local"
   exit 1
fi

# Check Python version
echo "Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:2])))')
    echo "Found Python $PYTHON_VERSION"
    
    # Check if version is >= 3.8
    if python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)'; then
        echo "✓ Python version is compatible"
    else
        echo "✗ Python 3.8 or later is required"
        echo "Please upgrade your Python installation"
        exit 1
    fi
else
    echo "✗ Python 3 not found"
    echo "Please install Python 3.8 or later"
    exit 1
fi

# Check for required packages
echo "Checking system dependencies..."
MISSING_DEPS=""

if ! python3 -c "import tkinter" 2>/dev/null; then
    MISSING_DEPS="$MISSING_DEPS python3-tk"
fi

if ! command -v pip3 &> /dev/null; then
    MISSING_DEPS="$MISSING_DEPS python3-pip"
fi

if [[ -n "$MISSING_DEPS" ]]; then
    echo "Missing dependencies:$MISSING_DEPS"
    echo "Installing dependencies..."
    
    if command -v apt-get &> /dev/null; then
        sudo apt-get update
        sudo apt-get install -y $MISSING_DEPS
    elif command -v yum &> /dev/null; then
        sudo yum install -y $MISSING_DEPS
    elif command -v dnf &> /dev/null; then
        sudo dnf install -y $MISSING_DEPS
    elif command -v pacman &> /dev/null; then
        sudo pacman -S --noconfirm $MISSING_DEPS
    else
        echo "⚠ Package manager not detected. Please install manually:$MISSING_DEPS"
    fi
fi

# Create installation directories
echo "Creating installation directories..."
BIN_DIR="$INSTALL_PREFIX/bin"
LIB_DIR="$INSTALL_PREFIX/lib/$PACKAGE_NAME"
SHARE_DIR="$INSTALL_PREFIX/share"
APPLICATIONS_DIR="$SHARE_DIR/applications"
DOC_DIR="$SHARE_DIR/doc/$PACKAGE_NAME"

mkdir -p "$BIN_DIR" "$LIB_DIR" "$APPLICATIONS_DIR" "$DOC_DIR"

# Copy application files
echo "Installing application files..."
cp "$SCRIPT_DIR/splunk_admin.py" "$LIB_DIR/"
cp "$SCRIPT_DIR/requirements.txt" "$LIB_DIR/"

# Copy documentation
if [[ -f "$SCRIPT_DIR/README.md" ]]; then
    cp "$SCRIPT_DIR/README.md" "$DOC_DIR/"
fi
if [[ -f "$SCRIPT_DIR/LICENSE" ]]; then
    cp "$SCRIPT_DIR/LICENSE" "$DOC_DIR/"
fi

# Install Python dependencies
echo "Installing Python dependencies..."
if [[ "$INSTALL_PREFIX" == "/usr"* ]]; then
    pip3 install -r "$LIB_DIR/requirements.txt" || echo "⚠ Some dependencies may need manual installation"
else
    pip3 install --user -r "$LIB_DIR/requirements.txt" || echo "⚠ Some dependencies may need manual installation"
fi

# Create launcher script
echo "Creating launcher script..."
cat > "$BIN_DIR/$PACKAGE_NAME" << EOF
#!/bin/bash
# Splunk Admin Tool Launcher

export PYTHONPATH="$LIB_DIR:\$PYTHONPATH"
cd "$LIB_DIR"

# Check for Python 3
if command -v python3 &> /dev/null; then
    python3 splunk_admin.py "\$@"
elif command -v python &> /dev/null; then
    python splunk_admin.py "\$@"
else
    echo "Error: Python 3 is required but not found."
    echo "Please install Python 3.8 or later."
    exit 1
fi
EOF

chmod +x "$BIN_DIR/$PACKAGE_NAME"

# Create desktop entry
echo "Creating desktop entry..."
cat > "$APPLICATIONS_DIR/$PACKAGE_NAME.desktop" << EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=Splunk Admin Tool
Comment=Advanced Splunk Administrator Tool
Exec=$BIN_DIR/$PACKAGE_NAME
Icon=utilities-system-monitor
Terminal=false
StartupNotify=true
Categories=System;Monitor;Network;
Keywords=splunk;admin;management;monitoring;
EOF

# Update desktop database if available
if command -v update-desktop-database &> /dev/null; then
    update-desktop-database "$APPLICATIONS_DIR" || true
fi

echo ""
echo "✓ Installation completed successfully!"
echo ""
echo "Installation Details:"
echo "  Executable: $BIN_DIR/$PACKAGE_NAME"
echo "  Application: $LIB_DIR/"
echo "  Documentation: $DOC_DIR/"
echo ""
echo "To start the application:"
echo "  $PACKAGE_NAME"
echo ""
echo "Or use the desktop launcher from your applications menu."
"""

# ==============================================================================
# install.bat - Windows installation script
# ==============================================================================

"""
@echo off
REM Advanced Splunk Administrator Tool - Windows Installation Script

setlocal enabledelayedexpansion

echo ==========================================
echo Advanced Splunk Administrator Tool
echo Installation Script for Windows
echo ==========================================

REM Check for administrator privileges
net session >nul 2>&1
if %errorLevel% == 0 (
    echo Running with administrator privileges...
) else (
    echo Warning: Administrator privileges recommended for system-wide installation.
    echo Some features may not work without proper permissions.
    pause
)

REM Set installation directory
if "%~1"=="" (
    set "INSTALL_DIR=%ProgramFiles%\Splunk Admin Tool"
) else (
    set "INSTALL_DIR=%~1"
)

echo Installation directory: %INSTALL_DIR%

REM Check Python installation
echo Checking Python installation...
python --version >nul 2>&1
if %errorLevel% == 0 (
    for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
    echo Found Python !PYTHON_VERSION!
    
    REM Check Python version (requires 3.8+)
    python -c "import sys; sys.exit(0 if sys.version_info >= (3, 8) else 1)" >nul 2>&1
    if !errorLevel! == 0 (
        echo ✓ Python version is compatible
    ) else (
        echo ✗ Python 3.8 or later is required
        echo Please upgrade your Python installation
        echo Download from: https://www.python.org/downloads/
        pause
        exit /b 1
    )
) else (
    echo ✗ Python not found
    echo Please install Python 3.8 or later
    echo Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Check pip
echo Checking pip installation...
pip --version >nul 2>&1
if %errorLevel% == 0 (
    echo ✓ pip is available
) else (
    echo Installing pip...
    python -m ensurepip --upgrade
)

REM Create installation directory
echo Creating installation directory...
if not exist "%INSTALL_DIR%" mkdir "%INSTALL_DIR%"

REM Copy application files
echo Installing application files...
copy "%~dp0splunk_admin.py" "%INSTALL_DIR%\" >nul
copy "%~dp0requirements.txt" "%INSTALL_DIR%\" >nul

if exist "%~dp0README.md" copy "%~dp0README.md" "%INSTALL_DIR%\" >nul
if exist "%~dp0LICENSE" copy "%~dp0LICENSE" "%INSTALL_DIR%\" >nul

REM Install Python dependencies
echo Installing Python dependencies...
cd /d "%INSTALL_DIR%"
pip install -r requirements.txt
if %errorLevel% neq 0 (
    echo Warning: Some dependencies may need manual installation
)

REM Create launcher batch file
echo Creating launcher script...
(
echo @echo off
echo REM Splunk Admin Tool Launcher
echo.
echo cd /d "%INSTALL_DIR%"
echo python splunk_admin.py %%*
echo.
echo if %%errorLevel%% neq 0 ^(
echo     echo Error: Failed to start Splunk Admin Tool
echo     echo Please check your Python installation
echo     pause
echo ^)
) > "%INSTALL_DIR%\splunk-admin-tool.bat"

REM Create Python launcher (no console window)
(
echo import sys
echo import os
echo import subprocess
echo.
echo # Change to application directory
echo os.chdir^(r'%INSTALL_DIR%'^)
echo.
echo # Start application without console window
echo subprocess.run^([sys.executable, 'splunk_admin.py'] + sys.argv[1:], creationflags=subprocess.CREATE_NO_WINDOW^)
) > "%INSTALL_DIR%\splunk-admin-tool.pyw"

REM Add to PATH (optional)
echo.
set /p ADD_TO_PATH=Add to system PATH? (y/n): 
if /i "%ADD_TO_PATH%"=="y" (
    echo Adding to system PATH...
    
    REM Get current PATH
    for /f "tokens=2*" %%a in ('reg query "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment" /v PATH 2^>nul') do set "CURRENT_PATH=%%b"
    
    REM Check if already in PATH
    echo !CURRENT_PATH! | findstr /i "%INSTALL_DIR%" >nul
    if !errorLevel! neq 0 (
        REM Add to PATH
        reg add "HKLM\SYSTEM\CurrentControlSet\Control\Session Manager\Environment" /v PATH /t REG_EXPAND_SZ /d "!CURRENT_PATH!;%INSTALL_DIR%" /f >nul
        echo ✓ Added to system PATH
        echo Note: You may need to restart your command prompt or computer for PATH changes to take effect.
    ) else (
        echo Already in system PATH
    )
)

REM Create Start Menu shortcut
echo Creating Start Menu shortcut...
set "START_MENU=%ProgramData%\Microsoft\Windows\Start Menu\Programs"
if not exist "%START_MENU%\Splunk Admin Tool" mkdir "%START_MENU%\Splunk Admin Tool"

REM Create shortcut using PowerShell
powershell -Command "$WScriptShell = New-Object -ComObject WScript.Shell; $Shortcut = $WScriptShell.CreateShortcut('%START_MENU%\Splunk Admin Tool\Splunk Admin Tool.lnk'); $Shortcut.TargetPath = 'python'; $Shortcut.Arguments = '\"%INSTALL_DIR%\splunk_admin.py\"'; $Shortcut.WorkingDirectory = '%INSTALL_DIR%'; $Shortcut.Description = 'Advanced Splunk Administrator Tool'; $Shortcut.Save()" >nul 2>&1

REM Create Desktop shortcut (optional)
echo.
set /p CREATE_DESKTOP=Create Desktop shortcut? (y/n): 
if /i "%CREATE_DESKTOP%"=="y" (
    echo Creating Desktop shortcut...
    powershell -Command "$WScriptShell = New-Object -ComObject WScript.Shell; $Shortcut = $WScriptShell.CreateShortcut('$env:USERPROFILE\Desktop\Splunk Admin Tool.lnk'); $Shortcut.TargetPath = 'python'; $Shortcut.Arguments = '\"%INSTALL_DIR%\splunk_admin.py\"'; $Shortcut.WorkingDirectory = '%INSTALL_DIR%'; $Shortcut.Description = 'Advanced Splunk Administrator Tool'; $Shortcut.Save()" >nul 2>&1
    echo ✓ Desktop shortcut created
)

echo.
echo ✓ Installation completed successfully!
echo.
echo Installation Details:
echo   Directory: %INSTALL_DIR%
echo   Launcher: %INSTALL_DIR%\splunk-admin-tool.bat
echo   Python Script: %INSTALL_DIR%\splunk_admin.py
echo.
echo To start the application:
echo   - Use the Start Menu shortcut
echo   - Run: %INSTALL_DIR%\splunk-admin-tool.bat
if /i "%ADD_TO_PATH%"=="y" echo   - Run: splunk-admin-tool.bat (from any directory)
echo   - Double-click: %INSTALL_DIR%\splunk-admin-tool.pyw
echo.
pause
"""

print("Package building scripts created successfully!")
print("\nTo build packages:")
print("1. Linux (.DEB): python build_packages.py deb")
print("2. Windows (.MSI): python build_packages.py msi") 
print("3. All packages: python build_packages.py all")
print("\nPrerequisites:")
print("- Linux: dpkg-deb, gzip")
print("- Windows: WiX Toolset v3.11+")
print("- Both: PyInstaller (pip install pyinstaller)")