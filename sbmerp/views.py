from django.shortcuts import render , redirect
from .models import *

# Create your views here.
def login(request):
    return render(request, 'dashboard.html')
def dashboard(request):
    return render(request, 'dashboard.html',{'active_page':'dashboard'})
def customers_view(request):
    cus=Customer.objects.all()
    return render(request, 'customers/customers_view.html',{'active_page':'customers_view','customers':cus})
def add_customer(request):
    family=Family.objects.all()
    last_customer = Customer.objects.order_by('-id').first()

    if last_customer:
        last_id = int(last_customer.customer_id[4:])
        next_id = last_id + 1
    else:
        next_id = 1

    customer_id = f"CUST{next_id:04d}"
    if request.method == "POST":
        customer_name = request.POST.get('customer_name')
        gender = request.POST.get('gender')
        date_of_birth = request.POST.get('date_of_birth')
        father_husband_name = request.POST.get('father_husband_name')
        email = request.POST.get('email')
        address_line_1 = request.POST.get('address_line_1')
        address_line_2 = request.POST.get('address_line_2')
        city = request.POST.get('city')
        pin_code = request.POST.get('pin_code')
        aadhar_number = request.POST.get('aadhar_number')
        pan_card_number = request.POST.get('pan_card_number')
        phone_number = request.POST.get('phone_number')
        whatsapp_number = request.POST.get('whatsapp_number')
        family_id = request.POST.get('family')
        family_instance = Family.objects.get(id=family_id) if family_id else None
        Customer.objects.create(
            customer_name=customer_name,
            gender=gender,
            dob=date_of_birth,
            father_husband_name=father_husband_name,
            family=family_instance,
            email=email,
            address_line1=address_line_1,
            address_line2=address_line_2,
            city=city,
            pin_code=pin_code,
            aadhar_number=aadhar_number,
            pan_number=pan_card_number,
            phone_number=phone_number,
            whatsapp_number=whatsapp_number
        )
        return redirect('customers_view')
    return render(request, 'customers/addcustomer.html',{'active_page':'customers_view','family':family,'customer_id':customer_id})
def customer_detail(request, customer_id):
    customer = Customer.objects.get(id=customer_id)
    try:
        cusdoc = CustomerDocument.objects.get(customer=customer_id)
    except CustomerDocument.DoesNotExist:
        cusdoc = None
    return render(request, 'customers/customers_details.html', {'customer': customer,'active_page':'customers_view','cusdoc':cusdoc})
def addcustomer_document(request, customer_id):
    if request.method == "POST":
        aadhar_card = request.FILES.get('aadhar_copy')
        pan_card = request.FILES.get('pan_copy')
        photo = request.FILES.get('photo')
        customer = Customer.objects.get(id=customer_id)
        print("files",request.FILES)
        CustomerDocument.objects.create(
            customer=customer,
            aadhar_card=aadhar_card,
            pan_card=pan_card,
            photo=photo
        )
        return redirect('customer_detail', customer_id=customer_id)
    return render(request, 'customers/addcustomer_document.html', {'customer_id': customer_id,'active_page':'customers_view'})