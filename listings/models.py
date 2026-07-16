from django.db import models


class Listing(models.Model):
    chef = models.ForeignKey(CHEF , on_delete=models.DO_NOTHING)
    title = models.CharField(max_length=200)
    address=models.CharField(max_length=50)
    district = models.CharField(max_length=50)
    choices = models.CharField(max_length=50)
    description = models.TextField(blank=True)
    service = models.IntegerField()
    room_type = models.CharField(max_length=50)