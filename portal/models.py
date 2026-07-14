from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.CharField(max_length=100)
    email = models.EmailField()

    def __str__(self):
        """_summary_

        Returns:
            _type_: _description_
        """
        return self.name