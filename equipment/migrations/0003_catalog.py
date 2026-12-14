from django.db import migrations


def populate(apps, schema_editor):
    fleet = apps.get_model("equipment", "Equipment").objects.using(schema_editor.connection.alias)
    # Restore the original catalog only for an empty database.
    if not fleet.exists():
        original = [
            ('Самосвал Shaanxi', 'shaanxi-dump-truck.webp', '18 м³', ''),
            ('Самосвал SHACMAN X3000', 'shacman-x3000.webp', '30 м³', 'reference'),
            ('Фронтальный погрузчик XCMG', 'xcmg-wheel-loader.webp', '', 'shade'),
            ('Фронтальный погрузчик Shanbo', 'shanbo-wheel-loader.webp', '', ''),
            ('Колёсный экскаватор Doosan', 'doosan-wheeled-excavator.webp', '', 'shade'),
            ('Гусеничный экскаватор Doosan DX300', 'doosan-dx300.webp', '', ''),
            ('Гусеничный бульдозер Zoomlion ZD220-3', 'zoomlion-bulldozer.webp', '', ''),
            ('Автобетоносмеситель', 'concrete-mixer-truck.webp', '7 м³', 'shade'),
        ]
        for index, (name, filename, capacity, tone) in enumerate(original, 1):
            fleet.create(name=name, capacity=capacity, sort_order=index, photo_tone=tone,
                         static_image="images/equipment/" + filename, alt=name)

    rollers = fleet.filter(name__iexact="Дорожный каток")
    if rollers.exists():
        rollers.filter(capacity="").update(capacity="15–17 т")
    elif not fleet.filter(name__icontains="Дорожный каток 15").exists():
        fleet.create(name="Дорожный каток", capacity="15–17 т", sort_order=9,
                     static_image="images/equipment/road-roller.webp", alt="Дорожный каток")
    if not fleet.filter(name__icontains="гидромолот").exists():
        fleet.create(name="Экскаватор с гидромолотом", sort_order=10,
                     static_image="images/equipment/breaker.jpg", alt="Экскаватор с гидромолотом")


class Migration(migrations.Migration):
    dependencies = [("equipment", "0002_equipment_static_image")]
    operations = [migrations.RunPython(populate, migrations.RunPython.noop)]
