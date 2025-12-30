from django.http import HttpResponse,HttpResponseRedirect
from django.shortcuts import render
from django.shortcuts import redirect
from django.urls import reverse
from  django.core.files.storage import FileSystemStorage
import datetime
import pycurl
from urllib.parse import urlencode
from .models import *
import qrcode
from io import BytesIO
from django.db.models import F


def first(request):
    return render(request,'index.html')

def index(request):
    return render(request,'index.html')

def staffregister(request):
    return render(request,'staffregister.html')

def addstaff(request):
    if request.method=='POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        address=request.POST.get('address')
        dept=request.POST.get('dept')
        password=request.POST.get('password')

        ins=staff(name=name,email=email,phone=phone,address=address,dept=dept,  password=password)
        ins.save()
    return render(request,'index.html',{'message':'Successfully Registered'})

def studregister(request):
    return render(request,'studregister.html')

def addstud(request):
    if request.method=='POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone=request.POST.get('phone')
        address=request.POST.get('address')
        add_no=request.POST.get('add_no')
        password=request.POST.get('password')

        ins=student(name=name,email=email,phone=phone,address=address,add_no=add_no,password=password,staff_id=request.session['sid'] )
        ins.save()
    return render(request,'index.html',{'message':'Successfully Registered'})

def login(request):
    return render(request,'login.html')

def addlogin(request):
    email = request.POST.get('email')
    password = request.POST.get('password')
    if email == 'admin@gmail.com' and password =='admin':
        request.session['logintdetail'] = email
        request.session['admin'] = 'admin'
        return render(request,'index.html')

    elif staff.objects.filter(email=email,password=password).exists():
        userdetails=staff.objects.get(email=request.POST['email'], password=password)
        if userdetails.password == request.POST['password']:
            request.session['sid'] = userdetails.id
            request.session['sname'] = userdetails.name
            request.session['semail'] = email

            return render(request,'index.html')

    elif student.objects.filter(email=email,password=password).exists():
        userdetails=student.objects.get(email=request.POST['email'], password=password)
        if userdetails.password == request.POST['password']:
            request.session['stid'] = userdetails.id
            request.session['stname'] = userdetails.name

            request.session['stemail'] = email

            return render(request,'index.html')
  
    else:
        return render(request, 'login.html', {'message4':'Invalid Email or Password'})
    
def logout(request):
    session_keys = list(request.session.keys())
    for key in session_keys:
        del request.session[key]
    return redirect(first)

def canteendetail(request):
    return render(request,'canteendetail.html')

def addcanteendetail(request):
    if request.method=='POST':
        name=request.POST.get('name')
        brkfst=request.POST.get('brkfst')
        phone=request.POST.get('phone')
        lunch=request.POST.get('lunch')
        snacks=request.POST.get('snacks')
        drinks=request.POST.get('drinks')

        ins=canteen(name=name,brkfst=brkfst,phone=phone,lunch=lunch,snacks=snacks,drinks=drinks)
        ins.save()
    return render(request,'index.html', {'message1':'Added Successfully'})


def storedetail(request):
    return render(request,'storedetail.html')

def addstoredetail(request):
    if request.method=='POST':
        name=request.POST.get('name')
        phone=request.POST.get('phone')
        stock=request.POST.get('stock')
        nwstock=request.POST.get('nwstock')

        ins=store(name=name,phone=phone,stock=stock,nwstock=nwstock)
        ins.save()
    return render(request,'index.html', {'message1':'Added Successfully'})

def students(request):
    sel=student.objects.all()
    return render(request,'students.html',{'result':sel})

def fee(request,id):
    sel=student.objects.get(id=id)
    return render(request,'fee.html',{'result':sel})

def addfee(request,id):
    if request.method=='POST':
        s_id=request.POST.get('s_id')
        add_no=request.POST.get('add_no')
        lastdate=request.POST.get('lastdate')
        total_fee=request.POST.get('total_fee')
        paid_fee=request.POST.get('paid_fee')
        fee_dues=request.POST.get('fee_dues')

        ins=fee_details(s_id=s_id,add_no=add_no,lastdate=lastdate,total_fee=total_fee,paid_fee=paid_fee,fee_dues=fee_dues)
        ins.save()
    return render(request,'index.html',{'message1':'Added Successfully'})

def staff_students(request):
    staff= request.session['sid']
    sel=student.objects.filter(staff_id=staff)
    return render(request,'staff_students.html',{'result':sel})


def library(request,id):
    sel=student.objects.get(id=id)
    return render(request,'library.html',{'result':sel})

def addlibrary(request,id):
    if request.method=='POST':
        s_id=request.POST.get('s_id')
        staff_id=request.POST.get('staff_id')
        add_no=request.POST.get('add_no')
        lastdate=request.POST.get('lastdate')
        library_cardno=request.POST.get('library_cardno')
        books_taken=request.POST.get('books_taken')

        ins=library_details(s_id=s_id,staff_id=staff_id,add_no=add_no,lastdate=lastdate,library_cardno=library_cardno,books_taken=books_taken)
        ins.save()
    return render(request,'index.html',{'message1':'Added Successfully'})

def attendence(request,id):
    sel=student.objects.get(id=id)
    return render(request,'attendence.html',{'result':sel})

def addattendence(request,id):
    if request.method=='POST':
        s_id=request.POST.get('s_id')
        add_no=request.POST.get('add_no')
        month=request.POST.get('month')
        total_days_present=request.POST.get('total_days_present')
        total_days_absent=request.POST.get('total_days_absent')
        staff_id= request.session['sid']

        ins=attendence_details(s_id=s_id,add_no=add_no,month=month,total_days_present=total_days_present,total_days_absent=total_days_absent,staff_id=staff_id)
        ins.save()
    return render(request,'index.html',{'message1':'Added Successfully'})

def view_cnateendetails(request):
    sel=canteen.objects.all()
    return render(request,'view_cnateendetails.html',{'result':sel})

def view_storedetails(request):
    sel=store.objects.all()
    return render(request,'view_storedetails.html',{'result':sel})

def view_feedetails(request):
    sel=fee_details.objects.all()
    user3= student.objects.all()
    for i in sel:
        for j in user3:
            if str(i.s_id)==str(j.id):
                i.s_id=j.name
    return render(request,'view_feedetails.html',{'result':sel})



def qrgenerate(request, id):
    # Retrieve the object from the database based on the ID
    obj = canteen.objects.get(id=id)
    
    # Generate the QR code
    qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=4)
    qr_data = f"Canteen Name: {obj.name}\nContact Number: {obj.phone}\nBreakFast List: {obj.brkfst}\nLunch: {obj.lunch}\nSnaks: {obj.snacks}\nDrinks: {obj.drinks}"
    qr.add_data(qr_data)  # Example: Generate QR code based on the registration number
    qr.make(fit=True)
    
    # Create a BytesIO object to hold the image data
    img_stream = BytesIO()
    
    # Render the QR code as an image
    img = qr.make_image()
    image_path = f"media/canteen_qrcode/qrcode_{obj.id}.png"
    img.save(image_path, format='PNG')
    img.save(img_stream, 'PNG')
    
    # Set the appropriate headers for the HTTP response
    response = HttpResponse(content_type='image/png')
    response['Content-Disposition'] = f'attachment; filename="qrcode.png"'
    
    # Set the image data as the response content
    response.write(img_stream.getvalue())
    context = {'result': obj}
    return render(request, 'qrview.html', context)

def updatecanteen(request,id):
    sel=canteen.objects.get(id=id)
    return render(request,'updatecanteen.html',{'result':sel})

def updatecanteendetails(request,id):
    if request.method=='POST':
        name=request.POST.get('name')
        brkfst=request.POST.get('brkfst')
        phone=request.POST.get('phone')
        lunch=request.POST.get('lunch')
        snacks=request.POST.get('snacks')
        drinks=request.POST.get('drinks')

        ins=canteen(name=name,brkfst=brkfst,phone=phone,lunch=lunch,snacks=snacks,drinks=drinks,id=id)
        ins.save()
    return redirect(view_cnateendetails)

def store_qrgenerate(request, id):
    # Retrieve the object from the database based on the ID
    obj = store.objects.get(id=id)
    
    # Generate the QR code
    qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=4)
    qr_data = f"Store Name: {obj.name}\nContact Number: {obj.phone}\nStosk List: {obj.stock}\nNew Stock List: {obj.nwstock}"
    qr.add_data(qr_data)  # Example: Generate QR code based on the registration number
    qr.make(fit=True)
    
    # Create a BytesIO object to hold the image data
    img_stream = BytesIO()
    
    # Render the QR code as an image
    img = qr.make_image()
    image_path = f"media/store_qrcode/qrcode_{obj.id}.png"
    img.save(image_path, format='PNG')
    img.save(img_stream, 'PNG')
    
    # Set the appropriate headers for the HTTP response
    response = HttpResponse(content_type='image/png')
    response['Content-Disposition'] = f'attachment; filename="qrcode.png"'
    
    # Set the image data as the response content
    response.write(img_stream.getvalue())
    context = {'result': obj}
    return render(request, 'store_qrview.html', context)

def updatestore(request,id):
    sel=store.objects.get(id=id)
    return render(request,'updatestore.html',{'result':sel})

def updatestoredetails(request,id):
    if request.method=='POST':
        name=request.POST.get('name')
        phone=request.POST.get('phone')
        stock=request.POST.get('stock')
        nwstock=request.POST.get('nwstock')

        ins=store(name=name,phone=phone,stock=stock,nwstock=nwstock,id=id)
        ins.save()
    return redirect(view_storedetails)

def fee_qrgenerate(request, id):
    # Retrieve the object from the database based on the ID
    obj = fee_details.objects.get(id=id)
    user3= student.objects.all()
    for j in user3:
        if str(obj.s_id)==str(j.id):
            obj.s_id=j.name
    # Generate the QR code
    qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=4)
    qr_data = f"Student Name: {obj.s_id}\nAddmission Number: {obj.add_no}\nTotal Fee: {obj.total_fee}\nFee Paid: {obj.paid_fee}\nFee Dues: {obj.fee_dues}\nLast Date for Payment: {obj.lastdate}"
    qr.add_data(qr_data)  # Example: Generate QR code based on the registration number
    qr.make(fit=True)
    
    # Create a BytesIO object to hold the image data
    img_stream = BytesIO()
    
    # Render the QR code as an image
    img = qr.make_image()
    image_path = f"media/fee_qrcode/qrcode_{obj.id}.png"
    img.save(image_path, format='PNG')
    img.save(img_stream, 'PNG')
    
    # Set the appropriate headers for the HTTP response
    response = HttpResponse(content_type='image/png')
    response['Content-Disposition'] = f'attachment; filename="qrcode.png"'
    
    # Set the image data as the response content
    response.write(img_stream.getvalue())
    context = {'result': obj}
    return render(request, 'fee_qrview.html', context)

def updatefee(request,id):
    sel=fee_details.objects.get(id=id)
    return render(request,'updatefee.html',{'result':sel})


def updatefeedetails(request,id):
    if request.method=='POST':
        s_id=request.POST.get('s_id')
        add_no=request.POST.get('add_no')
        lastdate=request.POST.get('lastdate')
        total_fee=request.POST.get('total_fee')
        paid_fee=request.POST.get('paid_fee')
        fee_dues=request.POST.get('fee_dues')

        ins=fee_details(s_id=s_id,add_no=add_no,lastdate=lastdate,total_fee=total_fee,paid_fee=paid_fee,fee_dues=fee_dues,id=id)
        ins.save()
    return redirect(view_feedetails)

def view_librarydetails(request):
    a=request.session['sid']
    sel=library_details.objects.filter(staff_id=a)
    user3= student.objects.all()
    for i in sel:
        for j in user3:
            if str(i.s_id)==str(j.id):
                i.s_id=j.name  
    return render(request,'view_librarydetails.html',{'result':sel})

def lib_qrgenerate(request, id):
    # Retrieve the object from the database based on the ID
    obj = library_details.objects.get(id=id)
    user3= student.objects.all()
    for j in user3:
        if str(obj.s_id)==str(j.id):
            obj.s_id=j.name
    # Generate the QR code
    qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=4)
    qr_data = f"Student Name: {obj.s_id}\nAddmission Number: {obj.add_no}\nLibrary CardNo: {obj.library_cardno}\nBooks Taken: {obj.books_taken}\nReturn Date: {obj.lastdate}"
    qr.add_data(qr_data)  # Example: Generate QR code based on the registration number
    qr.make(fit=True)
    
    # Create a BytesIO object to hold the image data
    img_stream = BytesIO()
    
    # Render the QR code as an image
    img = qr.make_image()
    image_path = f"media/lib_qrcode/qrcode_{obj.id}.png"
    img.save(image_path, format='PNG')
    img.save(img_stream, 'PNG')
    
    # Set the appropriate headers for the HTTP response
    response = HttpResponse(content_type='image/png')
    response['Content-Disposition'] = f'attachment; filename="qrcode.png"'
    
    # Set the image data as the response content
    response.write(img_stream.getvalue())
    context = {'result': obj}
    return render(request, 'lib_qrview.html', context)

def updatelib(request,id):
    sel=library_details.objects.get(id=id)
    return render(request,'updatelib.html',{'result':sel})

def updatelibdetails(request,id):
    if request.method=='POST':
        s_id=request.POST.get('s_id')
        add_no=request.POST.get('add_no')
        lastdate=request.POST.get('lastdate')
        library_cardno=request.POST.get('library_cardno')
        books_taken=request.POST.get('books_taken')

        ins=library_details(s_id=s_id,add_no=add_no,lastdate=lastdate,library_cardno=library_cardno,books_taken=books_taken,id=id)
        ins.save()
    return redirect(view_librarydetails)

def view_feedetails_student(request):
    user=request.session['stid']
    sel=fee_details.objects.filter(s_id=user) 
    user3= student.objects.all()
    for i in sel:
        for j in user3:
            if str(i.s_id)==str(j.id):
                i.s_id=j.name  
    return render(request,'view_feedetails_student.html',{'result':sel})


def view_attendence_student(request):
    user=request.session['stid']
    sel=attendence_details.objects.filter(s_id=user) 
    user3= student.objects.all()
    for i in sel:
        for j in user3:
            if str(i.s_id)==str(j.id):
                i.s_id=j.name  
    return render(request,'view_attendence_student.html',{'result':sel})

def view_libdetails_student(request):
    user=request.session['stid']
    sel=library_details.objects.filter(s_id=user) 
    user3= student.objects.all()
    for i in sel:
        for j in user3:
            if str(i.s_id)==str(j.id):
                i.s_id=j.name  
    return render(request,'view_libdetails_student.html',{'result':sel})

def view_canteendetails_student(request):
    sel=canteen.objects.all() 
    return render(request,'view_canteendetails_student.html',{'result':sel})

def view_storedetails_student(request):
    sel=store.objects.all() 
    return render(request,'view_storedetails_student.html',{'result':sel})

def payfee(request,id):
    sel=fee_details.objects.get(id=id)
    return render(request,'payfee.html',{'result':sel})

def addpayment(request):
    if request.method == 'POST':
        s_id = request.POST.get('s_id')
        add_no = request.POST.get('add_no')
        amount = request.POST.get('amount')
        date = request.POST.get('date')
        cardname = request.POST.get('cardname')
        cardnumber = request.POST.get('cardnumber')
        cvv = request.POST.get('cvv')

        # Check if the sum of fee_dues and paid_fee exceeds total_fee
        fee_details_obj = fee_details.objects.filter(s_id=s_id, add_no=add_no).first()
        if fee_details_obj:
            fee_dues = fee_details_obj.fee_dues
            if  amount > fee_dues:
                return render(request, 'index.html', {'message1': 'Amount is over the due limit'})

            # Reduce the amount from fee_dues and increase the amount in paid_fee
            fee_details_obj.fee_dues = F('fee_dues') - amount
            fee_details_obj.paid_fee = F('paid_fee') + amount
            fee_details_obj.save()

        ins = fee_payment(s_id=s_id, add_no=add_no, amount=amount, date=date, cardname=cardname, cardnumber=cardnumber, cvv=cvv)
        ins.save()

    return render(request, 'index.html', {'message1': 'Paid Successfully'})

def marks(request,id):
    sel=student.objects.get(id=id)
    return render(request,'mark.html',{'result':sel})


def addmark(request):
    if request.method=='POST':
        s_id=request.POST.get('s_id')
        add_no=request.POST.get('add_no')
        semester=request.POST.get('semester')
        sub_1=request.POST.get('sub_1')
        sub_2=request.POST.get('sub_2')
        sub_3=request.POST.get('sub_3')
        sub_4=request.POST.get('sub_4')
        sub_5=request.POST.get('sub_5')

        ins=mark(s_id=s_id,add_no=add_no,semester=semester,sub_1=sub_1,sub_2=sub_2,staff_id=request.session['sid'],sub_3=sub_3,sub_4=sub_4,sub_5=sub_5, )
        ins.save()
    return render(request,'index.html',{'message':'Successfully Added'})


def view_markdetails(request):
    a=request.session['sid']
    sel=mark.objects.filter(staff_id=a)
    user3= student.objects.all()
    for i in sel:
        for j in user3:
            if str(i.s_id)==str(j.id):
                i.s_id=j.name  
    return render(request,'view_markdetails.html',{'result':sel})

def mark_qrgenerate(request, id):
    # Retrieve the object from the database based on the ID
    obj = mark.objects.get(id=id)
    user3= student.objects.all()
    for j in user3:
        if str(obj.s_id)==str(j.id):
            obj.s_id=j.name
    # Generate the QR code
    qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=4)
    qr_data = f"Student Name: {obj.s_id}\nAddmission Number: {obj.add_no}\nSemester: {obj.semester}\nSubject 1: {obj.sub_1}\nSubject 2: {obj.sub_2}\nSubject 3: {obj.sub_3}\nSubject 4: {obj.sub_4}\nSubject 5: {obj.sub_5}"
    qr.add_data(qr_data)  # Example: Generate QR code based on the registration number
    qr.make(fit=True)
    
    # Create a BytesIO object to hold the image data
    img_stream = BytesIO()
    
    # Render the QR code as an image
    img = qr.make_image()
    image_path = f"media/mark_qrcode/qrcode_{obj.id}.png"
    img.save(image_path, format='PNG')
    img.save(img_stream, 'PNG')
    
    # Set the appropriate headers for the HTTP response
    response = HttpResponse(content_type='image/png')
    response['Content-Disposition'] = f'attachment; filename="qrcode.png"'
    
    # Set the image data as the response content
    response.write(img_stream.getvalue())
    context = {'result': obj}
    return render(request, 'mark_qrview.html', context)

def view_markdetails_student(request):
    user=request.session['stid']
    sel=mark.objects.filter(s_id=user) 
    user3= student.objects.all()
    for i in sel:
        for j in user3:
            if str(i.s_id)==str(j.id):
                i.s_id=j.name  
    return render(request,'view_markdetails_student.html',{'result':sel})