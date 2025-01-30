from django.contrib import admin
from django.db import models
from tinymce.widgets import TinyMCE
from .models import BlogCategory, Blog


@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)
    ordering = ("name",)


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "category", "is_active", "is_highlight", "created_at")
    list_filter = ("is_active", "is_highlight", "category")
    search_fields = ("title", "category__name", "tags")
    ordering = ("-created_at",)
    readonly_fields = ("created_at",)
    
    # Use TinyMCE for content field
    formfield_overrides = {
        models.TextField: {"widget": TinyMCE(attrs={"cols": 80, "rows": 20})},
    }

    fieldsets = (
        ("Basic Information", {
            "fields": ("title", "category", "image", "description", "content", "tags")
        }),
        ("Status", {
            "fields": ("is_active", "is_highlight"),
        }),
        ("Metadata", {
            "fields": ("created_at",),
        }),
    )
