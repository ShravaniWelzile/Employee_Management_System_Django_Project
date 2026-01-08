from django.db import models

# Create your models here.


class empinfo(models.Model):
    eid = models.IntegerField()
    empname = models.CharField(max_length=50)
    email = models.EmailField()
    phone = models.BigIntegerField()
    designation = models.CharField(max_length=50)
    date_of_joining = models.DateField()
    password = models.CharField(max_length=50)
    salary = models.IntegerField()
    dept = models.CharField(max_length=50)

    class Meta:
        db_table = 'empinfo'

