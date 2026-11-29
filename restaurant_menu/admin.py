from django.contrib import admin

from .models import Item


@admin.register(Item)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ("meal", "meal_type", "price", "status", "date_updated")
    list_filter = ("status", "meal_type")
    search_fields = ("meal", "description")
