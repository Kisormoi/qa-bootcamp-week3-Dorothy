#user1 with settings and notifications

user1 = {
    'id': 1,
    'username': 'Dorothy',
    'settings': {
        'notifications': True
    }
}

#user2 with no settings
user2 = {
    'id': 2,
    'username': 'Kisormoi'
}

#user3 with settings but without notifications
user3 = {
    'id': 3,
    'username': 'DKisormoi',
    'settings': {}
}


# notification status
def is_notified(user):
    if not isinstance(user, dict):
        return False
    settings = user.get('settings')
    if not isinstance(settings, dict):
        return False
    return settings.get('notifications', False)


# display users
print(user1)
print(user2)
print(user3)

# check notification status
print(f"{user1['username']}: {is_notified(user1)}")
print(f"{user2['username']}: {is_notified(user2)}")
print(f"{user3['username']}: {is_notified(user3)}")
