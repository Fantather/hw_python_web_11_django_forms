from django.http import Http404, HttpRequest
from django.shortcuts import render, redirect
from .forms import FilmForm
from .models import Film, film_repo
from .services import save_poster

# Create your views here.
def index(request:HttpRequest):
    films = film_repo.get_all()
    return render(request, "index.html", {"films": films})

def manage_film(request: HttpRequest):
    if request.method == "POST":
        form = FilmForm(request.POST, request.FILES)
        if form.is_valid():
            poster_file = request.FILES.get('poster')
            poster_url = save_poster(poster_file)

            film_data = form.cleaned_data
            film_data.pop('poster', None)
            film_data['poster_url'] = poster_url

            new_film = Film(**film_data)
            film_repo.add(new_film)

            return redirect('film_details', film_id=new_film.id)
    else:
        form = FilmForm()
    
    return render(request, "form.html", {"form": form})

def film_details(request:HttpRequest, film_id:int):
    film = film_repo.get_by_id(film_id)
    if not film:
        raise Http404("Film entity not found")
    return render(request, "details.html", {"film": film})