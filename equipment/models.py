from django.db import models

class Equipment(models.Model):
    name = models.CharField("Название", max_length=200)
    capacity = models.CharField("Объем / Характеристика", max_length=50, blank=True)
    image = models.ImageField("Фото", upload_to='equipment/')
    static_image = models.CharField("Статичная картинка", max_length=255, blank=True, null=True)
    alt = models.CharField("Alt-текст", max_length=200, blank=True)
    photo_tone = models.CharField("Тон фона", max_length=50, blank=True)
    is_active = models.BooleanField("Показывать на сайте", default=True)
    sort_order = models.IntegerField("Порядок сортировки", default=0)

    class Meta:
        verbose_name = "Спецтехника"
        verbose_name_plural = "Каталог спецтехники"

    def __str__(self):
        return self.name

    @property
    def category(self):
        # Keep new admin entries visible even when the name doesn't match a known type.
        name = self.name.casefold()
        for word, label in (
            ("самосвал", "Самосвалы"), ("экскаватор", "Экскаваторы"),
            ("погрузчик", "Погрузчики"), ("бульдозер", "Бульдозеры"),
            ("каток", "Катки"), ("бетоносмеситель", "Бетоносмесители"),
        ):
            if word in name:
                return label
        return "Другая техника"
