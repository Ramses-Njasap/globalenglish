from django.urls import path
from blog.views import BlogView, BlogDetailView

app_name="blog"
urlpatterns = [
    path("", BlogView.as_view(), name="index"),
    path("detail/<int:pk>/", BlogDetailView.as_view(), name="detail"),
]