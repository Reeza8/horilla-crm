"""Celery application configuration for the Horilla project."""

import os

from celery import Celery
from celery.signals import worker_init, worker_process_init

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "horilla.settings")

app = Celery("horilla")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()


def bootstrap_extensions_in_worker(**_kwargs):
    """
    Compose the ``_inherit_*`` extensions in a Celery worker.

    Web processes compose them on the first request (``request_started`` in
    ``horilla/urls/project.py``); the direct call there runs before the apps
    are ready and composes nothing for ``_inherit_mixin``. A worker never
    serves a request, so without this a task (a scheduled export, an
    automation) would run with no mixin extension applied. Safe to call more
    than once.
    """
    # Lazy import: the apps are only ready once the worker has started.
    from horilla.extension.bootstrap import bootstrap_extensions

    bootstrap_extensions()


# worker_init for the solo and thread pools, worker_process_init for each
# prefork child.
worker_init.connect(bootstrap_extensions_in_worker, weak=False)
worker_process_init.connect(bootstrap_extensions_in_worker, weak=False)
