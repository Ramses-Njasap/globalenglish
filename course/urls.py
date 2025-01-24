from django.urls import path
from course.views import CourseView, CourseDetailView

app_name="course"
urlpatterns = [
    path("", CourseView.as_view(), name="index"),
    path("detail/<int:pk>/", CourseDetailView.as_view(), name="detail"),
]