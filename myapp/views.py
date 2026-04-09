from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from myapp.serializer import*

# Create your views here.

@api_view(["GET","POST"])
def index(request):
    return render(request,"index.html")

@api_view(["GET","POST"])
def addform(request):
    return render(request,"addform.html")

@api_view(["POST"])
def add(request):
    if request.method=="POST":
        val=request.data
        serializer=userserializer(data=val)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "message":"data stored",
                "status":status.HTTP_201_CREATED,
                "data":serializer.data
            })
            
        else:
            return Response({
                "message":"data not stored",
                "status":status.HTTP_400_BAD_REQUEST,
                "data":serializer.errors
            })
        
@api_view(["GET"])
def data(request):
    if request.method == "GET":
        data = tbl1_user.objects.all()
        serializer= userserializer (data, many=True) 
    return Response(
                 serializer.data
            )

@api_view(["GET"])
def select(request, name):
    data = tbl1_user.objects.filter(name__icontains=name).first()
    if not data:
        return Response({
            "error": "No user found",
           "status":status.HTTP_404_,})
    serializer = userserializer(data)
    return Response(serializer.data)

@api_view(["Put"])
def editData(request,id):
    val=tbl1_user.objects.get(id=id)
    userData=request.data
    serializer=userserializer(val,data=userData,partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response({
            "message":"data updated",
            "status":status.HTTP_201_CREATED,
            "data":serializer.data
        })
    else:
        return Response({
            "message":"data not updated",
            "status":status.HTTP_400_BAD_REQUEST,
            "data":serializer.errors
        })

@api_view(["DELETE"])
def delet(request, id):
    deleted, _ = tbl1_user.objects.filter(id=id).delete()
    if deleted:
        return Response({"message": "Deleted successfully"})
    else:
        return Response({"error": "User not found"}, status=404)

