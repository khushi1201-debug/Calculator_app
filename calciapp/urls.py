from django.urls import path
from . import views

urlpatterns=[
    path('getcalci/',views.additionpage,name='getcalci'),
    path('addition/',views.addition,name='addition'),
    path('subtraction/',views.subtraction,name='subtraction'),
    path('multiplication/',views.multiplication,name='multiplication'),
    path('division/',views.division,name='division'),
]