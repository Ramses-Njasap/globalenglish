from django.shortcuts import render
from django.views import View
from django.templatetags.static import static

from django.db.models import Q, Case, When, IntegerField

from .models import Tedx, TedxCategory, TedxCategoryTopic

from home.models import PaymentInfo


class TedxView(View):

    def get_by_category_name(self, category_name: str):
        try:
            tedx_category = TedxCategory.objects.get(name=category_name)
        except TedxCategory.DoesNotExist:
            tedx_category = None
        if tedx_category:
            tedxs = Tedx.objects.filter(category=tedx_category)
        else:
            tedxs = []
        
        return tedxs
    
    def search_tedx(self, query: str):
        tedxs = Tedx.objects.filter(
            Q(title__icontains=query) |
            Q(category__name__icontains=query) |
            Q(content__icontains=query) |
            Q(tags__icontains=query) |
            Q(topics__name__icontains=query)  # Allow searching by topics
        ).annotate(
            relevance=Case(
                When(tags__icontains=query, then=1),  # Give priority to TEDx with matching tags
                default=0,
                output_field=IntegerField(),
            )
        ).order_by("-relevance", "-upload_date")  # Order by relevance first, then by newest

        return tedxs
    
    def get(self, request):
        header_text = "Together, we empower, transform, and inspire Africa's future."
        page_location = "Tedx"
        header_image_url = static("images/tedx/header.jpg")

        payments = PaymentInfo.objects.all()

        category_query = request.GET.get('category', None)
        query = request.GET.get('query', None)

        if category_query and query:
            # When both category and query are present, filter blogs by both
            tedxs_in_category = self.get_by_category_name(category_query)
            tedxs_matching_query = self.search_tedx(query)
            
            # Combine the results by intersecting the querysets
            tedxs = tedxs_in_category.filter(id__in=tedxs_matching_query.values('id'))
        elif category_query:
            # Only filter by category if only category is provided
            tedxs = self.get_by_category_name(category_query)
        elif query:
            # Only filter by search query if only query is provided
            tedxs = self.search_tedx(query)
        else:
            # Default case: no filters, return all blogs
            tedxs = Tedx.objects.all().order_by('?')
        
        tedx_categories = TedxCategory.objects.order_by("?")[:5]

        context = {
            "page_location": page_location,
            "header_text": header_text,
            "header_image_url": header_image_url,

            "tedxs": tedxs,
            "tedx_categories": tedx_categories,
            "payments": payments,
        }
        return render(request, "tedx/index.html", context)


class TedxDetailView(View):

    def get_by_id(self, pk: int):
        
        try:
            tedx_detail = Tedx.objects.get(pk=pk)
        except Tedx.DoesNotExist:
            tedx_detail = None

        return tedx_detail
    
    def get(self, request, pk):

        tedx_detail = self.get_by_id(pk=pk)

        payments = PaymentInfo.objects.all()

        header_text = tedx_detail.title if tedx_detail else "Rights of a child in education"
        page_location = "Tedx | Detail"
        header_image_url = tedx_detail.image.url if tedx_detail else static("images/tedx/header.jpg")

        tedxs = Tedx.objects.order_by('?')[:10]

        tedx_categories = TedxCategory.objects.order_by("?")[:5]

        context = {
            "page_location": page_location,
            "header_text": header_text,
            "header_image_url": header_image_url,

            "tedx_detail": tedx_detail,
            "tedxs": tedxs,
            "tedx_categories": tedx_categories,
            "payments": payments,
        }
        return render(request, "tedx/detail.html", context)