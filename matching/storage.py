"""Private storage for ownership proofs attached to claims: matching/media/ (see main/storage.py)."""

from main.storage import AppMediaStorage


def matching_media():
    return AppMediaStorage("matching")
