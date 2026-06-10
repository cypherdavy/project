from django.shortcuts import render,redirect
from django.contrib import messages  
from .models import *
from .forms import *
import os
import face_recognition
import cv2
# Create your views here.
def firSave(request):  
    if request.method=='POST':        
        frm = FirForm(request.POST,request.FILES)  
        if frm.is_valid():            
            frm.save()
            messages.success(request,'FIR Registration Successfully')
            return redirect('/firSave')
        else:
            messages.success(request,'Please Fill All the Field')
    
    return render(request,'fir_save.html')
def firView(request):
   frm=Fir.objects.all()
   context={'data':frm}
   return render(request,'fir_view.html',context)


def firDelete(request,id):
   form=Fir.objects.get(id=id)
   form.delete()
   messages.success(request,'FIR Deleted successfully)')
   return redirect('/firView')

def login(request):
    if request.method=='POST':
        uname=request.POST['uname']       
        pass1=request.POST['pass1']
        frm=Account.objects.filter(uname=uname,pass1=pass1)
        
        
        if frm:
            return redirect('/firView')
        else:
            messages.success(request,'Login Failed')
        
    return render(request,'admin_login.html')
def policelogin(request):
    if request.method=='POST':
        uname=request.POST['uname']       
        pass1=request.POST['pass1']
        frm=Police.objects.filter(uname=uname,pass1=pass1)
        
        
        if frm:
            return redirect('/policecheckCrime')
        else:
            messages.success(request,'Login Failed')
        
    return render(request,'police_login.html')
def policeRegister(request):  
    if request.method=='POST':        
        frm = PoliceForm(request.POST)  
        if frm.is_valid():            
            frm.save()
            messages.success(request,'Police Registration Successfully')
    return render(request,'police_register.html')
def index1(request):  
    return render(request,'index.html')
def policecheckCrime(request):  
    if request.method=='POST':        
        frm = UploadForm(request.POST,request.FILES)  
        if frm.is_valid():            
            img=read_images_from_folder()
            print(img)
            frm.save()
            flag=False
            ob=Upload.objects.all()
            if ob:
                try:
                    for i in ob:
                        img1=i.img
                    for k in img:
                        print("k : ",k)
                        print("img : ",img1)
                        
                        check=compare_faces(k,img1) 
                        if check:
                            im1 = k.replace("media/images\\", "")
                            flag=True
                            break
                    if flag:
                        print("Match")
                        im1="images/"+im1
                        print(im1)
                        frm=Fir.objects.filter(img=im1)
                        context={'data':frm}
                        return render(request,'police_crime_check.html',context)

                    else:
                        print("Not Match")
                        messages.success(request,'Crime Not Match')
                except:
                    messages.success(request,'Crime Not Match')
            # messages.success(request,'FIR Registration Successfully')
            # return redirect('/checkCrime')
        else:
            messages.success(request,'Please Fill All the Field')
    
    return render(request,'police_crime_check.html')
def checkCrime(request):  
    if request.method=='POST':        
        frm = UploadForm(request.POST,request.FILES)  
        if frm.is_valid():            
            img=read_images_from_folder()
            print(img)
            frm.save()
            flag=False
            ob=Upload.objects.all()
            if ob:
                try:
                    for i in ob:
                        img1=i.img
                    for k in img:
                        check=compare_faces(k,img1) 
                        if check:
                            im1 = k.replace("media/images\\", "")
                            flag=True
                            break
                    if flag:
                        print("Match")
                        im1="images/"+im1
                        print(im1)
                        frm=Fir.objects.filter(img=im1)
                        context={'data':frm}
                        return render(request,'crime_check.html',context)

                    else:
                        print("Not Match")
                        messages.success(request,'Crime Not Match')
                except:
                    messages.success(request,'Crime Not Match')
            # messages.success(request,'FIR Registration Successfully')
            # return redirect('/checkCrime')
        else:
            messages.success(request,'Please Fill All the Field')
    # Upload.objects.all().delete()
    return render(request,'crime_check.html')
def read_images_from_folder():
    folder_path="media/images"
    # List to store images
    images = []

    # Loop through all files in the folder
    for filename in os.listdir(folder_path):
        if filename.endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):  # You can add more extensions if needed
            image_path = os.path.join(folder_path, filename)
            images.append(image_path)
            

    return images
def compare_faces(image_path_1, image_path_2):
   
    image1 = face_recognition.load_image_file(image_path_1)
    image1 = cv2.cvtColor(image1, cv2.COLOR_BGR2RGB)
    image1_encoding = face_recognition.face_encodings(image1)[0]  # Get face encoding

    image2 = face_recognition.load_image_file(image_path_2)
    image2_encoding = face_recognition.face_encodings(image2)[0]  # Get face encoding

    results = face_recognition.compare_faces([image1_encoding], image2_encoding)
    
    if results[0]:
        return True
    else:
        return False