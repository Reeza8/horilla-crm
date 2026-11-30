"""AppLauncher: Celery Beat schedule registration."""

from types import SimpleNamespace
from unittest import mock

from django.conf import settings
from django.test import SimpleTestCase, override_settings

from horilla.apps import AppLauncher

SCHEDULE = {
    "fetch-emails-every-minute": {"task": "app.tasks.fetch", "schedule": 60},
    "process-mails": {"task": "app.tasks.process", "schedule": 10},
}


class CeleryBeatRegistrationTests(SimpleTestCase):
    """CELERY_BEAT_DISABLED keeps named jobs out of the schedule."""

    def register(self):
        launcher = AppLauncher.__new__(AppLauncher)
        launcher.name = "app"
        module = SimpleNamespace(HORILLA_BEAT_SCHEDULE=SCHEDULE)
        with mock.patch.object(
            launcher, "celery_schedule_module", "celery_schedules"
        ), mock.patch("horilla.apps.importlib.import_module", return_value=module):
            launcher._register_celery_schedule()

    @override_settings(CELERY_BEAT_SCHEDULE={}, CELERY_BEAT_DISABLED=[])
    def test_every_job_is_registered_by_default(self):
        self.register()
        self.assertEqual(set(settings.CELERY_BEAT_SCHEDULE), set(SCHEDULE))

    @override_settings(
        CELERY_BEAT_SCHEDULE={}, CELERY_BEAT_DISABLED=["fetch-emails-every-minute"]
    )
    def test_a_disabled_job_is_left_out(self):
        self.register()
        self.assertEqual(set(settings.CELERY_BEAT_SCHEDULE), {"process-mails"})
