from django.shortcuts import render
from django.views import View


class CourseView(View):
    def get(self, request):
        header_text = "Together, we empower, transform, and inspire Africa's future."
        page_location = "Course"
        context = {
            "page_location": page_location,
            "header_text": header_text
        }
        return render(request, "course/index.html", context)


class CourseDetailView(View):
    def get(self, request, pk):
        header_text = "Rights of a child in education"
        page_location = "Course | Detail"
        context = {
            "page_location": page_location,
            "header_text": header_text
        }
        return render(request, "tedx/detail.html", context)