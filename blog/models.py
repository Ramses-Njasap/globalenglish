from django.db import models
from django.utils.timezone import now
from cloudinary.models import CloudinaryField
from tinymce.models import HTMLField


class BlogCategory(models.Model):
    name = models.CharField(max_length=150, unique=True, help_text="Category name")
    svg = CloudinaryField('image', blank=True, help_text="SVG icon for category")
    description = models.CharField(max_length=200, null=False, blank=False)
    visits = models.IntegerField(default=0)

    def __str__(self):
        return self.name


class Blog(models.Model):
    title = models.CharField(max_length=255, help_text="Title of the blog")
    category = models.ForeignKey(
        BlogCategory, on_delete=models.CASCADE, related_name="blogs"
    )
    image = CloudinaryField("image", help_text="Cover image for the blog")
    description = models.CharField(
        max_length=300, null=False, blank=False, default="No description added"
    )
    content = HTMLField(help_text="Main content of the blog")
    tags = models.CharField(max_length=500, null=True, help_text="Tags separated by commas")
    is_active = models.BooleanField(default=False, help_text="Is the blog published?")
    is_highlight = models.BooleanField(
        default=False, help_text="Is this blog a highlight?"
    )
    created_at = models.DateTimeField(auto_now_add=True, help_text="Blog creation timestamp")

    def __str__(self):
        return self.title
