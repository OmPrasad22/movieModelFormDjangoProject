from django.shortcuts import render, redirect
from movieApp.models import Movie
from movieApp.forms import MovieForm

# Create your views here.
def index(request):
    return render(request, 'movieApp/index.html')

def listMovies(request):
    movieList = Movie.objects.all()
    return render(request, 'movieApp/listMovies.html', {'movies':movieList})

def addMovie(request):
    movie = MovieForm()
    if request.method == 'POST':
        movie = MovieForm(request.POST)
        if movie.is_valid():
            movie.save()
        return redirect('/')
    return render(request, 'movieApp/addMovie.html', {'movie':movie})