# admin.py

from django.contrib import admin
from unfold.admin import ModelAdmin

from .models import Teste


@admin.register(Teste)
class TesteAdmin(ModelAdmin):
    conditional_fields = {
        "country": "different_address == true",
        "city": "different_address == true",
        "address": "different_address == true",
    }