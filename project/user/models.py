from django.db import models

# Create your models here.
class user(models.Model):
    user_name=models.CharField(max_length=200,null=True)
    product_name=models.CharField(max_length=200,null=True)
    quantity=models.IntegerField(default=0)
    address=models.CharField(max_length=200,null=True)
    queries=models.CharField(max_length=200,null=True)


                                  

