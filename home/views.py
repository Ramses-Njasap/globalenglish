from django.shortcuts import render, redirect
from django.views import View
from django.templatetags.static import static
from django.db.models import Q
from django.contrib import messages
from django.urls import reverse

from blog.models import BlogCategory, Blog
from course.models import CourseCategory
from tedx.models import TedxCategory, Tedx, FutureTalksCount

from .models import PaymentInfo, Message

from random import choice

class HomeView(View):
    def get(self, request):
        header_text = "Together, we empower, transform, and inspire Africa's future."
        page_location = "Home"
        header_image_url = static("images/home/header.jpg")

        payments = PaymentInfo.objects.all()

        tedx_count = Tedx.counter

        future_tedx_count = FutureTalksCount.formatted_counter

        featured_tedx = Tedx.objects.filter(is_presentation=True).filter(~Q(video_url=None), ~Q(video_url="")).last()

        # Database queries
        blog_category = BlogCategory.objects.order_by("-visits")
        if blog_category:
            blog_category = blog_category.first()
        else:
            blog_category = None
        
        course_category = CourseCategory.objects.order_by("-visits")
        if course_category:
            course_category = course_category.first()
        else:
            course_category = None

        tedx_category = TedxCategory.objects.order_by("-visits")
        if tedx_category:
            tedx_category = tedx_category.first()
        else:
            tedx_category = None
        
        highlighted_blogs = Blog.objects.filter(is_highlight=True)
        highlighted_blog = choice(highlighted_blogs) if highlighted_blogs.exists() else None

        blogs = Blog.objects.order_by('?')[:2]

        context = {
            "page_location": page_location,
            "header_text": header_text,
            "header_image_url": header_image_url,

            "blog_category": blog_category,
            "course_category": course_category,
            "tedx_category": tedx_category,

            "highlighted_blog": highlighted_blog,
            "blogs": blogs,

            "payments": payments,

            "tedx_count": tedx_count,

            "future_tedx_count": future_tedx_count,

            "featured_tedx": featured_tedx,
        }
        return render(request, "home/index.html", context)
    
    def post(self, request):

        name = request.POST.get("name")
        contact = request.POST.get("contact")
        message = request.POST.get("message")

        url = reverse('home:index') + "#contact-us"

        if not name or not message:
            messages.error(request, "All fields are required.")
            return redirect(url)

        try:
            Message.objects.create(name=name, contact=contact, message=message)
        except Exception as e:
            messages.error(request, f"{e}")

            return redirect(url)
    
        return redirect(url)
