from django.contrib import admin
from django.utils.html import format_html
from tinymce.widgets import TinyMCE
from django.db import models

from .models import Tutor, CourseCategory, Course


@admin.register(Tutor)
class TutorAdmin(admin.ModelAdmin):
    list_display = ("name", "expertise", "preview_image")
    search_fields = ("name", "expertise")
    
    def preview_image(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="50" height="50" style="border-radius:50%;" />', obj.image.url)
        return "No Image"
    preview_image.short_description = "Profile Image"


@admin.register(CourseCategory)
class CourseCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "preview_svg")
    search_fields = ("name",)
    
    def preview_svg(self, obj):
        if obj.svg:
            return format_html('<img src="{}" width="50" height="50" />', obj.svg.url)
        return "No SVG"
    preview_svg.short_description = "SVG Icon"


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "tutor", "category", "upload_date", "start_date", "is_published")
    search_fields = ("title", "tutor__name", "category__name")
    list_filter = ("category", "tutor", "start_date")
    readonly_fields = ("upload_date",)

    formfield_overrides = {
        models.TextField: {"widget": TinyMCE(attrs={"cols": 80, "rows": 20})},
    }
    
    def is_published(self, obj):
        return format_html(
            '<span style="color:{};">{}</span>',
            "green" if obj.upload_date else "red",
            "Published" if obj.upload_date else "Draft",
        )
    is_published.description = "Status"


