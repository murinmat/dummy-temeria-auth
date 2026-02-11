import random


def can_auth(name: str) -> bool:
    return random.random() > 0.5


def get_auth_url() -> str:
    return 'haha'
