from django.apps import AppConfig


class MainConfig(AppConfig):
    """Public pages + everything the platform shares: base templates, navbar/sidebar/footer,
    UI components, the design system (light/dark), branding, hero media and the error pages."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "main"
    verbose_name = "الواجهة العامة والتصميم المشترك"
