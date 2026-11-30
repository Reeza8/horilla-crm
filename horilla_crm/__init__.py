"""CRM module initialization."""

from django.conf import settings

# The CRM's branding, unless the deployment's settings name its own module.
if not getattr(settings, "BRANDING_MODULE", None):
    settings.BRANDING_MODULE = "horilla_crm.__branding__"
