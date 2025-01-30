from django.db import models
from django.utils.timezone import now
import cloudinary.models
from django.core.exceptions import ValidationError
from tinymce.models import HTMLField
import re

def validate_duration(value):
    """ Validates duration format (hh:mm:ss or mm:ss) """
    if not re.match(r'^\d{1,2}:\d{2}(:\d{2})?$', value):
        raise ValidationError(
            "Duration must be in the format hh:mm:ss or mm:ss (e.g., 01:23:45 or 12:34)."
        )

# TED Talk Category Topics
class TedxCategoryTopic(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

# TED Talk Categories
class TedxCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    topics = models.ManyToManyField(TedxCategoryTopic, blank=True)
    svg = cloudinary.models.CloudinaryField('image', blank=True, help_text="SVG icon for category")
    description = models.CharField(max_length=200, null=False, blank=False)
    visits = models.IntegerField(default=0)

    def __str__(self):
        topic_count = self.topics.count()
        return f"{self.name} | {topic_count} topic{'s' if topic_count != 1 else ''}" if topic_count else f"{self.name} | NO TOPIC"

# TED Talk Model
class Tedx(models.Model):
    title = models.CharField(max_length=150, unique=True)
    speaker = models.CharField(max_length=100, default="Global English")
    category = models.ForeignKey(TedxCategory, on_delete=models.CASCADE)
    topics = models.ForeignKey(TedxCategoryTopic, on_delete=models.CASCADE)
    is_presentation = models.BooleanField(default=False, help_text="Should it be shown on home page?")
    video_url = models.URLField(
        max_length=500, blank=False, null=False,
        help_text="URL of the TEDx video (optional)"
    )
    image = cloudinary.models.CloudinaryField(
        'image', blank=False, null=False,
        help_text="URL for the TEDx Talk cover image"
    )
    duration = models.CharField(
        max_length=20, default="18:43",
        validators=[validate_duration],
        help_text="Duration of the TED Talk (e.g., hh:mm:ss or mm:ss)"
    )
    content = HTMLField(help_text="Detailed content of the TED Talk")
    description = models.CharField(max_length=255, help_text="Short summary of the TED Talk")
    tags = models.CharField(max_length=500, help_text="Tags separated by commas", default="none, alone")
    upload_date = models.DateTimeField(default=now, help_text="Date and time when the TED Talk was uploaded")

    def __str__(self):
        return self.title
    
    @property
    def formatted_duration(self) -> str:
        """Converts duration from hh:mm:ss or mm:ss format to a readable string."""
        duration = self.duration
        parts = duration.split(":")
        
        if len(parts) == 3:  # hh:mm:ss
            hours, minutes, seconds = map(int, parts)
        elif len(parts) == 2:  # mm:ss
            hours = 0
            minutes, seconds = map(int, parts)
        else:
            return f"{int(parts[0])} secs"  # Just seconds

        if hours > 0:
            return f"{hours} hrs: {minutes} mins: {seconds} secs" if seconds else f"{hours} hrs: {minutes} mins"
        elif minutes > 0:
            return f"{minutes} mins: {seconds} secs" if seconds else f"{minutes} mins"
        else:
            return f"{seconds} secs"
    
    @classmethod
    def counter(cls):
        counter = cls.objects.count()

        if len(str(counter)) < 2:
            counter = f"00{counter}"
        elif len(str(counter)) == 2:
            counter = f"0{counter}"
        elif counter > 100:
            counter = "100+"

        return counter


class FutureTalksCount(models.Model):
    counter = models.SmallIntegerField(default=0)

    @classmethod
    def formatted_counter(cls):
        instance = cls.objects.last()  # Get the latest entry

        if instance and instance.counter is not None:
            counter = instance.counter
        else:
            counter = 0  # Default to 0 if no instance exists

        if counter < 10:
            return f"00{counter}"
        elif counter < 100:
            return f"0{counter}"
        else:
            return "100+"
