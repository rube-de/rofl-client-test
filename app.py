#!/usr/bin/env python3
import asyncio
from oasis_rofl_client import RoflClient, KeyKind


async def main():
    print("Starting ROFL Client Key Generation Demo\n")
    
    client = RoflClient()
    
    print("1. Generating key with default KeyKind...")
    try:
        default_key = await client.generate_key("default-key")
        print(f"   Generated key (default): {default_key}\n")
    except Exception as e:
        print(f"   Error generating default key: {e}\n")
    
    print("2. Generating key with KeyKind.ED25519...")
    try:
        ed25519_key = await client.generate_key("ed25519-key", kind=KeyKind.ED25519)
        print(f"   Generated key (ED25519): {ed25519_key}\n")
    except Exception as e:
        print(f"   Error generating ED25519 key: {e}\n")
    
    print("Key generation demo completed!")


if __name__ == "__main__":
    asyncio.run(main())