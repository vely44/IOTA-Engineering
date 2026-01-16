# IOTA 2.0 Migration Guide

## Critical Information

⚠️ **BREAKING CHANGE**: IOTA has undergone a **complete architectural transformation**. Your old code **will not work** with the current IOTA network.

### Timeline of Changes

| Date | Event | Impact |
|------|-------|--------|
| **2018-2019** | Your code written | Used IOTA Tangle 1.0 with tryte-based transactions |
| **2023** | Stardust Update | Introduced new transaction format, deprecated trytes |
| **May 5, 2025** | IOTA Rebased Launch | Complete migration to Move-based architecture |
| **Jan 2026** | Current State | All legacy IOTA 1.0 code is completely broken |

## What Changed?

### Old IOTA Tangle 1.0 (Your Code)
```python
# Your old code used:
from iota import Iota, TryteString

api = Iota('https://nodes.devnet.iota.org:443')
address = 'HEQLOWORLDHELLOWORLD...'  # 81-character tryte address
seed = 'PUEOTSEITFEVEWCWB...'        # 81-character tryte seed

# Send zero-value transaction with message
transfers = [{
    'value': 0,
    'address': address,
    'message': 'HELLOWORLD'
}]
```

### New IOTA Rebased (2025+)
```python
# New IOTA 2.0 uses:
from iota_sdk import Wallet, ClientOptions, StrongholdSecretManager
import os

# Different network, address format, and transaction structure
node_url = 'https://api.testnet.shimmer.network'  # New network
# Uses Bech32 addresses (not trytes): 'rms1...' or 'iota1...'
# Uses mnemonic phrases (not 81-char seeds)
# Uses Stronghold for security (encrypted storage)
```

## Migration Strategy

You have **3 options**:

### Option 1: Full IOTA 2.0 Migration (Recommended if you need IOTA) ✅

**Pros:**
- Keep distributed ledger capabilities
- Access to modern IOTA features
- Active development and support

**Cons:**
- Complete rewrite required (~16-24 hours)
- Significant learning curve
- Different architecture concepts

**Estimated Effort:** 16-24 hours

### Option 2: Use Alternative Blockchain (Easier Migration) 🔄

Consider these alternatives if IOTA-specific features aren't critical:

| Platform | Best For | Migration Effort |
|----------|----------|------------------|
| **Ethereum/Polygon** | Mature ecosystem, large community | 8-12 hours |
| **NEAR Protocol** | Developer-friendly, fast | 8-12 hours |
| **Hedera Hashgraph** | Fast, low fees, stable | 8-12 hours |
| **Simple API/Database** | No blockchain needed | 4-6 hours |

### Option 3: Remove IOTA Features (Fastest) ⚡

If you don't actually need a distributed ledger:
- Remove IOTA files entirely
- Focus on MQTT (IoT) and HTTP features
- Use traditional database for persistence

**Estimated Effort:** 2-4 hours

## Detailed Migration to IOTA 2.0

If you choose **Option 1**, here's your step-by-step guide:

### Step 1: Install New SDK

**Uninstall old library:**
```bash
pip uninstall pyota
```

**Install new SDK:**
```bash
pip install iota-sdk
```

**Update requirements.txt:**
```
iota-sdk>=1.1.4  # Modern IOTA 2.0 SDK
```

### Step 2: Understand Key Differences

| Concept | Old (IOTA 1.0) | New (IOTA 2.0) |
|---------|----------------|----------------|
| **Address Format** | 81-char trytes: `HEQLOWORLDHELLOWORLD...` | Bech32: `iota1qp...` or `rms1...` |
| **Seeds** | 81-char tryte string | BIP39 mnemonic phrase (24 words) |
| **Storage** | Plain text seeds | Stronghold encrypted vault |
| **Network** | nodes.devnet.iota.org | api.testnet.shimmer.network |
| **Transaction Type** | Bundle with trytes | Block with binary data |
| **Data Encoding** | Trytes | UTF-8 / Hex |

### Step 3: Migrate Your Code

#### Old Code (e08_receive_data.py)
```python
from iota import Iota, Transaction, TryteString
import json

api = Iota('https://nodes.devnet.iota.org:443')
address = 'KISAS9HAN999LLOWORLDHELLOWORLD...'

transactions = api.find_transactions(addresses=[address])
hashes = [txhash for txhash in transactions['hashes']]
trytes = api.get_trytes(hashes)['trytes']

parts = []
for trytestring in trytes:
    tx = Transaction.from_tryte_string(trytestring)
    parts.append((tx.current_index, tx.signature_message_fragment))

parts.sort(key=lambda x: x[0])
full_message = TryteString.from_unicode('')
for index, part in parts:
    full_message += part

print(json.loads(full_message.decode()))
```

#### New Code (IOTA 2.0 Equivalent)
```python
from iota_sdk import Wallet, ClientOptions, StrongholdSecretManager, Utils
import os
from dotenv import load_dotenv
import json

load_dotenv()

# Configuration
node_url = os.getenv('IOTA_NODE_URL', 'https://api.testnet.shimmer.network')
stronghold_password = os.getenv('STRONGHOLD_PASSWORD')
stronghold_path = './wallet.stronghold'

# Initialize wallet with Stronghold security
secret_manager = StrongholdSecretManager(stronghold_path, stronghold_password)
client_options = ClientOptions(nodes=[node_url])

wallet = Wallet(
    client_options=client_options,
    coin_type=CoinType.SHIMMER,
    secret_manager=secret_manager
)

# Create or load account
account = wallet.get_or_create_account('default')

# Sync account to get latest transactions
balance = account.sync()
print(f"Balance: {balance}")

# Get transaction history
transactions = account.transactions()
for tx in transactions:
    # Extract data from transaction
    if tx.payload:
        # Process tagged data payload
        tag = tx.payload.tag
        data = tx.payload.data
        print(f"Tag: {tag}, Data: {data.decode('utf-8')}")
```

#### Old Code (index.html - Send Transaction)
```javascript
// Old IOTA 1.0 JavaScript
const iotaLibrary = require('@iota/core')
const iota = iotaLibrary.composeAPI({
    provider: 'https://nodes.devnet.thetangle.org:443'
})

const address = 'HEQLOWORLDHELLOWORLDHELLOWORLD...'
const seed = 'PUEOTSEITFEVEWCWBTSIZM9NKRGJEIMXTULBACGF...'

const transfers = [{
    value: 0,
    address: address,
    message: 'HELLOWORLD'
}]

iota.prepareTransfers(seed, transfers)
    .then(trytes => iota.sendTrytes(trytes, 3, 9))
    .then(bundle => console.log(bundle))
```

#### New Code (IOTA 2.0 JavaScript/Node.js)
```javascript
// New IOTA 2.0 with iota-sdk
import { Wallet, CoinType, initLogger } from '@iota/sdk';
import dotenv from 'dotenv';

dotenv.config();

// Initialize wallet
const wallet = new Wallet({
    storagePath: './wallet-db',
    clientOptions: {
        nodes: [process.env.IOTA_NODE_URL || 'https://api.testnet.shimmer.network'],
    },
    coinType: CoinType.Shimmer,
    secretManager: {
        stronghold: {
            snapshotPath: './wallet.stronghold',
            password: process.env.STRONGHOLD_PASSWORD,
        },
    },
});

// Get or create account
const account = await wallet.getOrCreateAccount('default');

// Send tagged data block
const block = await account.prepareBlock({
    tag: '0x48454c4c4f',  // "HELLO" in hex
    data: '0x576f726c64',  // "World" in hex
});

const sent = await account.submitBlock(block);
console.log(`Block sent: ${sent.blockId}`);
```

### Step 4: Update Configuration Files

**Update .env.example:**
```bash
# IOTA 2.0 Configuration
IOTA_NODE_URL=https://api.testnet.shimmer.network
STRONGHOLD_PASSWORD=your-secure-password-here
STRONGHOLD_SNAPSHOT_PATH=./wallet.stronghold

# Mnemonic (24-word BIP39 phrase) - NEVER commit to git!
# Generate with: python -c "from iota_sdk import Utils; print(Utils.generate_mnemonic())"
IOTA_MNEMONIC=word1 word2 word3 ... word24
```

**Update requirements.txt:**
```bash
# Remove old pyota
- pyota>=2.1.0

# Add new SDK
+ iota-sdk>=1.1.4
```

**Update package.json:**
```json
{
  "dependencies": {
    "@iota/sdk": "^1.1.0",  // New IOTA 2.0 SDK
    "dotenv": "^16.3.1"
  }
}
```

### Step 5: Key Code Patterns

#### Pattern 1: Initialize Client/Wallet
```python
from iota_sdk import Wallet, ClientOptions, StrongholdSecretManager, CoinType

secret_manager = StrongholdSecretManager(
    snapshot_path='./wallet.stronghold',
    password=os.getenv('STRONGHOLD_PASSWORD')
)

client_options = ClientOptions(
    nodes=['https://api.testnet.shimmer.network']
)

wallet = Wallet(
    storage_path='./wallet-db',
    client_options=client_options,
    coin_type=CoinType.SHIMMER,
    secret_manager=secret_manager
)
```

#### Pattern 2: Send Data (Zero-Value Transaction)
```python
# Get account
account = wallet.get_or_create_account('default')

# Prepare tagged data block
block = account.prepare_send_block(
    params=[{
        'tag': 'HELLO',  # Human-readable tag
        'data': 'World'  # Your data payload
    }]
)

# Submit block to network
block_id = account.submit_block(block)
print(f"Block sent: {block_id}")
```

#### Pattern 3: Receive Data
```python
# Sync account with network
account.sync()

# Get all blocks/transactions
outputs = account.outputs()

for output in outputs:
    # Filter for your specific data type
    if hasattr(output, 'tag'):
        print(f"Tag: {output.tag}")
        print(f"Data: {output.data.decode('utf-8')}")
```

## Testing Your Migration

### Test with Shimmer Testnet

1. **Get Testnet Tokens**
   - Visit: https://faucet.testnet.shimmer.network/
   - Request tokens for your test address

2. **Run Basic Test**
```python
from iota_sdk import Wallet, ClientOptions, Utils

# Generate test wallet
mnemonic = Utils.generate_mnemonic()
print(f"Test Mnemonic: {mnemonic}")

# Initialize
wallet = Wallet('./test-wallet')
account = wallet.create_account('test')

# Get address
addresses = account.addresses()
print(f"Test Address: {addresses[0].address}")

# Sync and check balance
balance = account.sync()
print(f"Balance: {balance}")
```

3. **Send Test Data**
```python
# After getting testnet tokens
block = account.prepare_send_block([{
    'tag': 'TEST',
    'data': 'Hello from IOTA 2.0!'
}])

result = account.submit_block(block)
print(f"Success! Block ID: {result}")
```

## Troubleshooting

### Common Issues

**Issue 1: "No module named 'iota'"**
```bash
# You still have old imports
# Fix: Update imports from `from iota import...` to `from iota_sdk import...`
```

**Issue 2: "Invalid address format"**
```bash
# Old tryte addresses don't work
# Fix: Generate new Bech32 addresses with the SDK
```

**Issue 3: "Connection refused"**
```bash
# Old nodes are offline
# Fix: Use new testnet URL: https://api.testnet.shimmer.network
```

**Issue 4: "Stronghold password required"**
```bash
# Security is now mandatory
# Fix: Set STRONGHOLD_PASSWORD in .env file
```

## Resources

### Official Documentation
- [IOTA SDK Python Getting Started](https://wiki.iota.org/iota-sdk/getting-started/python/)
- [IOTA SDK GitHub Repository](https://github.com/iotaledger/iota-sdk)
- [Stardust Migration Guide](https://docs.iota.org/developer/stardust/stardust-migration)
- [IOTA Rebased Upgrade Blog](https://blog.iota.org/rebased-mainnet-upgrade/)

### Code Examples
- [Python Wallet Examples](https://github.com/iotaledger/iota-sdk/tree/develop/bindings/python/examples)
- [Node.js Examples](https://github.com/iotaledger/iota-sdk/tree/develop/bindings/nodejs/examples)

### Community
- [IOTA Discord](https://discord.iota.org/)
- [IOTA Stack Exchange](https://iota.stackexchange.com/)

## Decision Time

Based on your needs, choose your path:

| If you need... | Choose... | Time Investment |
|----------------|-----------|-----------------|
| Distributed ledger features | **IOTA 2.0 Migration** | 16-24 hours |
| Simple data storage | **Remove IOTA** | 2-4 hours |
| Blockchain but not IOTA | **Alternative Platform** | 8-12 hours |
| Just IoT control via MQTT | **Remove IOTA** | 2-4 hours |

**My Recommendation:** If the IOTA Tangle was just for experimentation and you don't specifically need immutable, distributed data storage, **remove IOTA** and focus on your working MQTT/IoT functionality. The MQTT and Node.js+Python integration parts are solid and still relevant.

If you truly need distributed ledger features, the IOTA 2.0 migration is worth it, but expect to essentially rewrite all IOTA-related code.

---

**Sources:**
- [Getting Started with Python | IOTA Wiki](https://wiki.iota.org/iota-sdk/getting-started/python/)
- [IOTA SDK Library - Python binding](https://pypi.org/project/iota-sdk/)
- [GitHub - iotaledger/iota-sdk](https://github.com/iotaledger/iota-sdk)
- [Stardust Migration | IOTA Documentation](https://docs.iota.org/developer/stardust/stardust-migration)
- [The IOTA Rebased Mainnet Upgrade](https://blog.iota.org/rebased-mainnet-upgrade/)
- [IOTA SDK Python Examples](https://github.com/iotaledger/iota-sdk/blob/develop/bindings/python/examples/wallet/getting_started.py)
