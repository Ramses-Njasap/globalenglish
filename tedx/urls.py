from django.urls import path
from tedx.views import TedxView, TedxDetailView

app_name="tedx"
urlpatterns = [
    path("", TedxView.as_view(), name="index"),
    path("detail/<int:pk>/", TedxDetailView.as_view(), name="detail"),
]