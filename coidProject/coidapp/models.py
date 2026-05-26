from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Cow(models.Model):
  userId = models.ForeignKey(User,on_delete=models.CASCADE)
  cowImg = models.ImageField(upload_to='')
  
  def __str__(self):
    return self.userId
  