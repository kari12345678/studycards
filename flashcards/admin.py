from django.contrib import admin
from .models import Lang, Card, StandardCard, Category

@admin.register(Lang)
class LangAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'code')
    search_fields = ('name', 'code')

@admin.register(Card)
class CardAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'word', 'trans', 'studied', 'date', 'lang', 'category')
    list_filter = ('studied', 'user', 'lang', 'category')
    search_fields = ('word', 'trans')
    list_editable = ('studied',)  

@admin.register(StandardCard)
class StandardCardAdmin(admin.ModelAdmin):
    list_display = ('id', 'lang', 'word', 'trans', 'category')
    search_fields = ('word', 'trans')
    list_filter = ('lang', 'category')

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)