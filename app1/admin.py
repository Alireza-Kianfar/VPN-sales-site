from django.contrib import admin
from .models import plan, ContactThread, ContactMessage


@admin.register(plan)
class PlanAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "price", "old_price", "currency", "duration_months", "devices", "situation", "is_featured")
    list_filter = ("situation", "is_featured", "support_level")
    list_editable = ("price", "situation", "is_featured")
    search_fields = ("title", "description")
    prepopulated_fields = {"slug": ("title",)}
    fieldsets = (
        (None, {"fields": ("title", "slug", "description", "image")}),
        ("Pricing", {"fields": ("price", "old_price", "currency", "duration_months")}),
        ("Specs", {"fields": ("devices", "bandwidth_gb", "support_level", "situation", "is_featured")}),
    )


class ContactMessageInline(admin.TabularInline):
    model = ContactMessage
    extra = 0
    fields = ("sender", "message", "is_read", "created_at")
    readonly_fields = ("created_at",)


@admin.register(ContactThread)
class ContactThreadAdmin(admin.ModelAdmin):
    list_display = ("id", "subject", "email", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("subject", "email", "name")
    inlines = [ContactMessageInline]

