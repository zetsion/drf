# from django.shortcuts import render
# from django.http import JsonResponse
from .serializers import StudentsSerializer, EmployeesSerializer
from students.models import Students
from employees.models import Employee
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.http import Http404
from rest_framework import mixins, generics ,viewsets
from blogs.models import Blog, Comment
from blogs.serializers import BlogSerializer, CommentSerializer
from employees.filters import FiltersEmployee
from rest_framework.filters import SearchFilter, OrderingFilter

@api_view(['GET','POST'])
def studentsView(request):
    if request.method=="GET":
     students=Students.objects.all()
     serializer= StudentsSerializer(students, many=True )
     return Response(serializer.data, status=status.HTTP_200_OK)
     
    elif request.method =="POST":
      serializer= StudentsSerializer(data= request.data)
      if serializer.is_valid():
         serializer.save()
         return Response(serializer.data, status=status.HTTP_201_CREATED)
      print(serializer.errors)
      return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET', 'PUT','DELETE'])
def studentDetailView(request, pk):
    try:
        student = Students.objects.get(pk=pk)
    except Students.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == "GET":
        serializer = StudentsSerializer(student)
        return Response(serializer.data, status=status.HTTP_200_OK)

    elif request.method == "PUT":
        serializer = StudentsSerializer(student, data=request.data)  # pass instance
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        print(serializer.errors)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    elif request.method == "DELETE":
       student.delete()
       return Response(status=status.HTTP_404_NOT_FOUND)

           
# class Employees(APIView):
#    def get(self, request):
#       employeesList= Employee.objects.all()
#       serializer= EmployeesSerializer(employeesList, many=True)
#       return Response(serializer.data, status=status.HTTP_200_OK)
#    def post(self,request):
#        serializer= EmployeesSerializer(data=request.data)
#        if serializer.is_valid():
#           serializer.save()
#           return Response(serializer.data, status=status.HTTP_201_CREATED)
#        print(serializer.errors)
#        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
   
# class EmployeeDetail(APIView):
#    def get_object(self, pk):
#       try:
#          return Employee.objects.get(pk=pk)
#       except Employee.DoesNotExist:
#          raise Http404
#    def get(self, request, pk):
#         employeeDetail= self.get_object(pk)
#         serializer=EmployeesSerializer(employeeDetail)
#         return Response(serializer.data, status=status.HTTP_200_OK)
#    def put(self, request, pk):
#          employeeDetail= self.get_object(pk)
#          serializer = EmployeesSerializer(employeeDetail, data=request.data)  # pass instance
#          if serializer.is_valid():
#             serializer.save()
#             return Response(serializer.data, status=status.HTTP_200_OK)
#          print(serializer.errors)
#          return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#    def delete(self, request, pk):
#          employeeDelete= self.get_object(pk)
#          employeeDelete.delete()
#          return Response(status=status.HTTP_404_NOT_FOUND)

'''
#mixins
class Employees(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
   queryset=Employee.objects.all()
   serializer_class = EmployeesSerializer
   def get(self, request):
      return(self.list(request))
   def post(self, request):
      return(self.create(request))
   
class EmployeeDetail(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
   queryset=Employee.objects.all()
   serializer_class = EmployeesSerializer
   def get(self, request, pk):
      return self.retrieve(request, pk)
   def put(self, request, pk):
      return self.update(request, pk)
   def delete(self, request, pk):
      return self.destroy(request, pk)
'''

#generics
# class Employees(generics.ListCreateAPIView):
#    queryset=Employee.objects.all()
#    serializer_class = EmployeesSerializer 


# class EmployeeDetail(generics.RetrieveUpdateDestroyAPIView):
#    queryset=Employee.objects.all()
#    serializer_class = EmployeesSerializer 
#    lookup_field="pk"

#viewset.viewset method not written , it uses rouers and url registration nand urlt including to reouter registrations,

class EmployeeViewSet(viewsets.ModelViewSet):
   queryset=Employee.objects.all()
   serializer_class = EmployeesSerializer 
   filterset_class=FiltersEmployee
   # filterset_fields=['desination']
   # among function based, class based mixins, generics, viewsets , modelviewsets the last is the efficient


class BlogsView(generics.ListCreateAPIView):
    queryset=Blog.objects.all()
    serializer_class = BlogSerializer
    filter_backends=[SearchFilter, OrderingFilter]
    search_fields = ['blog_title']
    ordering_fields=['id']

class CommentsView(generics.ListCreateAPIView):
         queryset=Comment.objects.all()
         serializer_class = CommentSerializer

class BlogDetailView(generics.RetrieveUpdateDestroyAPIView):
         queryset=Blog.objects.all()
         serializer_class = BlogSerializer
         lookup_field="pk"
  
class CommentDetailView(generics.RetrieveUpdateDestroyAPIView):
         queryset=Comment.objects.all()
         serializer_class = CommentSerializer 
         lookup_field="pk"
  


    


    
    
    
