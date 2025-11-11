from django.contrib import admin
from django.urls import path,include
# from .views import home,signup
from store import views

urlpatterns = [
    
    path('',views.home,name='homepage'),
    path('signup',views.Signup.as_view(),name='signup'),
    path('login',views.Login.as_view(),name='login'),
    path('product-detail/<int:pk>',views.productdetail,name='product-detail'),
    path('logout',views.logout,name='logout'),
    path('add_to_card',views.add_to_card,name='add_to_card'),
    path('show_card',views.show_card,name='show_card'),
    path('plus_card',views.puls_card, name='plus_card'),
    path('minus_card/',views.minus_card, name='minus_card'),
    path('delete_card/', views.delete_card, name='delete_card'),

]