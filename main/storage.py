"""Private upload storage, one folder per app.

Uploads live with the app that owns them (settings.APP_MEDIA_ROOTS):
  accounts → accounts/media/   (organization logos, avatars)
  reports  → reports/media/    (report images)
  matching → matching/media/   (ownership proofs)

Nothing here is reachable by URL: MEDIA_URL is not routed and staticfiles only
serves <app>/static/. Every file is streamed by a view that checks the user's
organization and role first (accounts:avatar, reports:image, matching:claim_proof…).
"""

import os

from django.conf import settings
from django.core.files.storage import FileSystemStorage


class AppMediaStorage(FileSystemStorage):
    """FileSystemStorage rooted at settings.APP_MEDIA_ROOTS[app_label].

    The root is read from settings on every access (not cached), so tests can
    point it at a temporary folder with override_settings(APP_MEDIA_ROOTS=…).
    """

    def __init__(self, app_label: str):
        self.app_label = app_label
        super().__init__()

    @property
    def base_location(self):
        return str(settings.APP_MEDIA_ROOTS[self.app_label])

    @property
    def location(self):
        return os.path.abspath(self.base_location)
