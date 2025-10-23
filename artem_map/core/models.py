from django.db import models
from django.core.exceptions import ValidationError
from ckeditor.fields import RichTextField


class Place(models.Model):
    title = models.CharField(max_length=200, verbose_name='Название')
    short_description = models.TextField(verbose_name='Краткое описание', blank=True)
    long_description = RichTextField(verbose_name='Подробное описание', blank=True)
    coordinates = models.CharField(max_length=100, verbose_name='Координаты', blank=True,
                                   help_text='Формат: широта, долгота')

    def clean(self):
        """Валидация координат перед сохранением"""
        super().clean()

        if self.coordinates:
            try:
                coords = [coord.strip() for coord in self.coordinates.split(',')]
                if len(coords) != 2:
                    raise ValidationError({'coordinates': 'Введите 2 координаты через запятую'})

                lat, lng = float(coords[0]), float(coords[1])

                if not (-90 <= lat <= 90) or not (-180 <= lng <= 180):
                    raise ValidationError(f'Некорректные значения координат. '
                                          f'Широта: {lat} должна быть в диапазоне от -90 до 90. '
                                          f'Долгота: {lng} должна быть в диапазоне от -180 до 180'
                                          )

            except ValueError:
                raise ValidationError({'coordinates': 'Координаты должны быть числами'})

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Место'
        verbose_name_plural = 'Места'


class Image(models.Model):
    place = models.ForeignKey(Place, on_delete=models.CASCADE, related_name='images', verbose_name='Место')
    image = models.ImageField(upload_to='places_images/', verbose_name='Фотография')
    order = models.PositiveIntegerField(default=0, blank=True, verbose_name='Порядок')

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"Фото для {self.place.title}"