from django.shortcuts import render

from rest_framework.generics import CreateAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication,permissions

from accounts.serializers import FacultyProfileSerializer
from accounts.models import FacultyProfile

from accounts.models import StudentProfile
from accounts.serializers import StudentProfileSerializer

# Create your views here.

class FacultySignUpView(CreateAPIView):
    
    serializer_class=FacultyProfileSerializer
    
    
class FacultyProfileRetrieveUpdateView(APIView):
    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self,request):
        auth_user = request.user
        qs=FacultyProfile.objects.get(user=auth_user)
        #qs=auth_user.faculty_profile
        serializer_instance = FacultyProfileSerializer(qs)
        return Response(serializer_instance.data)
    
    def put(self,request):
        form_data = request.data
        instance=FacultyProfile.objects.get(user=request.user)
        serializer_instance = FacultyProfileSerializer(data=form_data,instance=instance)
        
        if serializer_instance.is_valid():
            serializer_instance.save()
            return Response(serializer_instance.data)
        else:
            return Response(serializer_instance.errors)


class StudentSignupView(CreateAPIView):

  serializer_class=StudentProfileSerializer

class StudentRetrieveUpdateView(APIView):

  authentication_classes=[authentication.TokenAuthentication]

  permission_classes=[permissions.IsAuthenticated]


  def get(self,request):

    auth_user_profile=StudentProfile.objects.get(user=request.user)

    serializer_instance=StudentProfileSerializer(auth_user_profile)

    return Response(serializer_instance.data)
  
  def put(self,request):

    form_data=request.data

    auth_user_profile=StudentProfile.objects.get(user=request.user)

    serializer_instance=StudentProfileSerializer(data=form_data,instance=auth_user_profile)

    if serializer_instance.is_valid():

      serializer_instance.save()
      
      return Response(serializer_instance.data)

    else:

      return Response(serializer_instance.errors)        