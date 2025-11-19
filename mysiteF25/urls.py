from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView


urlpatterns = [
    path('admin/', admin.site.urls),
    path('books/', include(('books.urls', 'books'), namespace='books')),
    # redirect root URL `/` to the books home page
    path('', RedirectView.as_view(pattern_name='books:index', permanent=False)),
]
