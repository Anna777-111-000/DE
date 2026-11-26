from django.contrib import admin
from django.urls import path
from shop.views import home_view, logout_view,  login_view, manager_orders_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name="home"),
    path('logout/ ', logout_view, name="logout"),
    path('login/', login_view, name="login"),
    path('manager_orders/', manager_orders_view, name="manager_orders"),
]
