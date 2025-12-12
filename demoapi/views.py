from django.shortcuts import render
from .models import *
from .serializers import *
from rest_framework.decorators import api_view
from rest_framework.response import Response
from  rest_framework import status
# Create your views here.

@api_view(['GET','POST'])
def EmployeeView(request):
    if request.method=='GET':
        emp=Employee.objects.all()
        obserializer= EmployeeSerializer(emp,many=True)
        return Response(obserializer.data)
    elif request.method=='POST':
        serializer=EmployeeSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)





