# Quick Start Guide - Modernization

This guide will help you get started modernizing the IOTA-Engineering toolkit in 30 minutes or less.

## Prerequisites

Before starting, ensure you have:
- **Python 3.8+** installed (`python3 --version`)
- **Node.js 18+** installed (`node --version`)
- **Git** installed
- A code editor (VS Code recommended)

## Step 1: Environment Setup (5 minutes)

### Create Virtual Environment

```bash
# Create Python virtual environment
python3 -m venv venv

# Activate it
# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Install Node Dependencies

```bash
npm install
```

## Step 2: Secure Your Credentials (5 minutes)

### Create .env file

Create a file named `.env` in the project root:

```bash
# .env
# NEVER commit this file to Git!

# IOTA Configuration
IOTA_NODE_URL=https://api.testnet.shimmer.network
IOTA_SEED=YOUR_SEED_HERE_REPLACE_ME

# HTTP API Credentials
HTTP_POST_URL=http://liandon-meetdata.nl/Kisas/Post.php
HTTP_USERNAME=100001
HTTP_PASSWORD=NycMVVlqltALghkLrtkyLr2YvLeA6x1k

# MQTT Configuration
MQTT_BROKER=broker.hivemq.com
MQTT_TOPIC=ESEiot/1819sep
MQTT_USERNAME=
MQTT_PASSWORD=
```

⚠️ **IMPORTANT**: The `.gitignore` file is already configured to exclude `.env`

### Verify .env is Ignored

```bash
git status
# .env should NOT appear in the list
```

## Step 3: Migrate Python Scripts to Python 3 (10 minutes)

### Quick Fix Script

Save this as `migrate_py3.sh`:

```bash
#!/bin/bash
# Quick Python 2 to 3 migration script

# Fix print statements
find . -name "*.py" -type f -exec sed -i 's/print \(.*\)$/print(\1)/g' {} \;

# Fix Tkinter import
find . -name "*.py" -type f -exec sed -i 's/import Tkinter/import tkinter as tk/g' {} \;
find . -name "*.py" -type f -exec sed -i 's/import tkMessageBox/from tkinter import messagebox/g' {} \;

echo "Basic migration complete. Review changes before committing."
```

Run it:
```bash
chmod +x migrate_py3.sh
./migrate_py3.sh
```

### Manual Fixes Required

1. **GUI.py** - Update Tkinter references:
```python
# Change Tkinter.Frame → tk.Frame
# Change Tkinter.Button → tk.Button
# Change Tkinter.Label → tk.Label
# Change tkMessageBox.showinfo → messagebox.showinfo
```

2. **iotaslave.py & slave.py** - Already mostly Python 3 compatible

3. **e08_receive_data.py** - Remove or update `reload(sys)`:
```python
# Remove these lines (usually not needed in Python 3):
# reload(sys)
# sys.setdefaultencoding('utf-8')
```

## Step 4: Test Your Changes (5 minutes)

### Test Python Scripts

```bash
# Test the slave script
echo '[1,2,3,4,5]' | python3 slave.py

# Expected output: 15
```

### Test Node.js Integration

```bash
# Make sure Python scripts use python3
# Edit master.js: change 'python' to 'python3'
node master.js

# Expected output: Sum of numbers= 46
```

## Step 5: Decide on IOTA Strategy (5 minutes)

You have 3 options:

### Option A: Keep IOTA (Update Required)

The old IOTA Tangle is deprecated. You need to:
1. Migrate to IOTA 2.0 (Shimmer/Stardust)
2. Use new SDK and APIs
3. Update transaction format

**Resources**:
- [IOTA 2.0 Documentation](https://wiki.iota.org/)
- [IOTA SDK](https://github.com/iotaledger/iota-sdk)

### Option B: Use Alternative DLT

Replace IOTA with a more maintained blockchain:
- **Ethereum** - Most mature, large ecosystem
- **Polygon** - Fast, low fees
- **NEAR** - Developer-friendly

### Option C: Remove IOTA

If you don't need distributed ledger features:
- Remove IOTA-related files
- Focus on MQTT and HTTP integrations

**For this quick start, we'll skip IOTA updates (do this separately).**

## Step 6: Update Code to Use Environment Variables

### Update httppost.py

```python
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Replace hardcoded values
url = os.getenv('HTTP_POST_URL')
username = os.getenv('HTTP_USERNAME')
password = os.getenv('HTTP_PASSWORD')

# Rest of the code stays the same
myrequest = requests.post(
    url,
    data=json.dumps(payload),
    auth=(username, password)
)
```

### Update GUI.py

```python
import os
from dotenv import load_dotenv

load_dotenv()

# Replace hardcoded broker
broker = os.getenv('MQTT_BROKER', 'broker.hivemq.com')
client.connect(broker)
```

## Step 7: Create a Test Script

Save this as `test_setup.py`:

```python
#!/usr/bin/env python3
"""Test script to verify setup is correct."""

import sys
print(f"✓ Python version: {sys.version}")

try:
    import requests
    print("✓ requests installed")
except ImportError:
    print("✗ requests not installed")

try:
    import paho.mqtt.client as mqtt
    print("✓ paho-mqtt installed")
except ImportError:
    print("✗ paho-mqtt not installed")

try:
    import numpy as np
    print("✓ numpy installed")
except ImportError:
    print("✗ numpy not installed")

try:
    from dotenv import load_dotenv
    print("✓ python-dotenv installed")
except ImportError:
    print("✗ python-dotenv not installed")

print("\n✓ Setup verification complete!")
```

Run it:
```bash
python3 test_setup.py
```

## What You've Accomplished

After completing this quick start, you have:

✅ Set up a modern Python 3 environment
✅ Installed all necessary dependencies
✅ Secured credentials using environment variables
✅ Started migrating Python 2 code to Python 3
✅ Protected sensitive files with .gitignore
✅ Created a foundation for further modernization

## Next Steps

Now that you have the basics:

1. **Complete Python 3 migration** - Review all `.py` files manually
2. **Test all components** - Make sure everything works
3. **Decide on IOTA** - Keep, replace, or remove
4. **Add error handling** - Make scripts production-ready
5. **Implement logging** - Replace print statements
6. **Add tests** - Write unit tests for critical functions

See `MODERNIZATION.md` for detailed information on each step.

## Troubleshooting

### "No module named 'X'"
```bash
# Make sure virtual environment is activated
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### "IOTA node connection failed"
The old IOTA DevNet nodes are deprecated. You need to:
1. Update to IOTA 2.0 SDK
2. Use new network endpoints
3. See MODERNIZATION.md for migration guide

### "ModuleNotFoundError: No module named 'Tkinter'"
You're still using Python 2. Switch to Python 3:
```bash
python3 --version  # Should be 3.8+
```

## Getting Help

- Review `README.md` for project overview
- Check `MODERNIZATION.md` for detailed migration steps
- GitHub Issues: Report problems or ask questions

---

**Estimated Time**: 30 minutes
**Difficulty**: Beginner-Intermediate
**Next**: Read `MODERNIZATION.md` for advanced topics
