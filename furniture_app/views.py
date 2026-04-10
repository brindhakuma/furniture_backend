from django.shortcuts import render
from .models import Product
from rest_framework .decorators import api_view
from rest_framework.response import Response
from .serializers import ProductSerializer
import razorpay
from django.conf import settings
from .serializers import RegisterSerializer
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.models import User

@api_view(['GET'])
def get_products(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products,many=True,context={'request': request})
    return Response(serializer.data)

@api_view(['GET'])
def get_product(request,id):
    product = Product.objects.get(id=id)
    serializer = ProductSerializer(product, context={'request': request})
    return Response(serializer.data)

@api_view(['POST'])
def create_order(request):
    amount = request.data.get("amount")

    client = razorpay.Client(
        auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET)
    )

    order = client.order.create({
        "amount": int(amount) * 100,  # paise
        "currency": "INR",
        "payment_capture": 1
    })

    return Response(order)

@api_view(['POST'])
def register(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "User created"})
    return Response(serializer.errors)

# @api_view(['POST'])
# def login(request):
#     username = request.data.get('username')
#     password = request.data.get('password')

#     if not username or not password:
#         return Response({"error": "Please provide both username and password"}, status=400)

#     user = authenticate(username=username, password=password)

#     if user:
#         refresh = RefreshToken.for_user(user)
#         return Response({
#             "access": str(refresh.access_token),
#             "refresh": str(refresh),
#             "username": user.username
#         })
#     else:
#         return Response({"error": "Invalid credentials"}, status=401)

@api_view(['POST'])
def login(request):
    email = request.data.get('email')
    password = request.data.get('password')

    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        return Response({"error": "Invalid credentials"}, status=401)

    user = authenticate(username=user.username, password=password)
    if user is not None:
        # generate token if using JWT
        return Response({"message": "Login successful"})
    return Response({"error": "Invalid credentials"}, status=401)