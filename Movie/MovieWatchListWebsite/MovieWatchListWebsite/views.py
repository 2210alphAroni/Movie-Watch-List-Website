from django.shortcuts import render,redirect
from django.http import JsonResponse
from moviesinfo.models import Watchlist,WatchListinfo
import requests
from django.conf import settings
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt


def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 != password2:
            messages.error(request, "Passwords do not match")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect('register')

        user = User.objects.create_user(username=username, email=email, password=password1)
        user.save()
        messages.success(request, "Account created successfully! Please Login!")
        return redirect('login')

    return render(request, 'register.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('/')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully!")
    return redirect('login')

@login_required(login_url='register')
def delete_account_view(request):
    if request.method == "POST":
        user = request.user
        user.delete()
        messages.success(request, "Your account has been permanently deleted.")
        return redirect("register")
    return render(request, "delete.html")



TMDB_API_KEY = settings.TMDB_API_KEY


@login_required(login_url='login')
def homepage(request):
    watched = WatchListinfo.objects.filter(user=request.user, watched=True)
    unwatched = WatchListinfo.objects.filter(user=request.user, watched=False)
    return render(request, "index.html", {"watched": watched, "unwatched": unwatched})


def movie_suggestions(request):
    query = request.GET.get("q", "").strip()
    if not query:
        return JsonResponse({"movies": []})

    movies = []
    for lang in ["hi", "bn", "en"]:
        url = f"https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={query}&language={lang}"
        res = requests.get(url)
        data = res.json()
        for m in data.get("results", [])[:4]:
            movies.append({
                "title": m.get("title"),
                "year": m.get("release_date", "")[:4],
                "poster": f"https://image.tmdb.org/t/p/w92{m['poster_path']}" if m.get("poster_path") else "",
            })

    seen = set()
    unique = []
    for m in movies:
        if m["title"] not in seen:
            seen.add(m["title"])
            unique.append(m)
    return JsonResponse({"movies": unique[:15]})


@login_required
@csrf_exempt  # to allow JS fetch to post
def update_movie(request):
    if request.method == 'POST':
        movie_id = request.POST.get('id')
        title = request.POST.get('title')
        year = request.POST.get('year')
        poster = request.POST.get('poster')

        try:
            movie = WatchListinfo.objects.get(id=movie_id, user=request.user)
            movie.title = title
            movie.year = year
            movie.poster = poster
            movie.save()
            return JsonResponse({'status': 'success'})
        except WatchListinfo.DoesNotExist:
            return JsonResponse({'status': 'not found'})
    return JsonResponse({'status': 'error'})


@login_required
def add_to_watchlist(request):
    title = request.GET.get("title")
    year = request.GET.get("year")
    poster = request.GET.get("poster")

    if not title:
        return JsonResponse({"status": "error", "message": "No title provided"})

    movie, created = WatchListinfo.objects.get_or_create(
        user=request.user,
        title=title,
        defaults={"year": year, "poster": poster}
    )

    if created:
        return JsonResponse({"status": "added"})
    return JsonResponse({"status": "exists"})


@login_required
def toggle_watch_status(request):
    title = request.GET.get("title")
    movie = WatchListinfo.objects.filter(user=request.user, title=title).first()

    if movie:
        movie.watched = not movie.watched
        movie.save()
        return JsonResponse({"status": "updated", "watched": movie.watched})

    return JsonResponse({"status": "not found"})


@login_required(login_url='login')
def clear_watchlist(request):
    if request.method == "POST":
        WatchListinfo.objects.filter(user=request.user).delete()
        return JsonResponse({'status': 'cleared'})
    return JsonResponse({'status': 'error'})

@login_required
def profile_view(request):
    user = request.user
    return render(request, "profile.html", {"user": user})



