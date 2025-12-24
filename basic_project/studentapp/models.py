from django.db import models

class StudentInfoModel(models.Model):
    name=models.CharField(max_length=50,null=True)
    email=models.EmailField(max_length=50,null=True)
    age=models.IntegerField(max_length=20,null=True)
    course=models.CharField(max_length=50,null=True)
    address=models.TextField(max_length=50,null=True)

    def __str__(self):
        return (self.name)
    

