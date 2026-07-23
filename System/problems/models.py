from django.db import models


class Problem(models.Model):

    DIFFICULTY_CHOICES = (

        ('Easy', 'Easy'),

        ('Medium', 'Medium'),

        ('Hard', 'Hard'),

    )

    title = models.CharField(
        max_length=200
    )

    description = models.TextField()

    difficulty = models.CharField(

        max_length=20,

        choices=DIFFICULTY_CHOICES,

        default='Easy'

    )

    acceptance = models.FloatField(
        default=0
    )

    solved_count = models.IntegerField(
        default=0
    )

    testcase_input = models.TextField()

    expected_output = models.TextField()

    hidden_input = models.TextField(

        blank=True,

        null=True

    )

    hidden_output = models.TextField(

        blank=True,

        null=True

    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.title