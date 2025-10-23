from django.db.models import Prefetch
from django.shortcuts import get_object_or_404
from django.views.static import serve
from django.conf import settings
from django.http import JsonResponse, HttpRequest
from django.core.cache import cache
from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from core.models import Place, Image


@receiver([post_save, post_delete], sender=Place)
@receiver([post_save, post_delete], sender=Image)
def clear_places_cache(sender, **kwargs):
    """Очищает кэш при изменении данных"""
    cache.delete('places-geojson')


def home(request: HttpRequest):
    """Главная страница - отдаёт index.html"""
    file_path = 'index.html'
    return serve(request, file_path, document_root=settings.STATICFILES_DIRS[0])


def places_geojson(request: HttpRequest) -> JsonResponse:
    """Возвращает GeoJSON с метками на карте.
    Использует кэш, если его нет - устанавливает на 60 минут"""
    cache_key = 'places-geojson'
    cached_data = cache.get(cache_key)

    if cached_data is not None:
        return JsonResponse(cached_data, json_dumps_params={'ensure_ascii': False})

    places = Place.objects.all()
    geojson = {
        "type": "FeatureCollection",
        "features": []
    }

    for place in places:
        try:
            coords = [float(coord.strip()) for coord in place.coordinates.split(',')]
            if len(coords) != 2:
                raise ValueError("Должно быть 2 координаты")
            coordinates = [coords[1], coords[0]]
        except (ValueError, AttributeError) as e:
            continue

        feature = {
            "type": "Feature",
            "geometry": {
                "type": "Point",
                "coordinates": coordinates
            },
            "properties": {
                "title": place.title,
                "placeId": str(place.id),
                "detailsUrl": f"/api/place/{place.id}/"
            }
        }
        geojson["features"].append(feature)

    cache.set(cache_key, geojson, timeout=60*60)
    return JsonResponse(geojson, json_dumps_params={'ensure_ascii': False})


def place_details(request: HttpRequest, place_id: int) -> JsonResponse:
    """Возвращает подробную информацию о месте по id"""
    place = get_object_or_404(
        Place.objects.prefetch_related(
            Prefetch('images', queryset=Image.objects.order_by('order'))
        ),
        id=place_id
    )

    images_urls = [image.image.name for image in place.images.all() if image.image.name]

    details = {
        "title": place.title,
        "imgs": [settings.MEDIA_URL + url for url in images_urls],
        "description_short": place.short_description,
        "description_long": place.long_description
    }

    return JsonResponse(details, json_dumps_params={'ensure_ascii': False})