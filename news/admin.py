from django.contrib import admin
from . models import Articles

admin.site.register(Articles)

from .models import News, NewsTranslation

class NewsTranslationInline(admin.TabularInline):
    model = NewsTranslation
    extra = 1  # количество пустых форм для нового перевода

# Основная модель News
@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    inlines = [NewsTranslationInline]
    list_display = ('slug', 'created_at')
