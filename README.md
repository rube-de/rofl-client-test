# ROFL Client Test App

Example application demonstrating the Python ROFL client package.

## Requirements

This application must be deployed on ROFL to function properly.

## Overview

A sample implementation showcasing key generation using the ROFL client package. Keys are generated inside properly attested ROFL app instances and remain consistent across deployments.

## Example

```python
import asyncio
from oasis_rofl_client import RoflClient, KeyKind

async def main():
    client = RoflClient()
    
    # Generate a private key with default KeyKind
    key = await client.generate_key("my-key-id")
    print(f"Generated key: {key}")
    
    # Generate an ED25519 private key
    ed25519_key = await client.generate_key("ed25519-key", kind=KeyKind.ED25519)
    print(f"ED25519 key: {ed25519_key}")

asyncio.run(main())
```

See [ROFL key generation docs](https://docs.oasis.io/build/rofl/features/rest/#key-generation) for more details.