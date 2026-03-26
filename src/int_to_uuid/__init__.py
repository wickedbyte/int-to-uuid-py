"""IntToUuid: Bidirectional integer-to-UUID encoder using RFC 9562 Version 8."""

from __future__ import annotations

import struct
import uuid
from dataclasses import dataclass

from int_to_uuid._algorithm import _compute_seed, _hash, _xor

__all__ = [
    "ID_MAX",
    "ID_MIN",
    "NAMESPACE_MAX",
    "NAMESPACE_MIN",
    "IntegerId",
    "decode",
    "encode",
]

ID_MIN: int = 0
ID_MAX: int = 9_223_372_036_854_775_807  # 2^63 - 1
NAMESPACE_MIN: int = 0
NAMESPACE_MAX: int = 4_294_967_295  # 2^32 - 1


@dataclass(frozen=True, slots=True)
class IntegerId:
    """A validated integer identifier with a namespace.

    Args:
        id: Non-negative integer, 0 to 2^63 - 1.
        namespace: Non-negative integer, 0 to 2^32 - 1. Defaults to 0.

    Raises:
        ValueError: If id or namespace is out of range.
    """

    id: int
    namespace: int = 0

    def __post_init__(self) -> None:
        if not (ID_MIN <= self.id <= ID_MAX):
            raise ValueError(f"id must be between {ID_MIN} and {ID_MAX}, got {self.id}")
        if not (NAMESPACE_MIN <= self.namespace <= NAMESPACE_MAX):
            raise ValueError(
                f"namespace must be between {NAMESPACE_MIN} and {NAMESPACE_MAX}, "
                f"got {self.namespace}"
            )


def encode(integer_id: IntegerId) -> uuid.UUID:
    """Encode an IntegerId into a Version 8 UUID.

    Args:
        integer_id: A validated IntegerId instance.

    Returns:
        A uuid.UUID Version 8 instance.
    """
    id_bytes = struct.pack(">Q", integer_id.id)
    ns_bytes = struct.pack(">I", integer_id.namespace)

    seed = _compute_seed(id_bytes, ns_bytes)

    # Encode id: XOR with hash of namespace || seed
    enc_id = _xor(id_bytes, _hash(ns_bytes + seed))

    # Encode namespace: XOR with first 4 bytes of hash of seed
    enc_ns = _xor(ns_bytes, _hash(seed)[:4])

    # Assemble UUID bytes per spec Section 7.2:
    # [enc_ns (4)] [enc_id[0:2] (2)] [seed (4)] [enc_id[2:8] (6)]
    uuid_bytes = enc_ns + enc_id[:2] + seed + enc_id[2:]

    return uuid.UUID(bytes=uuid_bytes)


def decode(value: uuid.UUID | str) -> IntegerId:
    """Decode a Version 8 UUID back into an IntegerId.

    Accepts both uuid.UUID objects and UUID strings.

    Args:
        value: A Version 8 UUID produced by this algorithm.

    Returns:
        The decoded IntegerId.

    Raises:
        ValueError: If the UUID is not Version 8 or fails the checksum.
    """
    if isinstance(value, str):
        value = uuid.UUID(value)

    if value.version != 8:
        raise ValueError(f"Expected a Version 8 UUID, got version {value.version}")

    uuid_bytes = value.bytes

    # Extract components per spec Section 7.2
    seed = uuid_bytes[6:10]
    enc_ns = uuid_bytes[0:4]
    enc_id = uuid_bytes[4:6] + uuid_bytes[10:16]

    # Decode namespace
    ns_bytes = _xor(enc_ns, _hash(seed)[:4])

    # Decode id
    id_bytes = _xor(enc_id, _hash(ns_bytes + seed))

    # Verify checksum
    check_seed = _compute_seed(id_bytes, ns_bytes)
    if check_seed != seed:
        raise ValueError(
            "UUID checksum verification failed: not produced by this algorithm"
        )

    id_value = struct.unpack(">Q", id_bytes)[0]
    namespace_value = struct.unpack(">I", ns_bytes)[0]

    return IntegerId(id_value, namespace_value)
