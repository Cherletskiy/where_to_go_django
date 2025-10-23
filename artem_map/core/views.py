from django.http import HttpResponse
from django.views.static import serve
from django.conf import settings


def home(request):
    file_path = 'index.html'
    return serve(request, file_path, document_root=settings.STATICFILES_DIRS[0])