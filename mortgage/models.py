from django.db import models


class MortgageOption(models.Model):
    title = models.CharField(max_length=200)
    short_description = models.CharField(max_length=300)
    detailed_information = models.TextField()
    display_order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title
