from django.db import models

class staff(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    dept=models.CharField(max_length=100)

class student(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    address=models.CharField(max_length=100)
    add_no=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    staff_id=models.CharField(max_length=100)

class canteen(models.Model):
    name=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    brkfst=models.CharField(max_length=100)
    lunch=models.CharField(max_length=100)
    snacks=models.CharField(max_length=100)
    drinks=models.CharField(max_length=100)


class store(models.Model):
    name=models.CharField(max_length=100)
    phone=models.CharField(max_length=100)
    stock=models.CharField(max_length=100)
    nwstock=models.CharField(max_length=100)
   
class fee_details(models.Model):
    s_id=models.CharField(max_length=100)
    add_no=models.CharField(max_length=100)
    lastdate=models.CharField(max_length=100)
    total_fee=models.CharField(max_length=100)
    paid_fee=models.CharField(max_length=100)
    fee_dues=models.CharField(max_length=100)

class library_details(models.Model):
    s_id=models.CharField(max_length=100)
    staff_id=models.CharField(max_length=100)
    add_no=models.CharField(max_length=100)
    lastdate=models.CharField(max_length=100)
    library_cardno=models.CharField(max_length=100)
    books_taken=models.CharField(max_length=100)


class attendence_details(models.Model):
    s_id=models.CharField(max_length=100)
    add_no=models.CharField(max_length=100)
    month=models.CharField(max_length=100)
    total_days_present=models.CharField(max_length=100)
    total_days_absent=models.CharField(max_length=100)
    staff_id=models.CharField(max_length=100)

class fee_payment(models.Model):
    s_id=models.CharField(max_length=100)
    add_no=models.CharField(max_length=100)
    amount=models.CharField(max_length=100)
    date=models.CharField(max_length=100)
    cardname=models.CharField(max_length=100)
    cardnumber=models.CharField(max_length=100)
    cvv=models.CharField(max_length=100)

class mark(models.Model):
    s_id=models.CharField(max_length=100)
    staff_id=models.CharField(max_length=100)
    add_no=models.CharField(max_length=100)
    semester=models.CharField(max_length=100)
    sub_1=models.CharField(max_length=100)
    sub_2=models.CharField(max_length=100)
    sub_3=models.CharField(max_length=100)
    sub_4=models.CharField(max_length=100)
    sub_5=models.CharField(max_length=100)
   