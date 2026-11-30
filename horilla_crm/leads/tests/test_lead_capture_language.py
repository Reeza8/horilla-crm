"""The web-to-lead form's languages follow ALLOWED_LANGUAGES, migration-free."""

from django.test import SimpleTestCase, override_settings

from horilla_crm.leads.models import LeadCaptureForm

FEWER_LANGUAGES = [("en", "English", "usa.jpg"), ("fa", "Persian", "iran.svg")]


class LeadCaptureLanguageChoicesTests(SimpleTestCase):
    """A deployment may offer fewer languages without a pending migration."""

    def field(self):
        return LeadCaptureForm._meta.get_field("language")

    @override_settings(ALLOWED_LANGUAGES=FEWER_LANGUAGES)
    def test_choices_follow_the_setting(self):
        self.assertEqual([code for code, _label in self.field().choices], ["en", "fa"])

    def test_migrations_store_the_callable_not_the_languages(self):
        """A list would be frozen into the migration and differ per deployment."""
        from horilla_crm.leads.models.base import lead_capture_language_choices

        _name, _path, _args, kwargs = self.field().deconstruct()
        self.assertIs(kwargs["choices"], lead_capture_language_choices)
