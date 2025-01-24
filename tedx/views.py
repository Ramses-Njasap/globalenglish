from django.shortcuts import render
from django.views import View


class TedxView(View):
    def get(self, request):
        header_text = "Together, we empower, transform, and inspire Africa's future."
        page_location = "Tedx"
        context = {
            "page_location": page_location,
            "header_text": header_text
        }
        return render(request, "tedx/index.html", context)


class TedxDetailView(View):
    def get(self, request, pk):
        header_text = "Rights of a child in education"
        page_location = "Tedx | Detail"
        context = {
            "page_location": page_location,
            "header_text": header_text
        }
        return render(request, "tedx/detail.html", context)