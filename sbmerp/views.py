from urllib import request

from django.shortcuts import render , redirect ,HttpResponse
from .models import *

# Create your views here.
def login(request):
    return render(request, 'dashboard.html')
def dashboard(request):
    cus_active=Customer.objects.filter(is_active=True ).count()
    prd=PostOfficeRD.objects.filter(is_active=True ).count()
    pfd=PostOfficeFD.objects.filter(is_active=True ).count()
    return render(request, 'dashboard.html',{'active_page':'dashboard','prd':prd,'pfd':pfd,'cus_active':cus_active})
def customers_view(request):
    cus=Customer.objects.all()
    return render(request, 'customers/customers_view.html',{'active_page':'customers_view','customers':cus,'cus_active':cus_active})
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
    fd_accounts = PostOfficeFD.objects.filter(customer=customer)
    rd_accounts = PostOfficeRD.objects.filter(customer=customer)
    accounts = []
    # RD Accounts
    for rd in rd_accounts:
        accounts.append({
            "ledger_no": rd.ledger_number,
            "account_type": "Post Office RD",
            "account_no": rd.account_no,
            "open_date": rd.open_date,
            "closing_date": rd.maturity_date,
            "amount": rd.deposit_amount,
        })

    for fd in fd_accounts:
        accounts.append({
            "ledger_no": fd.ledger_no,
            "account_type": "Post Office FD",
            "account_no": fd.account_no,
            "open_date": fd.open_date,
            "closing_date": fd.maturity_date,
            "amount": fd.deposit_amount,
        })
    accounts = sorted(accounts, key=lambda x: x["open_date"])
    try:
        cusdoc = CustomerDocument.objects.get(customer=customer_id)
    except CustomerDocument.DoesNotExist:
        cusdoc = None
    return render(request, 'customers/customers_details.html', {'customer': customer,'active_page':'customers_view','cusdoc':cusdoc,'accounts': accounts})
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
def status_update(request):
    Customer.objects.update(is_active=True)
    return HttpResponse("All customer statuses updated")
def post_office_rd(request,customer_id):
    last = PostOfficeRD.objects.order_by('-id').first()

    if last:
        number = int(last.ledger_number.replace("LD", "")) + 1
    else:
        number = 1

    ledger_no = f"LRD{number:06d}"
    customer = Customer.objects.get(id=customer_id)
    if request.method == "POST":
        PostOfficeRD.objects.create(

            customer=customer,

            cifid=request.POST.get("cif_no"),
            sb_account_no=request.POST.get("sb_account_no"),

            ledger_number=ledger_no,
            account_no=request.POST.get("account_no"),
            aslaas_no=request.POST.get("aslaas_no"),

            open_date=request.POST.get("open_date"),
            maturity_date=request.POST.get("maturity_date"),

            deposit_amount=request.POST.get("deposit_amount"),

            nominee_name=request.POST.get("nominee_name"),
            nominee_relationship=request.POST.get("nominee_relationship")

        )
        return redirect("post_office_rd", customer_id=customer_id)
    return render(request,"accounts/postofficerd.html",{"customer": customer,"ledger_no": ledger_no})

def post_office_fd(request,customer_id):
    last = PostOfficeFD.objects.order_by('-id').first()

    if last:
        number = int(last.ledger_no.replace("LD", "")) + 1
    else:
        number = 1

    ledger_no = f"LD{number:06d}"
    customer = Customer.objects.get(id=customer_id)
    if request.method == "POST":
        cif_no = request.POST.get("cif_no")
        sb_account_no = request.POST.get("sb_account_no")
        ledger_no = request.POST.get("ledger_no")
        account_no = request.POST.get("account_no")
        receipt_no = request.POST.get("receipt_no")
        mode_of_deposit = request.POST.get("mode_of_deposit")
        cheque_no = request.POST.get("cheque_no")
        cheque_date = request.POST.get("cheque_date") or None
        bank_name = request.POST.get("bank_name")
        deposit_type = request.POST.get("deposit_type")
        open_date = request.POST.get("open_date")
        maturity_date = request.POST.get("maturity_date")
        deposit_amount = request.POST.get("deposit_amount")
        nominee_name = request.POST.get("nominee_name")
        nominee_relationship = request.POST.get("nominee_relationship")
        print("Date is", type(open_date), type(maturity_date))
        PostOfficeFD.objects.create(
            customer=customer,
            cif_no=cif_no,
            sb_account_no=sb_account_no,
            ledger_no=ledger_no,
            account_no=account_no,
            receipt_no=receipt_no,
            mode_of_deposit=mode_of_deposit,
            cheque_no=cheque_no,
            cheque_date=cheque_date,
            bank_name=bank_name,
            deposit_type=deposit_type,
            open_date=open_date,
            maturity_date=maturity_date,
            deposit_amount=deposit_amount,
            nominee_name=nominee_name,
            nominee_relationship=nominee_relationship
        )
        
        return redirect('post_office_fd', customer_id=customer_id)
    return render(request, 'accounts/postofficefd.html', 
                  {'active_page': 'post_office_fd_view', 'customer': customer, 'ledger_no': ledger_no})