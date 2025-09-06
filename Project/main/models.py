from django.db import models
from django.utils import timezone
# Create your models here.

class Indexform(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    submitted_at = models.DateTimeField(default=timezone.localtime)

    def __str__(self):
        return 'Indexform'

class Contactform(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    message = models.TextField()
    submitted_at = models.DateTimeField(default=timezone.localtime)

    def __str__(self):
        return 'Contactform'
    
class ContactIndexform(models.Model):
    cname = models.CharField(max_length=50)
    cemail = models.EmailField()
    submitted_at = models.DateTimeField(default=timezone.localtime)

    def __str__(self):
        return 'ContactIndexform'

class Aboutindex(models.Model):
    logo = models.ImageField(upload_to='Aboutimages/')
    left_img = models.ImageField(upload_to='Aboutimages/')
    teammember1 = models.ImageField(upload_to='Aboutimages/')
    teammember2 = models.ImageField(upload_to='Aboutimages/')
    teammember3 = models.ImageField(upload_to='Aboutimages/')
    service1 = models.ImageField(upload_to='Aboutimages/')
    service2 = models.ImageField(upload_to='Aboutimages/')
    service3 = models.ImageField(upload_to='Aboutimages/')
    white_logo = models.ImageField(upload_to='Aboutimages/')

    def __str__(self):
        return 'Aboutindex'
    
class ContactIndex(models.Model):
    logo = models.ImageField(upload_to='Contactimages/')
    white_logo = models.ImageField(upload_to='Contactimages/')

    def __str__(self):
        return 'ContactIndex'
    
class Productindex(models.Model):
    logo = models.ImageField(upload_to='Productimages/')
    men1 = models.ImageField(upload_to='Productimages/')
    men2 = models.ImageField(upload_to='Productimages/')
    men3 = models.ImageField(upload_to='Productimages/')
    women1 = models.ImageField(upload_to='Productimages/')
    women2 = models.ImageField(upload_to='Productimages/')
    women3 = models.ImageField(upload_to='Productimages/')
    kid1 = models.ImageField(upload_to='Productimages/')
    kid2 = models.ImageField(upload_to='Productimages/')
    kid3 = models.ImageField(upload_to='Productimages/')
    white_logo = models.ImageField(upload_to='Productimages/')

    def __str__(self):
        return 'Productindex'
    
class ProductsingleIndex(models.Model):
    logo = models.ImageField(upload_to='Productsingleimages/')
    product1 = models.ImageField(upload_to='Productsingleimages/')
    product2 = models.ImageField(upload_to='Productsingleimages/')
    white_logo = models.ImageField(upload_to='Productsingleimages/')

    def __str__(self):
        return 'ProductsingleIndex'

class Indexindex(models.Model):
    logo = models.ImageField(upload_to='Indeximages/')
    men1 = models.ImageField(upload_to='Indeximages/')
    men2 = models.ImageField(upload_to='Indeximages/')
    men3 = models.ImageField(upload_to='Indeximages/')
    men4 = models.ImageField(upload_to='Indeximages/')
    left_img = models.ImageField(upload_to='Aboutimages/')
    right_img1 = models.ImageField(upload_to='Aboutimages/')
    right_img2 = models.ImageField(upload_to='Aboutimages/')
    right_img3 = models.ImageField(upload_to='Aboutimages/')
    right_img4 = models.ImageField(upload_to='Aboutimages/')
    women4 = models.ImageField(upload_to='Indeximages/')
    women1 = models.ImageField(upload_to='Indeximages/')
    women2 = models.ImageField(upload_to='Indeximages/')
    women3 = models.ImageField(upload_to='Indeximages/')
    kid1 = models.ImageField(upload_to='Indeximages/')
    kid2 = models.ImageField(upload_to='Indeximages/')
    kid3 = models.ImageField(upload_to='Indeximages/')
    kid4 = models.ImageField(upload_to='Indeximages/')
    instagram1 = models.ImageField(upload_to='Indeximages/')
    instagram2 = models.ImageField(upload_to='Indeximages/')
    instagram3 = models.ImageField(upload_to='Indeximages/')
    instagram4 = models.ImageField(upload_to='Indeximages/')
    instagram5 = models.ImageField(upload_to='Indeximages/')
    instagram6 = models.ImageField(upload_to='Indeximages/')
    white_logo = models.ImageField(upload_to='Indeximages/')
    explore1 = models.ImageField(upload_to='Aboutimages/')
    explore2 = models.ImageField(upload_to='Aboutimages/')

    def __str__(self):
        return 'Indexindex'