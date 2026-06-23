from django.urls import path
from . import views

urlpatterns = [

    path('',views.home,name='home'),

    path('doctors/',views.doctors,name='doctors'),

    path('appointments/',views.appointment,name='appointments'),

    path('contact/',views.contact,name='contact'),

    path('add/', views.add_appointment, name='add'),

    path('view/', views.view_appointments, name='view'),

    path('update/<int:id>/', views.update_appointment, name='update'),

    path('delete/<int:id>/', views.delete_appointment, name='delete'),

    path('search/', views.search, name='search'),
]