from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
from django.views.decorators.csrf import csrf_exempt 
from .models import student
import cloudinary

# Create your views here.
@csrf_exempt
def get_user(req):
    if req.method=="GET":
        students=student.objects.all().values()
        data=list(students)
        return JsonResponse(data,safe=False)
@csrf_exempt
def reg_user(req):
    if req.method=="POST":
        user_id=req.POST.get("id")
        user_name=req.POST.get("name")
        user_email=req.POST.get("email")
        user_mob=req.POST.get("mob")
        user_profile=req.FILES.get("profile")
        img_url=cloudinary.uploader.upload(user_profile)
        new_user=student.objects.create(id=user_id,name=user_name,email=user_email,mob=user_mob,profile=img_url["secure_url"])
        return JsonResponse({"msg":"user created succesfully"})


@csrf_exempt
def update_user(request, id):
    user=student.objects.get(id=id)
    if request.POST.get("id"):
        user.id=request.POST.get("id")
    if request.POST.get("name"):
        user.name=request.POST.get("name")
    if request.POST.get("email"):
        user.email=request.POST.get("email")
    if request.POST.get("mob"):
        user.mob=request.POST.get("mob")
    if request.FILES.get("profile"):
        user_profile=request.FILES.get("profile")
        img_url=cloudinary.uploader.upload(user_profile)
        user.profile=img_url["secure_url"]
    user.save()
    return HttpResponse("user updated!!")


@csrf_exempt
def delete_user(req,id):
    if req.method=="DELETE":
        try:
            single_user=student.objects.get(id=id)
            single_user.delete()
            return HttpResponse("user deleted successfully!")
        except:
            return HttpResponse("user not found!")


    




