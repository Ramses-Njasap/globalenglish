from django.shortcuts import render
from django.views import View
from django.templatetags.static import static

from django.db.models import Q, Case, When, IntegerField

from .models import Blog, BlogCategory

from home.models import PaymentInfo


class BlogView(View):

    def get_by_category_name(self, category_name: str):
        try:
            blog_category = BlogCategory.objects.get(name=category_name)
        except BlogCategory.DoesNotExist:
            blog_category = None
        if blog_category:
            blogs = Blog.objects.filter(category=blog_category)
        else:
            blogs = []
        
        return blogs
    
    def search_blogs(self, query: str):
        blogs = Blog.objects.filter(
            Q(title__icontains=query) |
            Q(category__name__icontains=query) |
            Q(content__icontains=query) |
            Q(tags__icontains=query)
        ).annotate(
            relevance=Case(
                When(tags__icontains=query, then=1),  # Blogs with matching tags get priority
                default=0,
                output_field=IntegerField(),
            )
        ).order_by("-relevance", "-created_at")  # Order by relevance first, then newest blogs

        return blogs

    def get(self, request):
        header_text = "Empowering and Educating Through Blogs"
        page_location = "Blog"
        header_image_url = static("images/blog/header.jpg")

        payments = PaymentInfo.objects.all()

        category_query = request.GET.get('category', None)
        query = request.GET.get('query', None)

        if category_query and query:
            # When both category and query are present, filter blogs by both
            blogs_in_category = self.get_by_category_name(category_query)
            blogs_matching_query = self.search_blogs(query)
            
            # Combine the results by intersecting the querysets
            blogs = blogs_in_category.filter(id__in=blogs_matching_query.values('id'))
        elif category_query:
            # Only filter by category if only category is provided
            blogs = self.get_by_category_name(category_query)
        elif query:
            # Only filter by search query if only query is provided
            blogs = self.search_blogs(query)
        else:
            # Default case: no filters, return all blogs
            blogs = Blog.objects.all().order_by('?')

        recent_blogs = Blog.objects.all().order_by('-pk')[:5]

        blog_categories = BlogCategory.objects.order_by('?')[:7]
        
        context = {
            "page_location": page_location,
            "header_text": header_text,
            "header_image_url": header_image_url,

            "blogs": blogs,
            "recent_blogs": recent_blogs,
            "blog_categories": blog_categories,
            "payments": payments,
        }
        return render(request, "blog/index.html", context)


class BlogDetailView(View):
    def get_by_pk(self, pk:int):
        
        try:
            blog_detail = Blog.objects.get(pk=pk)
        except Blog.DoesNotExist:
            blog_detail = None
        
        return blog_detail

    def get(self, request, pk):

        if pk:
            blog_detail = self.get_by_pk(pk=pk)
        else:
            blog_detail = None

        payments = PaymentInfo.objects.all()

        header_text = blog_detail.title if blog_detail else "No Blog Found!"
        header_image_url = blog_detail.image.url if blog_detail else static("images/blog/header.jpg")
        page_location = "Blog | Detail"

        recent_blogs = Blog.objects.all().order_by('-pk')[:5]

        blog_categories = BlogCategory.objects.order_by('?')[:7]

        context = {
            "page_location": page_location,
            "header_text": header_text,
            "header_image_url": header_image_url,

            "blog_detail": blog_detail,
            "recent_blogs": recent_blogs,
            "blog_categories": blog_categories,
            "payments": payments,
        }
        return render(request, "blog/detail.html", context)