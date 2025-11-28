from django.shortcuts import render
from django.http import HttpResponse
from django_daraja.mpesa.core import MpesaClient
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse

# Create your views here.
def home(request):
    return render(request, 'pay.html')

def lipa_na_mpesa(request):
    if request.method=='POST':
        phone_number =request.POST[("phone")]
        amount=int(request.POST[("amount")])
        account_reference="grok"
        transaction_desc="payment for school fees"
        callback_url="https://9d31ae116b38.ngrok-free.app/callback/"
        cl=MpesaClient()
        response=cl.stk_push(phone_number,amount,account_reference,transaction_desc,callback_url)
        return HttpResponse("payment initiated successfully",response)
    return HttpResponse("inavalid request")
@csrf_exempt
def callback(request):
    if request.method=='POST':
        data=request.POST
        print("Callback data:",data)
        return JsonResponse({"status":"success"})
    return JsonResponse("invalid request method",status=400)