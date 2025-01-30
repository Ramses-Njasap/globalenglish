from django.shortcuts import render, redirect
from django.views import View
from django.templatetags.static import static
from django.contrib import messages
from django.urls import reverse

from home.models import PaymentInfo

from .models import JoinRequest


class AboutView(View):

    def get(self, request):

        header_text = "Together, we empower, transform, and inspire Africa's future."
        page_location = "Home"
        header_image_url = static("images/about/header.jpg")

        payments = PaymentInfo.objects.all()

        context = {
            "header_text": header_text,
            "page_location": page_location,
            "header_image_url": header_image_url,
            "payments": payments,
        }
        return render(request, "about/index.html", context)
    
    def post(self, request):

        name = request.POST.get("name")
        contact = request.POST.get("contact")
        reason = request.POST.get("reason")
        message = request.POST.get("message")

        url = reverse('about:index') + "#join-us"

        if not name or not reason or not message:
            messages.error(request, "All fields are required.")
            return redirect(url)

        try:
            JoinRequest.objects.create(name=name, contact=contact,
                                       reason=reason, message=message)
        except Exception as e:
            messages.error(request, f"{e}")

            return redirect(url)
    
        return redirect(url)
