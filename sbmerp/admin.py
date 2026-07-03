from django.contrib import admin

# Register your models her
from .models import *

admin.site.register(Customer)
admin.site.register(AccountDetails)
admin.site.register(Family)
admin.site.register(CustomerDocument)
admin.site.register(PostOfficeFD)
admin.site.register(PostOfficeRD)