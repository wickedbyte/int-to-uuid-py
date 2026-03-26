from __future__ import annotations

import pytest

from int_to_uuid import ID_MAX, NAMESPACE_MAX, IntegerId


class TestIntegerIdValidation:
    def test_min_values(self) -> None:
        result = IntegerId(0, 0)
        assert result.id == 0
        assert result.namespace == 0

    def test_max_values(self) -> None:
        result = IntegerId(ID_MAX, NAMESPACE_MAX)
        assert result.id == ID_MAX
        assert result.namespace == NAMESPACE_MAX

    def test_default_namespace_is_zero(self) -> None:
        result = IntegerId(42)
        assert result.namespace == 0

    def test_frozen(self) -> None:
        result = IntegerId(1, 0)
        with pytest.raises(AttributeError):
            result.id = 2  # type: ignore[misc]

    def test_id_below_min(self) -> None:
        with pytest.raises(ValueError, match="id must be between"):
            IntegerId(-1)

    def test_id_above_max(self) -> None:
        with pytest.raises(ValueError, match="id must be between"):
            IntegerId(ID_MAX + 1)

    def test_namespace_above_max(self) -> None:
        with pytest.raises(ValueError, match="namespace must be between"):
            IntegerId(0, NAMESPACE_MAX + 1)

    def test_namespace_below_min(self) -> None:
        with pytest.raises(ValueError, match="namespace must be between"):
            IntegerId(0, -1)
