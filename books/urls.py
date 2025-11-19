from django.urls import path
from . import views

app_name = 'books'

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('findbooks/', views.findbooks, name='findbooks'),
    path('feedback/', views.getFeedback, name='feedback1'),
    path('place_order/', views.place_order, name='place_order'),
    path('review/', views.review, name='review'),
    path('<int:book_id>/', views.detail, name='detail'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('book/<int:book_id>/reviews/', views.chk_reviews, name='chk_reviews'),

]
