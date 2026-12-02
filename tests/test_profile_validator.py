from profile_validator import is_notified

# Notification enabled test
def test_notification_enabled():
    user = {
        'settings': {
            'notifications': True
        }
    }
    assert is_notified(user) == True

#User with no settings
def test_missing_settings():
    user = {}
    
    assert is_notified(user) == False

#settings exists but notification key is missing
def test_missing_notification_key():
    user = {
        "settings": {}
    }

    assert is_notified(user) == False

# settings are none
def test_settings_none():
    user = {
        "settings": None
    }

    assert is_notified(user) == False
