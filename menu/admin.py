from django.contrib import admin
from .models import Entree, Plat

# Register your models here.
@admin.register(Plat)
class PlatAdmin (admin.ModelAdmin):
    list_display = ["nom", "prix", "disponible", "vegan"]
    list_editable = ["prix", "disponible"]
    list_filter = ["prix", "vegan", "disponible"]

@admin.register(Entree)
class EntreeAdmin(admin.ModelAdmin):
    list_display = ["nom", "prix", "disponible", "vegan"]
    list_editable = ["prix", "disponible"]
    list_filter = ["prix", "vegan", "disponible"]