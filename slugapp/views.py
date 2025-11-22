from django.shortcuts import render, get_object_or_404
from django.template.context_processors import request
from drf_yasg.utils import swagger_auto_schema
from rest_framework.status import HTTP_200_OK, HTTP_201_CREATED
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import *
from .serializers import *


class EmployeesListCreateView(APIView):
    def get(self, request):
        employees = Employees.objects.all()
        serializer = EmployeesSerializer(employees, many=True)
        return Response(data=serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(request_body=EmployeesSerializer)
    def post(self, request):
        serializer = EmployeesSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data, status=status.HTTP_201_CREATED)


class EmployeesDetailViews(APIView):
    def get(self, request, slug):
        employees = get_object_or_404(Employees, slug=slug)
        serializer = EmployeesSerializer(employees)
        return Response(data=serializer.data, status=status.HTTP_200_OK)

    @swagger_auto_schema(request_body=EmployeesSerializer)
    def put(self, request, slug):
        employees = get_object_or_404(Employees, slug=slug)
        serializer = EmployeesSerializer(employees, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data, status=status.HTTP_201_CREATED)

    def delete(self, request, slug):
        employees = get_object_or_404(Employees, slug=slug)
        employees.delete()
        return Response(data={"Xabar": "deleted bo'ldi"}, status=status.HTTP_204_NO_CONTENT)

    @swagger_auto_schema(request_body=EmployeesSerializer)
    def patch(self, request, slug):
        employees = get_object_or_404(Employees, slug=slug)
        serializer = EmployeesSerializer(employees, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data, status=status.HTTP_200_OK)


# customer

class CustomersListCreateView(APIView):
    def get(self, request):
        customer = Customers.objects.all()
        serializer = CustomersSerializer(customer, many=True)
        return Response(data=serializer.data, status=HTTP_200_OK)

    @swagger_auto_schema(request_body=CustomersSerializer)
    def post(self, request):
        serializer = CustomersSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data, status=HTTP_201_CREATED)




class CustomersDetailViews(APIView):
    def get(self,request,slug):
        customer = get_object_or_404(Customers, slug=slug)
        serializer = CustomersSerializer(customer)
        return Response(data=serializer.data, status=status.HTTP_200_OK)



    @swagger_auto_schema(request_body=CustomersSerializer)
    def put(self,request, slug):
        customer = get_object_or_404(Customers, slug=slug)
        serializer = CustomersSerializer(customer, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data,status=status.HTTP_201_CREATED)





    @swagger_auto_schema(request_body=CustomersSerializer)
    def patch(self,request,slug):
        customer = get_object_or_404(Customers,slug=slug)
        serializer = CustomersSerializer(customer, data=request.data,partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data,status=HTTP_200_OK)



    def delete(self, request, slug):
        customer = get_object_or_404(Customers, slug=slug)
        customer.delete()
        return Response(data={"Xabar": "deleted bo'ldi"}, status=status.HTTP_204_NO_CONTENT)



# Orders

class OrdersListCreateView(APIView):

    def get(self,request):
        orders = Orders.objects.all()
        serializer = OrdersSerializer(orders,many=True)
        return Response(data=serializer.data,status=status.HTTP_200_OK)

    @swagger_auto_schema(request_body=OrdersSerializer)
    def post(self,request):
        serializer = OrdersSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data, status=status.HTTP_201_CREATED)



class OrdersDetailViews(APIView):
    def get(self,request,slug):
        orders = get_object_or_404(Orders,slug=slug)
        serializer = CustomersSerializer(orders)
        return Response(data=serializer.data, status=status.HTTP_200_OK)


    @swagger_auto_schema(request_body=OrdersSerializer)
    def put(self,request,slug):
        orders = get_object_or_404(Orders, slug=slug)
        serializer = OrdersSerializer(orders,data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data,status=status.HTTP_201_CREATED)





    @swagger_auto_schema(request_body=OrdersSerializer)
    def patch(self,request,slug):
        orders = get_object_or_404(Orders,slug=slug)
        serializer = OrdersSerializer(orders, data=request.data,partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data,status=status.HTTP_200_OK)



    def delete(self,request,slug):
        orders = get_object_or_404(Orders, slug=slug)
        orders.delete()
        return Response(data={"Xabar":"DEleted boldi"}, status=status.HTTP_204_NO_CONTENT )