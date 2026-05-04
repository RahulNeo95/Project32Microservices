import requests
from django.shortcuts import render, redirect
from django.contrib import messages

ACCOUNTS_API = "http://accounts_service:8001/api/accounts"
BLOG_API = "http://blog_service:8002/api/posts/"

def get_headers(request):
    token = request.COOKIES.get('access_token')
    if token:
        return {'Authorization': f'Bearer {token}'}
    return {}

def signup_view(request):
    if request.method == 'POST':
        data = request.POST.dict()
        response = requests.post(f"{ACCOUNTS_API}/signup/", data=data)
        if response.status_code == 201:
            messages.success(request, "Account created successfully. Please log in.")
            return redirect('login')
        else:
            messages.error(request, "Failed to create account.")
    return render(request, 'signup.html')

def login_view(request):
    if request.method == 'POST':
        data = request.POST.dict()
        response = requests.post(f"{ACCOUNTS_API}/login/", data=data)
        if response.status_code == 200:
            tokens = response.json()
            redirect_res = redirect('post_list')
            redirect_res.set_cookie('access_token', tokens['access'])
            redirect_res.set_cookie('refresh_token', tokens['refresh'])
            return redirect_res
        else:
            messages.error(request, "Invalid credentials.")
    return render(request, 'login.html')

def logout_view(request):
    redirect_res = redirect('login')
    redirect_res.delete_cookie('access_token')
    redirect_res.delete_cookie('refresh_token')
    return redirect_res

def post_list_view(request):
    headers = get_headers(request)
    if not headers:
        return redirect('login')

    response = requests.get(BLOG_API, headers=headers)
    if response.status_code == 200:
        posts = response.json()
    elif response.status_code == 401:
        return redirect('login')
    else:
        posts = []

    return render(request, 'post_list.html', {'posts': posts})

def post_create_view(request):
    headers = get_headers(request)
    if not headers:
        return redirect('login')

    if request.method == 'POST':
        data = request.POST.dict()
        response = requests.post(BLOG_API, data=data, headers=headers)
        if response.status_code == 201:
            return redirect('post_list')
        else:
            messages.error(request, "Failed to create post.")
    
    return render(request, 'post_form.html')

def post_delete_view(request, pk):
    headers = get_headers(request)
    if not headers:
        return redirect('login')

    if request.method == 'POST':
        response = requests.delete(f"{BLOG_API}{pk}/", headers=headers)
        if response.status_code == 204:
            return redirect('post_list')
        else:
            messages.error(request, "Failed to delete post.")
    return redirect('post_list')
