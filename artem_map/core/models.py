from django.db import models
from ckeditor.fields import RichTextField


class Place(models.Model):
    title = models.CharField(max_length=200, verbose_name='Название')
    short_description = models.TextField(verbose_name='Краткое описание', blank=True)
    long_description = RichTextField(verbose_name='Подробное описание', blank=True)
    coordinates = models.CharField(max_length=100, verbose_name='Координаты', blank=True, help_text='Формат: "широта, долгота"')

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