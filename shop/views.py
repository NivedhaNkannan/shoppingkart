from django.shortcuts import render,redirect
from .models import *
from django.contrib import messages

def HomePage(request):
    return render(request,'shop/index.html')
def Register(request):
    return render(request,'shop/register.html')
def Collections(request):
    category=Category.objects.filter(status=0)
    return render(request,'shop/collections.html',{'category':category})
def collectionsview(request,name):
  if(Category.objects.filter(name=name,status=0)):
      products=Product.objects.filter(category__name=name)
      return render(request,"shop/products/index.html",{"products":products,"category_name":name})
  else:
    messages.warning(request,"No Such Catagory Found")
    return redirect('collections')
 
 
def product_details(request,cname,pname):
    
    if(Category.objects.filter(name=cname,status=0)):
      if(Product.objects.filter(name=pname,status=0)):
        products=Product.objects.filter(name=pname,status=0).first()
        return render(request,"shop/products/product_details.html",{"products":products})
      else:
        messages.error(request,"No Such Product Found")
        return redirect('collections')
    else:
      messages.error(request,"No Such Category Found")
      return redirect('collections')
    




