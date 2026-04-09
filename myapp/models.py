from django.db import models


# Create your models here.

class tbl1_user(models.Model):
    name=models.CharField(max_length=100,null=True, blank=True)
    age = models.CharField(max_length=100, null=True, blank=True)
    mobile = models.CharField(max_length=15, null=True, blank=True)
    department=models.CharField(max_length=100,null=True, blank=True)
    

    def __str__(self):
        return self.name
    