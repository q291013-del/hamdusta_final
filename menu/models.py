from django.db import models


class Category(models.Model):
    name_uz = models.CharField(max_length=100)
    name_ru = models.CharField(max_length=100)
    name_en = models.CharField(max_length=100)
    image = models.ImageField(upload_to='categories/', blank=True, null=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'name_uz']
        verbose_name = 'Kategoriya'
        verbose_name_plural = 'Kategoriyalar'

    def __str__(self):
        return self.name_uz

    def get_name(self, lang='uz'):
        return getattr(self, f'name_{lang}', self.name_uz)


class MenuItem(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='items')
    name_uz = models.CharField(max_length=200)
    name_ru = models.CharField(max_length=200)
    name_en = models.CharField(max_length=200)
    description_uz = models.TextField(blank=True)
    description_ru = models.TextField(blank=True)
    description_en = models.TextField(blank=True)
    ingredients_uz = models.CharField(max_length=500, blank=True)
    ingredients_ru = models.CharField(max_length=500, blank=True)
    ingredients_en = models.CharField(max_length=500, blank=True)
    price = models.DecimalField(max_digits=12, decimal_places=0)
    weight = models.CharField(max_length=50, blank=True)
    image = models.ImageField(upload_to='menu/', blank=True, null=True)
    is_available = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=5.0)
    reviews_count = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name_uz']
        verbose_name = 'Taom'
        verbose_name_plural = 'Taomlar'

    def __str__(self):
        return self.name_uz

    def get_name(self, lang='uz'):
        return getattr(self, f'name_{lang}', self.name_uz)

    def get_description(self, lang='uz'):
        return getattr(self, f'description_{lang}', self.description_uz)

    def get_ingredients(self, lang='uz'):
        return getattr(self, f'ingredients_{lang}', self.ingredients_uz)

    @property
    def price_formatted(self):
        return f"{int(self.price):,}".replace(',', ' ')
