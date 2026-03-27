from django.db import models
class Institution(models.Model):
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=50)

    def __str__(self):
        return self.username


class StudentRegistration(models.Model):

    region = models.CharField(max_length=100)
    centre = models.CharField(max_length=100)
    exam = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15)
    email = models.EmailField()
    state = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Question(models.Model):
    question = models.CharField(max_length=500)
    option1 = models.CharField(max_length=200)
    option2 = models.CharField(max_length=200)
    option3 = models.CharField(max_length=200)
    option4 = models.CharField(max_length=200)
    answer = models.CharField(max_length=200)

    def __str__(self):
        return self.question


class Result(models.Model):
    student = models.ForeignKey(StudentRegistration,
                            on_delete=models.CASCADE,
                            null=True,
                            blank=True)
    score = models.IntegerField()