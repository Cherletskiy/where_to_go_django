from django.views.static import serve
from django.conf import settings
from django.http import JsonResponse, Http404
from core.models import Place


def home(request):
    file_path = 'index.html'
    return serve(request, file_path, document_root=settings.STATICFILES_DIRS[0])


def places_geojson(request):
    places = Place.objects.all()
    geojson = {
        "type": "FeatureCollection",
        "features": []
    }
    for place in places:
        coords = [float(coord.strip()) for coord in place.coordinates.split(',')]
        coordinates = [coords[1], coords[0]]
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
    return JsonResponse(geojson, json_dumps_params={'ensure_ascii': False})


def place_details(request, place_id):
    try:
        place = Place.objects.get(id=place_id)
        details = {
            "title": place.title,
            "imgs": [image.image.url for image in place.images.all()],
            "description_short": place.short_description,
            "description_long": place.long_description
        }
        return JsonResponse(details, json_dumps_params={'ensure_ascii': False})
    except Place.DoesNotExist:
        raise Http404("Место не найдено")