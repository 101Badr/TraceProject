"""Root URL configuration.

Note: MEDIA_URL is deliberately not served here. Private uploads are streamed
by permission-checked views (reports:image, matching:claim_proof, accounts:avatar…).
"""

from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "مفقود | TRACE — إدارة المنصة"
admin.site.site_title = "TRACE Admin"
admin.site.index_title = "لوحة مدير المنصة"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("reports/", include("reports.urls")),
    path("matching/", include("matching.urls")),
    path("", include("main.urls")),
    path("", include("accounts.urls")),
]

handler403 = "main.views.error_403"
handler404 = "main.views.error_404"
handler500 = "main.views.error_500"
