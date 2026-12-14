from django.db import migrations


def populate(apps, schema_editor):
    services = apps.get_model("services", "Service").objects.using(schema_editor.connection.alias)
    if services.exists():
        return
    entries = [
        ('loading', 'Погрузочно-разгрузочные работы'),
        ('earthworks', 'Земляные работы'),
        ('snow-removal', 'Уборка снега'),
        ('equipment-transport', 'Перевозка спецтехники'),
        ('debris-removal', 'Вывоз строительного мусора'),
        ('sand-transport', 'Перевозка песка и грунта'),
    ]
    for index, (slug, title) in enumerate(entries, 1):
        services.create(title=title, slug=slug, sort_order=index)


class Migration(migrations.Migration):
    dependencies = [("services", "0001_initial")]
    operations = [migrations.RunPython(populate, migrations.RunPython.noop)]
