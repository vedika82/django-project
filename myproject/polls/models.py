from django.db import models

#Each field is represented by an instance of a Field class – e.g.,
# CharField for character fields and DateTimeField for datetimes.
# This tells Django what type of data each field holds.


class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField("date published")


class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)