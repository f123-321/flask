import datetime
import os
import random
import re

from flask import Flask

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BOOK_FILE = os.path.join(BASE_DIR, "war_and_peace.txt")

app = Flask(__name__)

CARS = ["Chevrolet", "Renault", "Ford", "Lada"]

CAT_BREEDS = [
    "корниш-рекс",
    "русская голубая",
    "шотландская вислоухая",
    "мейн-кун",
    "манчкин",
]


def build_word_list_from_file(path: str):
    with open(path, encoding="utf-8") as book:
        text = book.read()
    return re.findall(r"[A-Za-zА-Яа-яЁё]+", text)


WORDS = build_word_list_from_file(BOOK_FILE)


@app.route("/hello_world")
def hello_world():
    return "Привет, мир!"


@app.route("/cars")
def cars():
    return ", ".join(CARS)


@app.route("/cats")
def cats():
    breed = random.choice(CAT_BREEDS)
    return breed


@app.route("/get_time/now")
def get_time_now():
    current_time = datetime.datetime.now()
    return f"Точное время: {current_time}"


@app.route("/get_time/future")
def get_time_future():
    delta = datetime.timedelta(hours=1)
    current_time_after_hour = datetime.datetime.now() + delta
    return f"Точное время через час будет {current_time_after_hour}"


@app.route("/get_random_word")
def get_random_word():
    word = random.choice(WORDS)
    return word


@app.route("/counter")
def counter():
    counter.visits += 1
    return str(counter.visits)


counter.visits = 0


if __name__ == "__main__":
    app.run(debug=True)
