from django.db import models

# Create your models here.
class Sem(models.Model):
    sem_id=models.AutoField(primary_key=True)
    sem_name=models.CharField(unique=True)
    desc=models.CharField(blank=True,null=True)
    created_at=models.DateField(auto_now_add=True)

    def __str__(self):
        return self.sem_name
