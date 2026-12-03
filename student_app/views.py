from django.shortcuts import render,get_object_or_404
from django.contrib.auth.models import User
from student_app.serializers import RegisterSerializer,StudentSerializer
from student_app.models import StudentDb
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated


# Create your views here.


class RegisterView(APIView):
    def post(self,request):
        serializer_instance = RegisterSerializer(data=request.data)
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(data={
                "message":"User created successfully",
                "User Details":serializer_instance.data
            })

        else:
            return Response(data=serializer_instance.errors)


class StudentListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self,request):
        students = StudentDb.objects.filter(user=request.user)
        serializer_instance = StudentSerializer(students,many=True)
        return Response(data=serializer_instance.data)

    def post(self,request):
        serializer_instance = StudentSerializer(data=request.data)
        if serializer_instance.is_valid():
            serializer_instance.save(user=request.user)
            return Response(data={
                "message":"Student created successfully",
                "Student Details":serializer_instance.data
            })

        else:
            return Response(data=serializer_instance.errors)


class StudentRetrieveUpdateDeleteView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self,request,id):

        return get_object_or_404(StudentDb,id=id,user=request.user)
    
    def get(self,request,id):
        student = self.get_object(request,id)
        serializer_instance = StudentSerializer(student)
        return Response(data=serializer_instance.data)

    def put(self,request,id):
        student = self.get_object(request,id)
        serializer_instance = StudentSerializer(data=request.data)

        if serializer_instance.is_valid():
            serializer_instance.save(user=request.user)
            return Response(serializer_instance.data)

        return Response(serializer_instance.errors)

   
    def delete(self,request,id):
        student = self.get_object(request,id)
        student.delete()
        return Response(data={
        "message":"Student deleted successfully"
    })