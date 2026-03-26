"""Internal algorithm helpers for IntToUuid encoding."""

from __future__ import annotations

import struct

import xxhash


def _hash(data: bytes) -> bytes:
    """Compute XXH3-64 hash and return as 8 big-endian bytes."""
    return xxhash.xxh3_64_intdigest(data).to_bytes(8, "big")


def _xor(a: bytes, b: bytes) -> bytes:
    """Byte-wise XOR of two equal-length byte strings."""
    return bytes(x ^ y for x, y in zip(a, b, strict=True))


def _compute_seed(packed_id: bytes, packed_ns: bytes) -> bytes:
    """Compute the 4-byte seed from packed id and namespace.

    The seed embeds UUID Version 8 and Variant bits via bitmask.
    """
    full_hash = _hash(packed_id + packed_ns)
    seed_int = struct.unpack(">I", full_hash[:4])[0]
    seed_int = (seed_int & 0x0FFF3FFF) | 0x80008000
    return struct.pack(">I", seed_int)
