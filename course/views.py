from django.shortcuts import render
from django.views import View
from django.templatetags.static import static

from django.db.models import Q, Case, When, IntegerField

from .models import CourseCategory, Course

from home.models import PaymentInfo


class CourseView(View):

    def get_by_category_name(self, category_name: str):

        try:
            course_category = CourseCategory.objects.get(name=category_name)
        except CourseCategory.DoesNotExist:
            course_category = None
        if course_category:
            courses = Course.objects.filter(category=course_category)
        else:
            courses = []
        
        return courses
    
    def search_courses(self, query: str):
        """Search courses based on title, category, tutor name, and description."""
        
        courses = Course.objects.select_related("category", "tutor").filter(
            Q(title__icontains=query) |
            Q(category__name__icontains=query) |
            Q(tutor__name__icontains=query) |  # Allow searching by tutor name
            Q(description__icontains=query)
        ).annotate(
            relevance=Case(
                When(title__icontains=query, then=3),  # Highest priority
                When(tutor__name__icontains=query, then=2),
                When(category__name__icontains=query, then=2),
                When(description__icontains=query, then=1),
                default=0,
                output_field=IntegerField(),
            )
        ).order_by("-relevance", "-upload_date")  # Order by relevance first, then newest courses

        return courses

    def get(self, request):
        header_text = "Empowering Through Practical Teachings."
        page_location = "Course"
        header_image_url = static("images/course/header.jpg")

        payments = PaymentInfo.objects.all()

        category_query = request.GET.get('category', None)
        query = request.GET.get('query', None)

        if category_query and query:
            # When both category and query are present, filter courses by both
            courses_in_category = self.get_by_category_name(category_query)
            courses_matching_query = self.search_courses(query)
            
            # Combine the results by intersecting the querysets
            courses = courses_in_category.filter(id__in=courses_matching_query.values('id'))
        elif category_query:
            # Only filter by category if only category is provided
            courses = self.get_by_category_name(category_query)
        elif query:
            # Only filter by search query if only query is provided
            courses = self.search_courses(query)
        else:
            # Default case: no filters, return all blogs
            courses = Course.objects.all().order_by('?')

        course_categories = CourseCategory.objects.order_by("?")[:7]

        context = {
            "page_location": page_location,
            "header_text": header_text,
            "header_image_url": header_image_url,

            "courses": courses,
            "course_categories": course_categories,
            "payments": payments,
        }
        return render(request, "course/index.html", context)


class CourseDetailView(View):

    def get_by_pk(self, pk: int):

        try:
            course_detail = Course.objects.get(pk=pk)
        except Course.DoesNotExist:
            course_detail = None
        
        return course_detail
    
    def get(self, request, pk):

        course_detail = self.get_by_pk(pk=pk)

        payments = PaymentInfo.objects.all()

        header_text = "Rights of a child in education"
        page_location = "Course | Detail"
        header_image_url = course_detail.image.url if course_detail else static("images/course/header.jpg")

        course_categories = CourseCategory.objects.order_by("?")[:7]
        courses = Course.objects.order_by("?")[:10]

        context = {
            "page_location": page_location,
            "header_text": header_text,
            "header_image_url": header_image_url,

            "course_detail": course_detail,
            "course_categories": course_categories,
            "courses": courses,
            "payments": payments,
        }
        return render(request, "course/detail.html", context)