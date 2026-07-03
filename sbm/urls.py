"""
URL configuration for sbm project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from sbmerp import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('login/', views.login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('customers/', views.customers_view, name='customers_view'),
    path('add_customer/', views.add_customer, name='add_customer'),
    path('customer/<int:customer_id>/', views.customer_detail, name='customer_detail'),
    path('addcustomer_document/<int:customer_id>/', views.addcustomer_document, name='addcustomer_document'),
    path('status_update/', views.status_update, name='status_update'),
    path('post_office_fd/<int:customer_id>/', views.post_office_fd, name='post_office_fd'),
    path('post_office_rd/<int:customer_id>/', views.post_office_rd, name='post_office_rd'),

]
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )