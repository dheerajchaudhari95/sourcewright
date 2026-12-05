from django.conf import settings
from django.core.cache import cache
from django.core.management.base import BaseCommand, CommandError
from django.db import connection


class Command(BaseCommand):
    help = "Verify that the configured Django default cache backend is operational."

    def handle(self, *args, **options):
        default_cfg = settings.CACHES.get("default", {})
        backend = default_cfg.get("BACKEND", "")
        location = default_cfg.get("LOCATION", "")

        if "DatabaseCache" in backend:
            tables = set(connection.introspection.table_names())
            if location not in tables:
                raise CommandError(
                    f"DatabaseCache table '{location}' does not exist. "
                    "Run: python server/manage.py createcachetable"
                )

        try:
            cache.set("sourcewright_cache_health", "ok", timeout=5)
            val = cache.get("sourcewright_cache_health")
        except Exception as exc:
            raise CommandError(f"Default cache check failed ({backend}): {exc}") from exc

        if val != "ok":
            raise CommandError(f"Default cache read/write mismatch on {backend}.")

        self.stdout.write(f"Cache check passed: backend={backend}, location={location}")
