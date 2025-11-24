from ecommerce.views import *
from django.urls import path

urlpatterns = [
    path("",home,name="home"),
    path("registration/",registration,name="registration"),
    path("signin/",sign,name="sign"),
    path("about/us/",about_us,name="about"),
    path("add/restaurent/",admin_add_restaurent,name="add-restaurent"),
    path("404/error",error_page,name="error_page"),
    path("logout/",logout_function,name="logout_function"),
    path("manager/homepage/",admin_page,name="admin_page"),
    path("restaurents/",restaurents,name="restaurents"),
    path("add/menu/",add_menu,name="add_menu"),
]