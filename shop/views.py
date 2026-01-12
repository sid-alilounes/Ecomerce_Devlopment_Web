from django.shortcuts import redirect, render
from .models import Product, Commande
from django.core.paginator import Paginator


# Create your views here.
def index(request):
    product_object = Product.objects.all()
    item_name = request.GET.get('item-name')
    if item_name !='' and item_name is not None:
       product_object = Product.objects.filter(title__icontains=item_name)
    paginator = Paginator(product_object, 4)
    page = request.GET.get('page')
    product_object = paginator.get_page(page) 
    return render(request, 'shop/index.html', {'product_object': product_object})

def detail(request, myid):
    product_object = Product.objects.get(id=myid)
    return render(request, 'shop/detail.html', {'product': product_object})

def checkout(request):
    if request.method == "POST":
        items = request.POST.get('items')
        total = request.POST.get('total')
        nom = request.POST.get('nom')
        phone = request.POST.get('phone')
        commune = request.POST.get('commune')
        wilaya = request.POST.get('wilaya')
        zipcode = request.POST.get('zipcode')
        address1 = request.POST.get('address1')
        address2 = request.POST.get('address2')
        com = Commande(items=items, total=total, nom=nom, phone=phone, commune=commune, wilaya=wilaya, zipcode=zipcode, address1=address1, address2=address2)
        com.save()
        return redirect('confirmation')
    return render(request, 'shop/checkout.html')

def confirmation(request):
    info = Commande.objects.all()[:1]
    for item in info:
        nom = item.nom
    return render(request, 'shop/confirmation.html', {'name': nom})
