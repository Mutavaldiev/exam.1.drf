from django.urls import path
from .views import *

urlpatterns = [
    path('register/', register_api_view),
    path('login/', login_api_view),
    path('logout/', logout_api_view),
    path('profile/', profile_api_view),
    path('transaction/', transaction_api_view),
    path('transaction/create/', create_transaction_api_view),
    path('transaction/list/', transaction_list_api_view),

    


]




