from django.db import migrations


def create_sales_group(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    Permission = apps.get_model("auth", "Permission")
    ContentType = apps.get_model("contenttypes", "ContentType")

    lead_ct, _ = ContentType.objects.get_or_create(app_label="leads", model="lead")
    view_perm, _ = Permission.objects.get_or_create(
        codename="view_lead",
        content_type=lead_ct,
        defaults={"name": "Can view lead"},
    )
    change_perm, _ = Permission.objects.get_or_create(
        codename="change_lead",
        content_type=lead_ct,
        defaults={"name": "Can change lead"},
    )

    group, _ = Group.objects.get_or_create(name="Sales")
    group.permissions.add(view_perm, change_perm)


def remove_sales_group(apps, schema_editor):
    Group = apps.get_model("auth", "Group")
    Group.objects.filter(name="Sales").delete()


class Migration(migrations.Migration):
    dependencies = [
        ("leads", "0001_initial"),
        ("auth", "0012_alter_user_first_name_max_length"),
        ("contenttypes", "0002_remove_content_type_name"),
    ]

    operations = [
        migrations.RunPython(create_sales_group, reverse_code=remove_sales_group),
    ]
