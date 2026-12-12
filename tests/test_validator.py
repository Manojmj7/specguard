import pytest

from app.validator import validate_attendee_count


@pytest.mark.parametrize("attendee_count", [1, 50, 100])
def test_validate_attendee_count_valid(attendee_count: int) -> None:
    is_valid, reason = validate_attendee_count(attendee_count)
    assert is_valid is True
    assert reason == "valid"


@pytest.mark.parametrize("attendee_count", [0, 101, -5, "2", None, 2.5, 2.0, True, False],)
def test_validate_attendee_count_invalid(attendee_count: object) -> None:
    is_valid, reason = validate_attendee_count(attendee_count)
    assert is_valid is False
    assert isinstance(reason, str)
    assert reason.strip() != ""