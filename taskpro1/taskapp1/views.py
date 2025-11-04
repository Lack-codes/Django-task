from django.shortcuts import render,HttpResponse
# Create your views here.
def register_from(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        mail  = request.POST.get('name')
        age = request.POST.get('name')
        city = request.POST.get('name')
        request.session['user_name'] = name
        request.session['user_mail'] = mail
        request.session['user_age'] = age
        request.session['user_city'] = city
    return render(request,'reg.html')   
def show_details(request):
    User_name = request.session.get('user_name')
    User_mail = request.session.get('user_mail')
    User_age = request.session.get('user_age')
    User_city = request.session.get('user_city')
    return render(request,'show.html',{'User_name': User_name,'User_mail':User_mail, 'User_age': User_age,'User_city':User_city})
        
