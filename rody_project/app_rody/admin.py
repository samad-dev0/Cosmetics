from django.contrib import admin
from .models import Category, Article

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'parent', 'slug']
    list_filter = ['parent']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['name']


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'is_active', 'created_at']
    list_filter = ['category', 'is_active', 'has_petit', 'has_moyen', 'has_grand', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    ordering = ['-created_at']
    
    fieldsets = (
        ('Informations générales', {
            'fields': ('name', 'slug', 'category', 'image', 'description', 'is_active')
        }),
        ('Tailles disponibles', {
            'fields': ('has_petit', 'has_moyen', 'has_grand')
        }),
        ('Prix unitaire (CFA)', {
            'fields': ('prix_unitaire_petit', 'prix_unitaire_moyen', 'prix_unitaire_grand')
        }),
        ('Prix paquet (CFA)', {
            'fields': ('prix_paquet_petit', 'prix_paquet_moyen', 'prix_paquet_grand')
        }),
        ('Prix carton (CFA)', {
            'fields': ('prix_carton_petit', 'prix_carton_moyen', 'prix_carton_grand')
        }),
    )
