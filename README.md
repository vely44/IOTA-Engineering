# IOTA Engineering - IoT Integration Toolkit

## Overview

This repository is a collection of experimental tools and prototypes for integrating IOTA Tangle (distributed ledger technology) with Internet of Things (IoT) devices and systems. It demonstrates various integration patterns including:

- IOTA Tangle transaction sending/receiving
- MQTT-based IoT device control
- Node.js + Python interprocess communication
- HTTP API integration
- Vehicle/Driver management system (C++)

## Project Structure

### IOTA Tangle Integration
| File | Description |
|------|-------------|
| `index.html` | Browser-based IOTA transaction sender with simple UI |
| `e08_receive_data.py` | Fetches and decodes multi-transaction JSON messages from IOTA Tangle |
| `Python/new.py` | Alternative IOTA data receiver implementation |

### IoT Device Control
| File | Description |
|------|-------------|
| `GUI.py` | Tkinter-based GUI for controlling IoT devices (Roomba) via MQTT |

### Interprocess Communication Examples
| File | Description |
|------|-------------|
| `master.js` / `iotamaster.js` | Node.js process that spawns Python scripts for data processing |
| `slave.py` / `iotaslave.py` | Python workers that process array data using NumPy |

### HTTP Integration
| File | Description |
|------|-------------|
| `httppost.py` | HTTP POST client for external API communication |
| `Python/iotattry.py` | Alternative HTTP POST implementation |

### Vehicle Management System
| File | Description |
|------|-------------|
| `main.cpp` | C++ OOP system for managing vehicles, drivers, families, and accounts |
| `main` | Compiled binary |

### Utility Files
| File | Description |
|------|-------------|
| `file.py` | (Purpose unknown - requires inspection) |
| `load.py` | (Purpose unknown - requires inspection) |
| `MUXTT-1.py` | (Purpose unknown - requires inspection) |

## Architecture

### 1. IOTA Tangle Communication Flow
```
[Browser/Python Client]
    ↓ (prepareTransfers)
[IOTA DevNet Node]
    ↓ (sendTrytes)
[IOTA Tangle Network]
    ↓ (findTransactions)
[Python Receiver] → [Decoded JSON Data]
```

### 2. IoT Control Flow
```
[Tkinter GUI]
    ↓ (MQTT Publish)
[HiveMQ Broker]
    ↓ (MQTT Subscribe)
[IoT Devices (e.g., Roomba)]
```

### 3. Node.js + Python Processing Flow
```
[Node.js Master]
    ↓ (spawn child_process)
[Python Slave]
    ↓ (stdin JSON)
[NumPy Processing]
    ↓ (stdout result)
[Node.js Master]
```

## Technologies Used

### Current Stack
- **Python 2.7** - Scripting and IOTA interaction
- **Node.js** - Process orchestration
- **C++** - High-performance vehicle management
- **IOTA Tangle (Legacy)** - Distributed ledger
- **MQTT (Paho)** - IoT messaging protocol
- **Tkinter** - GUI framework
- **NumPy** - Numerical computing

### Key Dependencies
- `pyota` - IOTA Python library
- `paho-mqtt` - MQTT client
- `@iota/core` - IOTA JavaScript library
- `requests` - HTTP client
- `numpy` - Array processing

## Setup Instructions

### Prerequisites
```bash
# Install Node.js dependencies
npm install @iota/core

# Install Python dependencies
pip install pyota paho-mqtt numpy requests
```

### Running Components

**IOTA Transaction Sender (Browser)**
```bash
# Open index.html in a browser
# Click "Send" to broadcast HELLOWORLD message to Tangle
```

**IOTA Data Receiver**
```bash
python e08_receive_data.py
```

**IoT Control GUI**
```bash
python GUI.py
```

**Node.js + Python Integration**
```bash
node master.js
# or
node iotamaster.js
```

**Vehicle Management System**
```bash
./main
# or compile from source
g++ -std=c++11 main.cpp -o main
```

## Configuration

### IOTA Settings
- **Network**: IOTA DevNet (Testnet)
- **Node URL**: `https://nodes.devnet.iota.org:443`
- **Seed**: Hardcoded (replace for production use)

### MQTT Settings
- **Broker**: `broker.hivemq.com`
- **Topic**: `ESEiot/1819sep`

## Security Considerations

⚠️ **WARNING: This code contains security issues and is for educational/testing purposes only:**

1. **Hardcoded credentials** in `httppost.py` and `Python/iotattry.py`
2. **Exposed IOTA seed** in `index.html`
3. **No authentication** on MQTT connections
4. **Python 2.7** is end-of-life (deprecated since 2020)
5. **No input validation** on HTTP endpoints

## Known Limitations

- Uses deprecated Python 2 syntax
- IOTA implementation targets legacy network (pre-Chrysalis)
- No error handling in most scripts
- Hardcoded test values throughout
- No configuration management
- Limited documentation and comments

## License

No license specified. For educational and experimental use.

## Contributors

Original development date appears to be 2018-2019 based on MQTT topic naming.

---

**Note**: This is a legacy prototype codebase. See MODERNIZATION.md for upgrade recommendations.
