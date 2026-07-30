from django.db import models
from listings.choices import position_choices   #import position_choices  from choices.py 

# set staff table

class Staff(models.Model):
    name = models.CharField(max_length=200)
    portrait = models.ImageField(upload_to='photos/%Y/%m/%d/')
    phone = models.CharField(max_length=20)
    email = models.CharField(max_length=50)
    position = models.CharField(max_length=100 , choices=position_choices.items(),default='')  #set list using position_choices from choices.py 
    hire_date = models.DateTimeField(auto_now_add=True)

    def __stu__(self):
        return self.name
