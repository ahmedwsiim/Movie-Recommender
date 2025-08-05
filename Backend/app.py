from fastapi import FastAPI
import random

app = FastAPI()

# Dummy movie dataset
movies = {
    "Iron Man": ["Iron Man 2", "Iron Man 3", "The Avengers"],
    "Captain America: The First Avenger": ["Captain America: The Winter Soldier", "Captain America: Civil War", "Avengers: Endgame"],
    "Thor": ["Thor: The Dark World", "Thor: Ragnarok", "Thor: Love and Thunder"],
    "The Avengers": ["Avengers: Age of Ultron", "Avengers: Infinity War", "Avengers: Endgame"],
    "Guardians of the Galaxy": ["Guardians of the Galaxy Vol. 2", "Avengers: Infinity War", "Guardians of the Galaxy Vol. 3"],
    "Black Panther": ["Avengers: Infinity War", "Avengers: Endgame", "Black Panther: Wakanda Forever"],
    "Doctor Strange": ["Thor: Ragnarok", "Avengers: Infinity War", "Doctor Strange in the Multiverse of Madness"],
    "Spider-Man: Homecoming": ["Spider-Man: Far From Home", "Spider-Man: No Way Home", "Avengers: Infinity War"],
    "Ant-Man": ["Ant-Man and the Wasp", "Avengers: Endgame", "Ant-Man and the Wasp: Quantumania"],
    "Captain Marvel": ["Avengers: Endgame", "The Marvels", "Secret Invasion"],
    "Eternals": ["Avengers: Secret Wars", "Avengers: Kang Dynasty", "Shang-Chi and the Legend of the Ten Rings"],
    "Shang-Chi and the Legend of the Ten Rings": ["Avengers: Kang Dynasty", "Avengers: Secret Wars", "Doctor Strange in the Multiverse of Madness"],
    "Deadpool & Wolverine": ["Avengers: Kang Dynasty", "Avengers: Secret Wars", "X-Men (future MCU)"],
    "Avengers: Kang Dynasty": ["Avengers: Secret Wars", "Doctor Strange 3", "Fantastic Four"],
    "Avengers: Secret Wars": ["Doctor Strange 3", "X-Men (MCU)", "Fantastic Four"],
    "Fantastic Four": ["Avengers: Kang Dynasty", "Avengers: Secret Wars", "Doctor Doom (future MCU)"]
}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/recommend")
def recommend(movie: str):
    if movie not in movies:
        return {"recommendations": random.sample(list(movies.keys()), 2)}
    return {"recommendations": movies[movie]}
