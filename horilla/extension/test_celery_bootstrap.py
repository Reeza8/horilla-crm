"""Extensions are composed in Celery workers, which never serve a request."""

from unittest import mock

from celery.signals import worker_init, worker_process_init
from django.test import SimpleTestCase

from horilla.horilla_celery import bootstrap_extensions_in_worker


class CeleryWorkerBootstrapTests(SimpleTestCase):
    """bootstrap_extensions() runs when a worker or its child starts."""

    def test_worker_signals_run_the_bootstrap(self):
        for signal in (worker_init, worker_process_init):
            with self.subTest(signal=signal.name):
                receivers = [entry[1] for entry in signal.receivers]
                self.assertIn(bootstrap_extensions_in_worker, receivers)

    def test_the_bootstrap_composes_mixin_extensions(self):
        with mock.patch(
            "horilla.extension.bootstrap.bootstrap_extensions"
        ) as bootstrap:
            worker_process_init.send(sender=None)
        bootstrap.assert_called_once_with()
