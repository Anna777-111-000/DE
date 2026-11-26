from django.contrib import admin
from .models import Users, Orders, Orderdetails

class OrderDetailsInline(admin.TabularInline):
    model = Orderdetails
    extra = 1

@admin.register(Orders)
class OrdersAdmin(admin.ModelAdmin):
    list_display = ('number', 'date', 'userid')
    inlines = [OrderDetailsInline]

@admin.register(Users)
class UserAdmin(admin.ModelAdmin):
    list_display = ('ferstname', 'name', 'surname', 'login', 'roleid')