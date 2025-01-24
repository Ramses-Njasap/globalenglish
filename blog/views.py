from django.shortcuts import render
from django.views import View


class BlogView(View):
    def get(self, request):
        header_text = "Together, we empower, transform, and inspire Africa's future."
        page_location = "Blog"
        context = {
            "page_location": page_location,
            "header_text": header_text
        }
        return render(request, "blog/index.html", context)


class BlogDetailView(View):
    def get(self, request, pk):
        header_text = "Rights of a child in education"
        page_location = "Blog | Detail"
        context = {
            "page_location": page_location,
            "header_text": header_text
        }
        return render(request, "blog/detail.html", context)