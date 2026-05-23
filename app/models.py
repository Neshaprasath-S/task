from django.db import models
from django.contrib.auth.models import User
# Create your models here.



class student(models.Model):
    student_id=models.OneToOneField(User , on_delete=models.CASCADE)
    student_RollNO = models.CharField( max_length=100 ,primary_key= True)
    student_name = models.CharField(max_length=100)
    
    def __str__(self):
        return self.student_name
    
class subject(models.Model):
    subject_name = models.CharField(max_length=100)
    student_id = models.ForeignKey(student , on_delete= models.CASCADE)

    def __str__(self):
        return self.subject_name
    
class Mark(models.Model):
    student_id = models.ForeignKey (student , on_delete=models.CASCADE)
    subject_name= models.ForeignKey(subject , on_delete=models.CASCADE)
    subject_mark=models.IntegerField()


