from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='products/')
    price = models.FloatField()
    description = models.TextField()

    def __str__(self):
        return self.title