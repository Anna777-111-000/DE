from django.shortcuts import render, redirect
from shop.models import Products, Users, Orders



def login_view(request):
    if request.method == "POST":
        login = request.POST.get('login')
        user = Users.objects.filter(login=login).first()
        if user:
            request.session['user_id'] = user.userid
            request.session['role_id'] = user.roleid.roleid
            return redirect("home")
        else:
            return render(request, 'login.html', {'error': "Пользователь не найден"})
    return render(request, 'login.html')

def logout_view(request):
    request.session.flush()
    return redirect('login')


def manager_orders_view(request):
    if request.session.get('role_id') not in [1, 2]:
        return redirect('home')

    orders = Orders.objects.all()
    return render(request, 'manager_orders.html', {'orders' : orders})

def home_view(request):
    products = Products.objects.all()
    return render(request, "home.html", {"products" : products})
