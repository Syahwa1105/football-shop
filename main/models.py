from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)          # Nama kue
    price = models.IntegerField()                   # Harga
    description = models.TextField()                # Deskripsi
    thumbnail = models.URLField()                   # Gambar kue
    category = models.CharField(max_length=50)      # Kategori/jenis kue
    is_featured = models.BooleanField(default=False)
    flavor = models.CharField(max_length=50, default="Original")  # rasa kue
    stock = models.IntegerField(default=0)                       # stok kue

    def __str__(self):
        return self.name
