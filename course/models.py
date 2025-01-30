from django.db import models
import cloudinary.models
from tinymce.models import HTMLField


class Tutor(models.Model):
    name = models.CharField(max_length=255, help_text="Tutor's full name")
    image = cloudinary.models.CloudinaryField('image', help_text="Tutor's image")
    expertise = models.CharField(max_length=255, help_text="Tutor's area of expertise")
    
    # Social media links
    facebook_url = models.URLField(blank=True, help_text="Facebook profile URL")
    instagram_url = models.URLField(blank=True, help_text="Instagram profile URL")
    linkedin_url = models.URLField(blank=True, help_text="LinkedIn profile URL")
    twitter_url = models.URLField(blank=True, help_text="Twitter profile URL")

    def __str__(self):
        return f"{self.name} - {self.expertise}"


class CourseCategory(models.Model):
    name = models.CharField(max_length=150, unique=True, help_text="Category name")
    svg = cloudinary.models.CloudinaryField('image', blank=True, help_text="SVG icon for category")
    description = models.CharField(max_length=200, null=False, blank=False)
    visits = models.IntegerField(default=0)

    def __str__(self):
        return self.name


class Course(models.Model):
    tutor = models.ForeignKey(Tutor, on_delete=models.CASCADE, related_name="courses", help_text="Tutor teaching this course")
    category = models.ForeignKey(CourseCategory, on_delete=models.CASCADE, related_name="courses", help_text="Course category")
    title = models.CharField(max_length=100, default="Default Title", help_text="Course title")
    video_url = models.URLField(null=True, blank=True, help_text="Optional course video URL")
    image = cloudinary.models.CloudinaryField('image', null=False, blank=False, help_text="Course cover image")
    content = HTMLField(help_text="Detailed course description")
    description = models.CharField(max_length=255, help_text="Short course summary")
    upload_date = models.DateTimeField(auto_now_add=True, help_text="Upload timestamp")
    start_date = models.DateField(help_text="Course start date")

    def __str__(self):
        return f"{self.title} by {self.tutor.name}"
    

class CourseEnquiry(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    contact = models.CharField(max_length=100)
