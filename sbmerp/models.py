from django.db import models

# Create your models here.class
from django.db import models

class Family(models.Model):
    family_name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    def __str__(self):
        return self.family_name


class Customer(models.Model):
    GENDER_CHOICES = (
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    )

    customer_id = models.CharField(max_length=20, unique=True)

    customer_name = models.CharField(max_length=200)

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    family = models.ForeignKey(
        Family,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    dob = models.DateField()

    email = models.EmailField(
        null=True,
        blank=True
    )

    address_line1 = models.TextField()

    address_line2 = models.TextField(
        null=True,
        blank=True
    )

    city = models.CharField(
        max_length=100,
        default='Virudhunagar'
    )
    father_husband_name = models.CharField(max_length=200,default='null')
    pin_code = models.CharField(max_length=10)

    aadhar_number = models.CharField(max_length=20)

    pan_number = models.CharField(max_length=20)

    phone_number = models.CharField(max_length=15)

    whatsapp_number = models.CharField(
        max_length=15,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    # Meta
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.customer_name} - {self.customer_id}"
    def save(self, *args, **kwargs):

        if not self.customer_id:

            last_customer = Customer.objects.order_by('-id').first()

            if last_customer:
                last_id = int(last_customer.customer_id[4:])
                new_id = last_id + 1
            else:
                new_id = 1

            self.customer_id = f"CUST{new_id:04d}"

        super().save(*args, **kwargs)

class AccountDetails(models.Model):
    SCHEME_CHOICES = [
        ('RD', 'RD'),
        ('TD1', 'TD 1 Year'),
        ('TD2', 'TD 2 Year'),
        ('TD3', 'TD 3 Year'),
        ('TD5', 'TD 5 Year'),
        ('MIS', 'MIS'),
        ('KVP', 'KVP'),
        ('NSC', 'NSC'),
        ('SCSS', 'SCSS'),
        ('PPF', 'PPF'),
        ('Others', 'Others'),
    ]

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name='accounts'
    )

    scheme = models.CharField(max_length=20, choices=SCHEME_CHOICES)
    open_date = models.DateField()
    maturity_date = models.DateField()
    deposit_amount = models.DecimalField(max_digits=12, decimal_places=2)

    def __str__(self):
        return f"{self.customer.customer_name} - {self.scheme}"
class CustomerDocument(models.Model):
    customer = models.OneToOneField(
        Customer,
        on_delete=models.CASCADE,
        related_name='customer_document'
    )
    aadhar_card = models.FileField(upload_to='customer_documents/aadhar_cards/', null=True, blank=True)
    pan_card = models.FileField(upload_to='customer_documents/pan_cards/', null=True, blank=True)
    photo = models.FileField(upload_to='customer_documents/photos/', null=True, blank=True)
    def __str__(self):
        return f"{self.customer.customer_name} - Documents"
class PostOfficeRD(models.Model):
    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name='postoffice_rd'
    )
    ledger_number = models.CharField(max_length=30)
    cifid = models.PositiveIntegerField()
    sb_account_no = models.PositiveIntegerField()
    account_no=models.PositiveBigIntegerField()
    aslaas_no = models.PositiveIntegerField()
    deposit_amount = models.DecimalField(max_digits=12, decimal_places=2)
    nominee_name = models.CharField(max_length=100)
    nominee_relationship = models.CharField(max_length=100)
    open_date = models.DateField()
    maturity_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.customer.customer_name} - Post Office RD"
    def save(self, *args, **kwargs):
        if not self.ledger_number:
            last = PostOfficeRD.objects.order_by('-id').first()

            if last:
                number = int(last.ledger_number.replace("LD", "")) + 1
            else:
                number = 1

            self.ledger_number = f"LRD{number:06d}"

        super().save(*args, **kwargs)


class PostOfficeFD(models.Model):

    MODE_CHOICES = (
        ('Cash', 'Cash'),
        ('Cheque', 'Cheque'),
    )

    DEPOSIT_TYPE_CHOICES = (
        ('KVP', 'KVP'),
        ('NSC', 'NSC'),
        ('MIS', 'MIS'),
        ('1 Year TD', '1 Year TD'),
        ('2 Year TD', '2 Year TD'),
        ('3 Year TD', '3 Year TD'),
        ('5 Year TD', '5 Year TD'),
    )

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name='post_office_fd'
    )

    # Common Details
    cif_no = models.CharField(max_length=30)
    sb_account_no = models.CharField(max_length=30)

    # Account Details
    ledger_no = models.CharField(max_length=30)
    account_no = models.CharField(max_length=30, unique=True)
    receipt_no = models.CharField(max_length=30, unique=True)

    mode_of_deposit = models.CharField(
        max_length=10,
        choices=MODE_CHOICES
    )

    cheque_no = models.CharField(
        max_length=30,
        blank=True,
        null=True
    )

    cheque_date = models.DateField(
        blank=True,
        null=True
    )

    bank_name = models.CharField(
        max_length=150,
        blank=True,
        null=True
    )

    deposit_type = models.CharField(
        max_length=20,
        choices=DEPOSIT_TYPE_CHOICES
    )

    open_date = models.DateField()
    maturity_date = models.DateField()

    deposit_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    nominee_name = models.CharField(max_length=150)

    nominee_relationship = models.CharField(max_length=100)

    remarks = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.customer.customer_name} - {self.deposit_type} ({self.account_no})"
    def save(self, *args, **kwargs):
        if not self.ledger_no:
            last = PostOfficeFD.objects.order_by('-id').first()

            if last:
                number = int(last.ledger_no.replace("LD", "")) + 1
            else:
                number = 1

            self.ledger_no = f"LD{number:06d}"

        super().save(*args, **kwargs)