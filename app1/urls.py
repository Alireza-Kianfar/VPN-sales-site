from django.urls import path
from . import views

urlpatterns = [
    path('', views.welcome, name='home'),
    path('plans/', views.view_plan, name='plans'),
    path('plans/detail/<int:id>/', views.plan_details, name='plan_detail'),
    path('contact/', views.contact, name='contact'),
    path('contact/thread/<uuid:token>/', views.contact_thread, name='contact_thread'),
]

