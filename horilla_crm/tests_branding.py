"""BRANDING_MODULE: the CRM default, or the deployment's own module."""

import importlib

from django.conf import settings
from django.test import SimpleTestCase, override_settings

import horilla_crm


class BrandingModuleSettingTests(SimpleTestCase):
    """horilla_crm only fills BRANDING_MODULE when settings leave it empty."""

    @override_settings(BRANDING_MODULE=None)
    def test_the_crm_branding_is_the_default(self):
        importlib.reload(horilla_crm)
        self.assertEqual(settings.BRANDING_MODULE, "horilla_crm.__branding__")

    @override_settings(BRANDING_MODULE="my_deployment.branding")
    def test_a_deployment_module_is_kept(self):
        importlib.reload(horilla_crm)
        self.assertEqual(settings.BRANDING_MODULE, "my_deployment.branding")
