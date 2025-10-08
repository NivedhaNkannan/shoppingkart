from django.urls import path
from .views import *
urlpatterns = [
    path('home',HomePage,name="home"),
    path('register',Register),
    path('collection',Collections),
    path('collections/<str:name>',collectionsview,name="collections"),
    path('collections/<str:cname>/<str:pname>/',product_details, name='product_details'),
]