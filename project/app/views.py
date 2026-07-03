from django.shortcuts import render
from .models import course,student
from django.http import HttpResponse

# Create your views here.
def home(request):
    data =course.objects.all()#query set
    return render(request, 'home.html',{'data':data})
def form(request):
    if request.method=="POST":
        print(request.POST)
        name=request.POST.get('name')
        age=request.POST.get('age')
        address=request.POST.get('address')
        email=request.POST.get('email')
        # Save the data to the database
        student.objects.create(name=name, age=age, address=address, email=email)
        return HttpResponse("From data has been submitted successfully!")
    return render(request,'form.html')

def imageuploder(request):
    if request.method == 'POST' and request.FILES.get('image'):  # Check if the request is POST and an image file is uploaded
        Title = request.POST.get('title')
        Image = request.FILES.get('image')  # Use request.FILES to get the uploaded file
        Price = request.POST.get('price')  # Get the price from the form data
        desc= request.POST.get('desc')  # Get the description from the form data
        # Save the data to the database
        course.objects.create(title=Title, image=Image, price=Price, desc=desc)
        return HttpResponse("Image has been uploaded successfully!")
    

    return render(request,'imageuploder.html')
def comments(request):
    total=''
    count=''
    if request.method == "POST":
        count = request.POST['comments']  # Get the input from the form
        # Process the word count logic here
        word=count.split()  # Split the input into words
        total = len(word)  # Calculate the total number of words
    return render(request,'comments.html',{'total': total, 'sentance': count})


