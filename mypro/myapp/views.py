from django.shortcuts import render, redirect
from .forms import RegistrationForm
from bson . objectid import ObjectId
from pymongo import MongoClient
client=MongoClient("mongodb+srv://vishal_db_user:8608556081@cluster0.u1ysxdz.mongodb.net/")
db=client["registerdb"]
collection=db["users"]
def register(request):
    msg=""
    if request.method=="POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            data={
                "name":form.cleaned_data["name"],
                "email":form.cleaned_data["email"],
                "phone":form.cleaned_data["phone"],
                "password":form.cleaned_data["password"],
            }
            collection.insert_one(data)
            msg = "Registration Successfull"
            form = RegistrationForm()
    else:
        form = RegistrationForm()
    return render(request,'register.html',{"form":form,"msg":msg})
def user_list(request):
    users=list(collection.find())
    for user in users:
        user["id"]=str(user["_id"])
    return render(request,"user.html",{"users":users})
def edit_user(request,user_id):
    user=collection.find_one({"_id":ObjectId(user_id)})
    if not user:
        return redirect("user_list")
    if request.method=="POST":
        form=RegistrationForm(request.POST)
        if form.is_valid():
            updated_data={
                "name":form.cleaned_data["name"],
                "email":form.cleaned_data["email"],
                "phone":form.cleaned_data["phone"],
                "password":form.cleaned_data["password"],
            }
            collection.update_one({"_id":ObjectId(user_id)},{"$set":updated_data})
            return redirect("user_list")
    else:
        form=RegistrationForm(initial=user)
    return render(request,"edit.html",{"form":form,"user_id":user_id})
def delete_user(request,user_id):
    collection.delete_one({"_id":ObjectId(user_id)})
    return redirect("user_list")


