from customers.models import Customer
from django.http import JsonResponse, Http404
from customers.serializers import CustomerSerializer

def customers(request):
    # invoke serializer (goes from db object to json data) and return to client
    data = Customer.objects.all() # data is the Customer model object i.e the sql table representation of the Customer class 
    serializer = CustomerSerializer(data, many=True) # serializer is the serialized version of the customer model which essentially converts it into json data we can return
    return JsonResponse({'customers': serializer.data}) # return a json response which starts with customers and holds all the info from the customer object

def customer(request, id):
    try:
        data = Customer.objects.get(pk=id)
    except Customer.DoesNotExist:
        raise Http404('Customer does not exist')
    serializer = CustomerSerializer(data)
    return JsonResponse({'customer': serializer.data})
