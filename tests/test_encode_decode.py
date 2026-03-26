from __future__ import annotations

import json
import struct
import uuid as uuid_mod
from pathlib import Path

import pytest
import xxhash

from int_to_uuid import IntegerId, decode, encode
from int_to_uuid._algorithm import _compute_seed, _hash, _xor

VECTORS_PATH = Path(__file__).parent / "test-vectors.json"
VECTORS = json.loads(VECTORS_PATH.read_text())
VECTOR_IDS = [f"id={v['id']}_ns={v['namespace']}" for v in VECTORS]


@pytest.mark.parametrize("vector", VECTORS, ids=VECTOR_IDS)
def test_encode_matches_expected_uuid(vector: dict[str, int | str]) -> None:
    integer_id = IntegerId(int(vector["id"]), int(vector["namespace"]))
    result = str(encode(integer_id))
    assert result == vector["uuid"]


class TestXxh3Reference:
    def test_xxh3_reference_value(self) -> None:
        assert xxhash.xxh3_64_intdigest(b"hello, world") == 0x302CD5FBA73D006C

    def test_hash_returns_big_endian_bytes(self) -> None:
        result = _hash(b"hello, world")
        assert result.hex() == "302cd5fba73d006c"


class TestXor:
    def test_xor_equal_length(self) -> None:
        assert _xor(b"\xff\x00", b"\x0f\xf0") == b"\xf0\xf0"

    def test_xor_identity(self) -> None:
        data = b"\xab\xcd\xef\x01"
        assert _xor(data, b"\x00\x00\x00\x00") == data


class TestComputeSeed:
    def test_seed_has_version_8_bits(self) -> None:
        seed = _compute_seed(b"\x00" * 8, b"\x00" * 4)
        seed_int = struct.unpack(">I", seed)[0]
        # Version bits (top nibble of upper 16 bits) must be 0x8
        assert (seed_int >> 28) & 0xF == 0x8
        # Variant bits (top 2 bits of lower 16 bits) must be 0b10
        assert (seed_int >> 14) & 0x3 == 0x2


@pytest.mark.parametrize(
    "vector",
    VECTORS,
    ids=VECTOR_IDS,
)
class TestDecode:
    def test_decode_returns_correct_integer_id(
        self, vector: dict[str, int | str]
    ) -> None:
        result = decode(str(vector["uuid"]))
        assert result.id == vector["id"]
        assert result.namespace == vector["namespace"]

    def test_decode_uuid_object(self, vector: dict[str, int | str]) -> None:
        result = decode(uuid_mod.UUID(str(vector["uuid"])))
        assert result.id == vector["id"]
        assert result.namespace == vector["namespace"]


@pytest.mark.parametrize("vector", VECTORS, ids=VECTOR_IDS)
def test_roundtrip(vector: dict[str, int | str]) -> None:
    original = IntegerId(int(vector["id"]), int(vector["namespace"]))
    assert decode(encode(original)) == original


class TestDecodeErrors:
    def test_non_version_8_uuid_raises(self) -> None:
        # Version 4 UUID
        with pytest.raises(ValueError, match="Version 8"):
            decode("550e8400-e29b-41d4-a716-446655440000")

    def test_invalid_checksum_raises(self) -> None:
        # Valid V8 format but not produced by this algorithm
        with pytest.raises(ValueError, match="checksum"):
            decode("00000000-0000-8000-8000-000000000001")
