from django.core import paginator
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import *
from .serializer import *
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .permission import *
from django.core.paginator import Paginator
from django.contrib.auth import login, authenticate
from django.contrib.auth import logout


# Create your views here.






@api_view(['POST'])
def register_api_view(request):
    username = request.data.get('username')
    password = request.data.get('password')
    password2 = request.data.get('password2')

    if not username or not password:
        return Response({"error": "username and password is empty"}, status=status.HTTP_400_BAD_REQUEST)
    if not password != password2:
        return Response({"error": "Pas1 and pas2 must be same"}, status=status.HTTP_400_BAD_REQUEST)
    if User.objects.filter(username=username).exists():
            return Response({'error': 'Username already exists'},status=status.HTTP_400_BAD_REQUEST)
    user = User.objects.create_user(username=username, password=password)
    if user:
        return Response({"message": "Registered successfully"}, status=status.HTTP_200_OK) 





@api_view(["POST"])
def login_api_view(request):
    username = request.data.get("username")
    password = request.data.get("password")

    if not username or not password:
         return Response({"error": "username and password is empty"})

    user = authenticate(request, username=username, password=password)
    if user is not None:
        login(request,user)
        return Response({"message": "Login successfuly"}, status=status.HTTP_200_OK) 
    return Response({"error": "invalid username or password"})       





  






@api_view(['POST'])
def logout_api_view(request):
    logout(request)
    return Response({"message": "Logout successful"},status=status.HTTP_200_OK)









@api_view(["GET"])
@login_required
def profile_api_view(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    serializer = ProfileSerializer(profile)
    return Response({"profile": serializer.data},status=status.HTTP_200_OK)




@api_view(["POST"])
@login_required
def transaction_api_view(request):
    serializer = TransactionSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save(user=request.user)
        return Response({"message": "Transaction created successfully"},status=status.HTTP_201_CREATED)
    return Response({"error": serializer.errors},status=status.HTTP_400_BAD_REQUEST)









@api_view(["GET"])
@login_required
def transaction_list_api_view(request):
    transactions = Transaction.objects.filter(user=request.user)
    paginator = Paginator(transactions, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    serializer = TransactionSerializer(page_obj, many=True)
    return Response({
        'transactions': serializer.data,
        'page': page_obj.number,
        'num_pages': paginator.num_pages,
        'has_next': page_obj.has_next(),
        'has_previous': page_obj.has_previous(),}, status=status.HTTP_200_OK)





@api_view(["DELETE"])
@login_required
def transaction_delete_api_view(request, pk):
    transaction = Transaction.objects.filter( id=pk, user=request.user).first()
    if not transaction:
        return Response( {"error": "Transaction not found."}, status=status.HTTP_404_NOT_FOUND)
    transaction.delete()
    return Response({"message": "Transaction deleted successfully."},status=status.HTTP_200_OK)




@api_view(["POST"])
@login_required
def create_transaction_api_view(request):
    title = request.data.get("title")
    amount = request.data.get("amount")
    type = request.data.get("type")
    if not title or not amount or not type:
        return Response({"error": "Title amount and type are required."}, status=status.HTTP_400_BAD_REQUEST)
    transaction = Transaction.objects.create(user=request.user,title=title,amount=amount,type=type)
    if amount <= 0:
        return Response({"error": "Amount must be greater than zero."}, status=status.HTTP_400_BAD_REQUEST)
    serializer = TransactionSerializer(transaction)
    return Response({"message": "Transaction created successfully.", "transaction": serializer.data}, status=status.HTTP_201_CREATED)