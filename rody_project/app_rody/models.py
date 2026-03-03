from django.db import models
from django.urls import reverse

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Nom de la catégorie")
    slug = models.SlugField(max_length=100, unique=True)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='children', verbose_name="Catégorie parente")
    description = models.TextField(blank=True, verbose_name="Description")
    
    class Meta:
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('category_detail', kwargs={'slug': self.slug})


class Article(models.Model):
    SIZE_CHOICES = [
        ('petit', 'Petit'),
        ('moyen', 'Moyen'),
        ('grand', 'Grand'),
    ]
    
    name = models.CharField(max_length=200, verbose_name="Nom de l'article")
    slug = models.SlugField(max_length=200, unique=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='articles', verbose_name="Catégorie")
    image = models.ImageField(upload_to='articles/', verbose_name="Image du produit")
    description = models.TextField(verbose_name="Informations du produit")
    
    # Tailles disponibles
    has_petit = models.BooleanField(default=True, verbose_name="Disponible en petit")
    has_moyen = models.BooleanField(default=True, verbose_name="Disponible en moyen")
    has_grand = models.BooleanField(default=True, verbose_name="Disponible en grand")
    
    # Prix unitaire
    prix_unitaire_petit = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="Prix unitaire petit (CFA)")
    prix_unitaire_moyen = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="Prix unitaire moyen (CFA)")
    prix_unitaire_grand = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="Prix unitaire grand (CFA)")
    
    # Prix paquet
    prix_paquet_petit = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="Prix paquet petit (CFA)")
    prix_paquet_moyen = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="Prix paquet moyen (CFA)")
    prix_paquet_grand = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="Prix paquet grand (CFA)")
    
    # Prix carton
    prix_carton_petit = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="Prix carton petit (CFA)")
    prix_carton_moyen = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="Prix carton moyen (CFA)")
    prix_carton_grand = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="Prix carton grand (CFA)")
    
    is_active = models.BooleanField(default=True, verbose_name="Actif")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Date de modification")
    
    class Meta:
        verbose_name = "Article"
        verbose_name_plural = "Articles"
        ordering = ['-created_at']
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('article_detail', kwargs={'slug': self.slug})
    
    def get_price(self, size, purchase_type):
        """Retourne le prix selon la taille et le type d'achat"""
        if purchase_type == 'unitaire':
            if size == 'petit':
                return self.prix_unitaire_petit
            elif size == 'moyen':
                return self.prix_unitaire_moyen
            elif size == 'grand':
                return self.prix_unitaire_grand
        elif purchase_type == 'paquet':
            if size == 'petit':
                return self.prix_paquet_petit
            elif size == 'moyen':
                return self.prix_paquet_moyen
            elif size == 'grand':
                return self.prix_paquet_grand
        elif purchase_type == 'carton':
            if size == 'petit':
                return self.prix_carton_petit
            elif size == 'moyen':
                return self.prix_carton_moyen
            elif size == 'grand':
                return self.prix_carton_grand
        return None
