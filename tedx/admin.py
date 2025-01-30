from django.contrib import admin
from .models import TedxCategoryTopic, TedxCategory, Tedx, FutureTalksCount

@admin.register(TedxCategoryTopic)
class TedxCategoryTopicAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)

@admin.register(TedxCategory)
class TedCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "get_topics_count")
    search_fields = ("name",)
    filter_horizontal = ("topics",)

    def get_topics_count(self, obj):
        return obj.topics.count()
    get_topics_count.short_description = "Number of Topics"

@admin.register(Tedx)
class TedxAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "topics", "duration", "upload_date")
    search_fields = ("title", "category__name", "topics__name")
    list_filter = ("category", "topics", "upload_date")
    readonly_fields = ("upload_date",)
    fieldsets = (
        ("General Information", {
            "fields": ("title", "category", "topics", "video_url", "image", "duration")
        }),
        ("Content", {
            "fields": ("description", "content")
        }),
        ("Metadata", {
            "fields": ("upload_date",)
        }),
    )


admin.site.register(FutureTalksCount)
