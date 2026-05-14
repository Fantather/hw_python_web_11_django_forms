from itertools import count
from datetime import date
from typing import Dict, List

ID_GENERATOR = count(1)

# Create your models here.
class Film():
    id:int
    title:str
    description:str
    creation_date:date
    poster_url:str
    country:str

    def __init__(self, title:str, description:str, creation_date:date, poster_url:str, country:str) -> None:
        self.id = next(ID_GENERATOR)
        self.title = title
        self.description = description
        self.creation_date = creation_date
        self.poster_url = poster_url
        self.country = country

class FilmRepository():
    __films:Dict[int, Film]

    def __init__(self) -> None:
        self.__films = {}

    def add(self, new_film:Film) -> None:
        self.__films[new_film.id] = new_film

    def get_all(self) -> List[Film]:
        return list(self.__films.values())
    
    def get_by_id(self, film_id:int) -> Film|None:
        return self.__films.get(film_id, None)


film_repo = FilmRepository()

# Генерация 5 элементов
data_set = [
    ("Inception", "A thief who steals corporate secrets through use of dream-sharing technology.", date(2010, 7, 16), "https://placehold.co/600x400?text=No+Poster", "USA"),
    ("The Matrix", "A computer hacker learns from mysterious rebels about the true nature of his reality.", date(1999, 3, 31), "https://placehold.co/600x400?text=No+Poster", "USA"),
    ("Interstellar", "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.", date(2014, 11, 7), "https://placehold.co/600x400?text=No+Poster", "USA"),
    ("Parasite", "Greed and class discrimination threaten the newly formed symbiotic relationship.", date(2019, 5, 30), "https://placehold.co/600x400?text=No+Poster", "South Korea"),
    ("Stalker", "A guide leads two men through an area known as the Zone to find a room that grants wishes.", date(1979, 5, 25), "https://placehold.co/600x400?text=No+Poster", "USSR")
]

for title, desc, c_date, path, country in data_set:
    film_repo.add(Film(
        title=title,
        description=desc,
        creation_date=c_date,
        poster_url=path,
        country=country
    ))