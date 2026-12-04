
import pytest
from profile_validator import is_notified

# TEST CASES 
#
# 1. on:
#    Notifications are enabled, so the function should return True.
#
# 2. no_settings:
#    The user has no settings, so the function should return False.
#
# 3. no_notification_key:
#    Settings exist, but the notifications key is missing,
#    so the function should return False.
#
# 4. settings_none:
#    The user's settings value is None,
#    so the function should return False


@pytest.mark.parametrize(
    "user, expected",
    [
        (
            {"settings": {"notifications": True}},
            True
        ),
        (
            {},
            False
        ),
        (
            {"settings": {}},
            False
        ),
        (
            {"settings": None},
            False
        ),
    ],
    ids=["on", "no_settings", "no_notification_key", "settings_none"]
)
def test_is_notified(user, expected):
    assert is_notified(user) == expected
