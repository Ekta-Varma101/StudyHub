from django.db import models
from semester.models import Sem

# Create your models here.
class Subjects(models.Model):
    sem_id=models.ForeignKey(
        Sem,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )
    sub_id=models.AutoField(primary_key=True)
    sub_code=models.CharField()
    sub_name=models.CharField()
    sub_type=models.CharField()
    sub_nature=models.CharField()
    credit=models.IntegerField()
    prog=models.IntegerField()
    desc=models.CharField()

    def __str__(self):
            return self.sub_name
    

