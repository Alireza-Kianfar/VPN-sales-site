from django.db import models


class Ticket(models.Model):
    PRIORITY_CHOICES = [
        ("low", "Low"),
        ("medium", "Medium"),
        ("high", "High"),
    ]

    title = models.CharField(
        max_length=300,
        verbose_name="Title"
    )
    description = models.TextField(
        verbose_name="Description"
    )
    priority = models.CharField(
        max_length=10,
        choices=PRIORITY_CHOICES,
        default="low",
        verbose_name="Priority"
    )
    situation = models.BooleanField(
        default=False,
        verbose_name="Is Resolved?"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Created At"
    )
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Updated At"
    )

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Ticket"
        verbose_name_plural = "Tickets"

    def __str__(self):
        return f"{self.title} ({self.get_priority_display()})"