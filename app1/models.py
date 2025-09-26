from django.db import models
import uuid

# Create your models here.

class plan(models.Model):
    title = models.CharField(max_length=100)
    price = models.FloatField(max_length=100)
    situation = models.BooleanField(default=False)
    description = models.TextField(blank=True)
    old_price = models.FloatField(null=True, blank=True)
    currency = models.CharField(max_length=8, default="$")
    duration_months = models.PositiveIntegerField(default=1)
    devices = models.PositiveIntegerField(default=1)
    bandwidth_gb = models.PositiveIntegerField(null=True, blank=True)
    SUPPORT_CHOICES = (
        ("basic", "Basic"),
        ("priority", "Priority"),
        ("dedicated", "Dedicated"),
    )
    support_level = models.CharField(max_length=16, choices=SUPPORT_CHOICES, default="basic")
    is_featured = models.BooleanField(default=False)
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    image = models.ImageField(
        null=True,
        blank=True,
        upload_to='course_image',
        help_text="Upload a course cover image (JPG, PNG, GIF)"
    )

    class Meta:
        verbose_name = "Plan"
        verbose_name_plural = "Plan"
        ordering = ['-id']

    def __str__(self):
        return self.title


class ContactThread(models.Model):
    STATUS_CHOICES = (
        ("open", "Open"),
        ("closed", "Closed"),
    )

    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    token = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="open")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Contact Thread"
        verbose_name_plural = "Contact Threads"

    def __str__(self):
        return f"{self.subject} ({self.email})"


class ContactMessage(models.Model):
    SENDER_CHOICES = (
        ("user", "User"),
        ("admin", "Admin"),
    )

    thread = models.ForeignKey(ContactThread, related_name="messages", on_delete=models.CASCADE)
    sender = models.CharField(max_length=10, choices=SENDER_CHOICES)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"

    def __str__(self):
        return f"{self.sender}: {self.message[:30]}"