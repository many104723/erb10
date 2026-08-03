from django.db import models
from chefs.models import Chef
from .choices import category_choices, district_choices
from datetime import time
from taggit.managers import TaggableManager

class Menu(models.Model):
    food = models.CharField(max_length=200)

    def __str__(self):
        return self.food

class Listing(models.Model):
    chef = models.ForeignKey(Chef, on_delete=models.DO_NOTHING)
    title=models.CharField(max_length=200)
    address=models.CharField(max_length=200)
    district=models.CharField(max_length=50 , choices=district_choices.items(),default='')
    cuisine_choices=models.CharField(max_length=50 , choices=category_choices.items(),default='')     # cuisine_choices
    description=models.TextField(blank=True)
    specialty=models.ManyToManyField(Menu,blank=True)                     # many to many relationship with menu
    room_type=TaggableManager(verbose_name="Rooms",blank=True)
    has_wifi=models.BooleanField(default=True)          # has_wifi
    has_delivery=models.BooleanField(default=True)      # has_delivery
    rating=models.FloatField(default = 0.0)             # add default value
    opening_hours=models.TimeField()                    # opening_hours
    closings_hours=models.TimeField(default=None,blank=True,null=True) 
    price=models.IntegerField()
    promo_badge_text = models.CharField(max_length=100, blank=True, null=True)
    accepts_reservations = models.BooleanField(default=False)
    ambiance_note = models.CharField(max_length=100, blank=True)
    contact_number = models.CharField(max_length=20, blank=True) 
    photo_main=models.ImageField(upload_to='photos/%Y/%m/%d/')
    photo_1 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank=True)
    photo_2 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank=True)
    photo_3 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank=True)
    photo_4 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank=True)
    photo_5 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank=True)
    photo_6 = models.ImageField(upload_to='photos/%Y/%m/%d/', blank=True)
    is_published = models.BooleanField(default=True)
    list_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering= ['-list_date']
        indexes = [models.Index(fields=['list_date'])]

    def __str__(self):
        return self.title

    def tag_list(self):
        return ', '.join([tag.name for tag in self.room_type.all()])