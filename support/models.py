from django.db import models

# User ka data save karne ke liye table bana rahe hain
class SupportUser(models.Model):
    first_name = models.CharField(max_length=100) # for storing name
    last_name = models.CharField(max_length=100)
    email = models.EmailField()                  # for storing email
    phone = models.CharField(max_length=15)       # for storing phone number

    def __str__(self):
        return f"{self.first_name} {self.last_name}"