from django.urls import path
from .views import *



urlpatterns = [
    path('employees/',EmployeesListCreateView.as_view()),
    path('employees/<slug:slug>/', EmployeesDetailViews.as_view()),

    path('customer/',CustomersListCreateView.as_view()),
    path('customer/<slug:slug>/', CustomersDetailViews.as_view()),

    path('orders/',OrdersListCreateView.as_view()),
    path('orders/<slug:slug>/',OrdersDetailViews.as_view()),
]
