from django.shortcuts import render
from django.views import View


class HomeView(View):
    def get(self, request):
        header_text = "Together, we empower, transform, and inspire Africa's future."
        page_location = "Home"
        context = {
            "page_location": page_location,
            "header_text": header_text
        }
        return render(request, "home/index.html", context)