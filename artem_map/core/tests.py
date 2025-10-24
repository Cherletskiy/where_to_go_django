from django.test import TestCase
from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import override_settings
import tempfile
from .models import Place, Image


# Временная папка для медиа
TEST_MEDIA_ROOT = tempfile.mkdtemp()


class PlaceModelTest(TestCase):
    def test_create_place_with_minimal_data(self):
        """Тест создания объекта с минимальными обязательными полями"""
        place = Place.objects.create(
            title='Тестовый объект'
        )
        self.assertEqual(place.title, 'Тестовый объект')
        self.assertEqual(place.short_description, '')
        self.assertEqual(place.long_description, '')
        self.assertEqual(place.coordinates, '')

    def test_validate_correct_coordinates(self):
        """Тест валидных координат"""
        place = Place(
            title='Тестовый объект',
            coordinates='55.7558, 37.6173'
        )
        place.full_clean()

    def test_validate_incorrect_coordinates_format(self):
        """Тест некорректного формата координат"""
        place = Place(
            title='Тестовый объект',
            coordinates='55.7558'
        )
        with self.assertRaises(ValidationError):
            place.full_clean()

    def test_validate_incorrect_coordinates_values(self):
        """Тест некорректных значений координат"""
        place = Place(
            title='Тестовый объект',
            coordinates='100, 181'
        )
        with self.assertRaises(ValidationError):
            place.full_clean()

    def test_validate_non_numeric_coordinates(self):
        """Тест нечисловых координат"""
        place = Place(
            title='Тестовый объект',
            coordinates='текст, 100'
        )
        with self.assertRaises(ValidationError):
            place.full_clean()

    def test_blank_fields(self):
        """Тест пустых необязательных полей"""
        place = Place.objects.create(
            title='Тестовый объект',
            short_description='',
            long_description='',
            coordinates=''
        )
        self.assertEqual(place.short_description, '')
        self.assertEqual(place.long_description, '')
        self.assertEqual(place.coordinates, '')


class APITest(TestCase):
    def test_places_geojson(self):
        """Тест GeoJSON API"""
        Place.objects.create(
            title="Тест место",
            coordinates="55.7558, 37.6173"
        )

        response = self.client.get('/api/places/')
        self.assertEqual(response.status_code, 200)
        self.assertIn('features', response.json())

    def test_geojson_empty(self):
        """Тест GeoJSON когда нет мест"""
        response = self.client.get('/api/places/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()['features']), 0)

    def test_place_details(self):
        """Тест деталей места"""
        place = Place.objects.create(
            title="Тест место",
            short_description="Краткое описание",
            long_description="Подробное описание",
            coordinates="55.7558, 37.6173"
        )

        response = self.client.get(f'/api/place/{place.id}/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['title'], 'Тест место')
        self.assertEqual(response.json()['description_short'], 'Краткое описание')
        self.assertEqual(response.json()['description_long'], 'Подробное описание')

    def test_place_details_404(self):
        """Тест 404 для несуществующего места"""
        response = self.client.get('/api/place/999/')
        self.assertEqual(response.status_code, 404)

    def test_home_page(self):
        """Главная страница открывается"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)


@override_settings(MEDIA_ROOT=TEST_MEDIA_ROOT)
class ImageModelTest(TestCase):
    def test_image_upload(self):
        """Тест загрузки изображения"""
        place = Place.objects.create(title="Тест")

        fake_image = SimpleUploadedFile(
            "test.jpg",
            b"file_content",
            content_type="image/jpeg"
        )

        image = Image.objects.create(
            place=place,
            image=fake_image
        )

        self.assertTrue(image.image.name.startswith('places_images/'))