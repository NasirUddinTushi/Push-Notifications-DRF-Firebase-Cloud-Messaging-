from django.contrib import admin
from .models import Device

@admin.register(Device)
class DeviceAdmin(admin.ModelAdmin):
    list_display = ("id", "platform", "user", "created_at", "last_seen")
    search_fields = ("token",)
    list_filter = ("platform",)
