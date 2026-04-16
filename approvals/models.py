from django.db import models

class CreditApplication(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    income = models.FloatField()
    credit_score = models.IntegerField()
    loan_amount = models.FloatField()

    status = models.CharField(max_length=20, default="Pending")

    def save(self, *args, **kwargs):
        # Simple approval logic
        if self.credit_score > 700 and self.income > 30000:
            self.status = "Approved"
        else:
            self.status = "Rejected"
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name