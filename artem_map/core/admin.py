from django.contrib import admin
from django.utils.html import format_html
from ckeditor.fields import RichTextField
from ckeditor.widgets import CKEditorWidget
from .models import Place, Image


class ImageInline(admin.TabularInline):
    model = Image
    extra = 1
    fields = ('image', 'preview', 'order')
    readonly_fields = ('preview',)

    def preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="max-height: 200px;">', obj.image.url)
        return "Нет фото"
    preview.short_description = 'Превью'


@admin.register(Place)
class PlaceAdmin(admin.ModelAdmin):
    list_display = ('title', 'coordinates')
    search_fields = ('title',)
    inlines = [ImageInline]
    exclude = ('id',)
    formfield_overrides = {
        RichTextField: {'widget': CKEditorWidget()},
    }
