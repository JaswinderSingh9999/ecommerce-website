from django.shortcuts import render,HttpResponse,redirect
from .models.product import Product
from .models.category import Categary
from .models.customer import Customer
from .models.card import Card
from django.contrib import messages
from django.views import View
from django.db.models import Q
from django.http import JsonResponse
from django.core.exceptions import ObjectDoesNotExist
from .models import Product, Card
from django.views.decorators.csrf import csrf_exempt


# Create your views here.
#============== Home =================#
def home(request):
    products = None
    totalitem = 0

    if request.session.has_key('phone'):
        phone = request.session['phone']
        category = Categary.get_all_categories()
        customer = Customer.objects.filter(phone=phone)
        totalitem = len(Card.objects.filter(phone=phone))

        if customer.exists():
            name = customer[0].name  # ✅ Use first customer safely
            categoryID = request.GET.get('category')

            if categoryID:
                products = Product.get_all_product_by_category_id(categoryID)
            else:
                products = Product.get_all_products()

            data = {
                'name': name,
                'product': products,
                'category': category,
                'totalitem': totalitem
            }
            print("You are", phone)
            return render(request, 'home.html', data)

        else:
            return redirect('login')  # ✅ No customer found

    else:
        return redirect('login')  # ✅ No session found

#============================= Signup =============================#
class Signup(View):
    def get(self,request):
        return render(request, 'signup.html')
    def post(request):
        postData = request.POST
        name = postData.get('name')
        phone = postData.get('phone')
        # print(name,phone)
        
        error_message = None
        
        value = {
            'phone':phone,
            'name':name
        }
        customer = Customer(name=name,phone=phone)
        if (not name):
            error_message = "Name is Reguired"
        elif not phone:
            error_message = "Mobile Number is Reguired"
            
        elif customer.isExists():
            error_message = "Mobile Number Already Exists"
            
        elif len(phone) < 10:
            error_message = "Mobile Number Must be 10 Character Long or  More"
            
        if not error_message:
            messages.success(request,"Congratution !! Register  Successfull")
            customer.register()
            return redirect('signup')
        else:
            data ={
                'error':error_message,
                'value':value
            }
            return render(request, "signup.html",data)

#==================== Login ===========================#

class Login(View):
    def get(self, request):
        return render(request, 'login.html')

    def post(self, request):
        phone = request.POST.get('phone')
        error_message = None
        value = {
            'phone':phone
        }
        customer = Customer.objects.filter(phone =request.POST["phone"])
        if customer:
            request.session['phone']= phone
            return redirect('homepage')
        else:
            error_message = "Mobile Number is Invalid !"
            data = {
                'error':error_message,
                'value':value
            }
            
        return render(request,'login.html',data)
    
#====================== Productdetail ================#
def productdetail(request,pk):
    totalitem = 0
    product = Product.objects.get(pk=pk)
    item_already_in_card = False
    if request.session['phone']:
        phone = request.session['phone']
        totalitem = len(Card.objects.filter(phone=phone))
        item_already_in_card = Card.objects.filter(Q(product=product.id) & Q(phone=phone)).exists()
        customer = Customer.objects.filter(phone=phone)
        for c in customer:
            name = c.name
        
        data = {
            'product': product,
            'item_already_in_card': item_already_in_card,
            'name':name,
            'totalitem':totalitem
        }
        return render(request, 'productdetail.html',data)

#================== Logout =================#
def logout(request):
    if request.session.has_key('phone'):
        del request.session['phone']
        return redirect('login')
    else:
        return redirect('login')
    
#==================== Add_To_Card ==================#
def add_to_card(request):
    phone = request.session['phone']
    product_id = request.GET.get('prod_id')
    product_name = Product.objects.get(id=product_id)
    product = Product.objects.filter(id=product_id)
    for p in product:
        image=p.image
        price=p.price
        Card(phone=phone,product=product_name,image=image,price=price).save()
        return redirect(f"/product-detail/{product_id}")
    
#=================== Card =============================#
def show_card(request):
    totalitem = 0
    if request.session['phone']:
        phone = request.session['phone']
        totalitem = len(Card.objects.filter(phone=phone))
        customer = Customer.objects.filter(phone=phone)
        for c in customer:
            name = c.name
            
            card = Card.objects.filter(phone=phone)
            data = {
                'name':name,
                'totalitem':totalitem,
                'card':card
            }
            if card:
                return render(request,'show_card.html',data)
            else:
                pass
            
            
# ==================== Puls_card ==============
def puls_card(request):
    if request.session.has_key('phone'):
        phone = request.session['phone']
        product_id = request.GET['prod_id']
        card = Card.objects.get(Q(product=product_id) & Q(phone=phone))
        card.quantity+=1
        card.save()
        
        data = {
            'quantity' :card.quantity
        }
        return JsonResponse(data)
    
#========================= Minus =================#
def minus_card(request):
    if request.session.get('phone'):
        phone = request.session['phone']
        product_id = request.GET.get('prod_id')
        try:
            card = Card.objects.get(Q(product=product_id) & Q(phone=phone))
            if card.quantity > 1:
                card.quantity -= 1
                card.save()
            else:
                card.delete()
            return JsonResponse({'status': 'success'})
        except Card.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'Card not found'})
    return JsonResponse({'status': 'error', 'message': 'Invalid session'})
    
#======================= Delete ===============#
@csrf_exempt
def delete_card(request):
    if request.method == "POST" and request.session.get('phone'):
        phone = request.session['phone']
        product_id = request.POST.get('prod_id')
        try:
            card = Card.objects.get(Q(product=product_id) & Q(phone=phone))
            card.delete()
            return JsonResponse({'status': 'success'})
        except Card.DoesNotExist:
            return JsonResponse({'status': 'error', 'message': 'Card not found'})
    return JsonResponse({'status': 'error', 'message': 'Invalid request'})




