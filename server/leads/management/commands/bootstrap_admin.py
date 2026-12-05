import os
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = (
        "Create an initial Django superuser from ADMIN_BOOTSTRAP_USERNAME, "
        "ADMIN_BOOTSTRAP_EMAIL, and ADMIN_BOOTSTRAP_PASSWORD if no superuser exists yet."
    )

    def handle(self, *args, **options):
        user_model = get_user_model()
        if user_model.objects.filter(is_superuser=True).exists():
            self.stdout.write("A superuser already exists; skipping bootstrap_admin.")
            return

        username = os.environ.get("ADMIN_BOOTSTRAP_USERNAME", "").strip()
        email = os.environ.get("ADMIN_BOOTSTRAP_EMAIL", "").strip()
        password = os.environ.get("ADMIN_BOOTSTRAP_PASSWORD", "")

        if not username or not email or not password:
            self.stdout.write(
                "ADMIN_BOOTSTRAP_USERNAME, ADMIN_BOOTSTRAP_EMAIL, and ADMIN_BOOTSTRAP_PASSWORD "
                "must all be set to create an initial superuser; skipping."
            )
            return

        user_model.objects.create_superuser(username=username, email=email, password=password)
        self.stdout.write(self.style.SUCCESS(f"Created initial superuser '{username}'."))
