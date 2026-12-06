from django.shortcuts import render


FLEET = (
    {
        "name": "Самосвал Shaanxi",
        "capacity": "18 м³",
        "image": "images/equipment/shaanxi-dump-truck.webp",
        "alt": "Самосвал Shaanxi на заснеженной дороге",
    },
    {
        "name": "Самосвал SHACMAN X3000",
        "capacity": "30 м³",
        "image": "images/equipment/shacman-x3000.webp",
        "alt": "Красный самосвал SHACMAN X3000",
        "photo_tone": "reference",
    },
    {
        "name": "Фронтальный погрузчик XCMG",
        "image": "images/equipment/xcmg-wheel-loader.webp",
        "alt": "Фронтальный погрузчик XCMG ZL30G",
        "photo_tone": "shade",
    },
    {
        "name": "Фронтальный погрузчик Shanbo",
        "image": "images/equipment/shanbo-wheel-loader.webp",
        "alt": "Жёлтый фронтальный погрузчик Shanbo LW30 с ковшом",
    },
    {
        "name": "Колёсный экскаватор Doosan",
        "image": "images/equipment/doosan-wheeled-excavator.webp",
        "alt": "Колёсный экскаватор Doosan DX140W",
        "photo_tone": "shade",
    },
    {
        "name": "Гусеничный экскаватор Doosan DX300",
        "image": "images/equipment/doosan-dx300.webp",
        "alt": "Гусеничный экскаватор Doosan DX300LC",
    },
    {
        "name": "Гусеничный бульдозер Zoomlion ZD220-3",
        "image": "images/equipment/zoomlion-bulldozer.webp",
        "alt": "Жёлтый гусеничный бульдозер Zoomlion ZD220-3",
    },
    {
        "name": "Автобетоносмеситель",
        "capacity": "7 м³",
        "image": "images/equipment/concrete-mixer-truck.webp",
        "alt": "Автобетоносмеситель Zoomlion M3000S",
        "photo_tone": "shade",
    },
    {
        "name": "Дорожный каток",
        "image": "images/equipment/road-roller.webp",
        "alt": "Дорожный каток Bomag BW 213 D",
    },
)


def catalog(request):
    return render(request, "equipment/catalog.html", {"fleet": FLEET})
