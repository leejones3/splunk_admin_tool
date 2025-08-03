#!/bin/bash
# Linux installation script
echo "Installing Advanced Splunk Administrator Tool..."

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "Python 3 is required but not installed."
    exit 1
fi

# Install dependencies
pip3 install -r requirements.txt

echo "Installation complete!"
echo "Run: python3 splunk_admin.py"