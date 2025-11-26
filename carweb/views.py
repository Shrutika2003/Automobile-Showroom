from django.shortcuts import render
from .services import CarServices

import pymysql

def home(request):
    return render(request,'index.html')

def temp(request):
    return render(request,'tempcss.html')

def userlog(request):
    return render(request,'userlog.html')

def Shruti(request):
    return render(request,'Admin.html')

def checkuser(request):
    if request.method=="POST":
        try:       
            nm=request.POST.get("username")
            ps=request.POST.get("password")
        
            obj=CarServices()       
            user=obj.useradd(nm,ps)
            if user:
                return render(request,'Admin.html')
            else:
                return render(request,'failed.html')
        
        except:
            return render(request,"userlog.html")

def userdata(request):
    obj=CarServices()
    data=obj.getuser()
    return render(request,"UserReport.html",{"user":'Shrutika',"userlist":data})

def newcar(request):
    return render(request,'newcarReg.html')

def addcar(request):
    if request.method=="POST":
        no=(request.POST.get("carid"))
        nm=request.POST.get("modelnm")
        co=request.POST.get("company")
        pr=float(request.POST.get("price"))

        obj=CarServices()
        stat=obj.addnewcar(no,nm,co,pr)
        if stat=="success":
            page="RegDone.html"
        else:
            page="failed.html"

        return render(request,page)

def showreport(request):
    obj=CarServices()
    data=obj.getalldata()
    return render(request,"CarReport.html",{"user":'Shrutika',"carlist":data})

def SCar(request):
    return render(request,'Car.html')

def searchc(request):
    if request.method=="POST":
        no=request.POST.get("carid")
        obj=CarServices()
        data=obj.searchcar(no)

    return render(request,"SearchCar.html",data)

def Customer1(request):
    return render(request,'Customer1.html')

def Custsearch1(request):
    if request.method=="POST":
        no=int(request.POST.get("custno"))
        obj=CarServices()
        data=obj.searchCust1(no)

    return render(request,"searchCust1.html",data)

def CarBMW(request):
    return render(request,'CarBMW.html')

def Hyundai(request):
    return render(request,'Hyundai.html')

def suzuki(request):
    return render(request,'suzuki.html')

def skoda(request):
    return render(request,'skoda.html')

def toyota(request):
    return render(request,'toyota.html')

def tata(request):
    return render(request,'tata.html')

def Volkswagen(request):
    return render(request,'Volkswagen.html')

def honda(request):
    return render(request,'honda.html')

def ferrari(request):
    return render(request,'ferrari.html')

def chevrolet(request):
    return render(request,'chevrolet.html')

def lambor(request):
    return render(request,'lambor.html')

def Custreg(request):
    return render(request,'Custreg.html')

def Audi(request):
    return render(request,'audi.html')

def infi(request):
    return render(request,'infiniti.html')

def pors(request):
    return render(request,'porsche.html')


def addcust(request):
    if request.method=="POST":
        no=int(request.POST.get("custno"))
        nm=request.POST.get("custnm")
        ct=request.POST.get("city")
        id=request.POST.get("carid")
        pm=request.POST.get("paymode")
        co=request.POST.get("contact")

        obj=CarServices()
        stat=obj.CustEntry(no,nm,ct,id,pm,co)
        if stat=="success":
            page="RegDone.html"
        else:
            page="failed.html"

        return render(request,page)
    
def getcust(request):
    obj=CarServices()
    data=obj.CustData()
    return render(request,"CustReport.html",{"user":'Shrutika',"custlist":data})

def cont(request):
    return render(request,'contact.html')

def register(request):
    return render(request,'register.html')

def addreg(request):
    if request.method=="POST":
        nm=request.POST.get("usernm")
        ml=request.POST.get("email")
        ps=request.POST.get("password")

        obj=CarServices()
        stat=obj.regentry(nm,ml,ps)
        if stat=="success":
            page="RegDone2.html"
        else:
            page="failed.html"

        return render(request,page)

def log(request):
    return render(request,'login.html')

def checklog(request):
    if request.method=="POST":
        try:       
            ml=request.POST.get("email")
            ps=request.POST.get("password")
        
            obj=CarServices()       
            user=obj.addlog(ml,ps)
            
            if user:
                return render(request,'index.html')
            else:
                return render(request,'register.html')
               
        except:
            return render(request,"login.html")
        
def modify(request):
    return render(request,'modifyCAR.html')

def pricem(request):
    dic={}
    if request.method=="POST":
        try:
            id=request.POST.get("carid")
            pr=float(request.POST.get("price"))
            obj=CarServices()
            msg=obj.modCRprice(id,pr)
            dic['status']=msg
        except:
            print('error')
            dic['status']='error in update'
    
    return render(request,"UpdateCAR.html",dic)   

def modifyco(request):
    return render(request,'modifyCont.html')

def modifycont(request):
    dic={}
    if request.method=="POST":
        try:
            no=int(request.POST.get("custno"))
            co=(request.POST.get("contact"))
            obj=CarServices()
            msg=obj.updtcont(no,co)
            dic['status']=msg
        except:
            print('error')
            dic['status']='error in update'
    
    return render(request,"updateCont.html",dic) 




from django.shortcuts import render
from .models import TestDrive

def book_testdrive(request):
    if request.method == "POST":
        TestDrive.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            mobile=request.POST['mobile'],
            car_model=request.POST['car_model'],
            date=request.POST['date'],
            time=request.POST['time'],
            message=request.POST.get('message', '')
        )
        return render(request, "success.html", {"name": request.POST['name']})

    return render(request, "book_testdrive.html")
