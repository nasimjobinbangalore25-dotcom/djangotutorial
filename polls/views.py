#from django.shortcuts import render

# Create your views here.
#from django.http import HttpResponse

'''

from django.http import HttpResponse
#from django.template import path




def index(request):
    return HttpResponse("welcome to django You're at the polls index.")

'''


from django.shortcuts import render

def index(request):
    # Renders the HTML template and returns it to the client
    return render(request, 'index.html')




'''
    from django.shortcuts import render

def home_view(request):
    # The second argument points to the HTML path relative to the 'templates' folder
    return render(request, 'myapp/home.html')





#from django.shortcuts import render

#from .models import Question


def index(request):
   # latest_question_list = Question.objects.order_by("-pub_date")[:5]
    #context = {"latest_question_list": latest_question_list}
    return render(request, "polls/index.html")


'''
