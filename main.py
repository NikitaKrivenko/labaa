from f_numpy import numpy_stats
from f_pandas import pandas_table
from f_colorama import colorama_print
from f_pyfiglet import pyfiglet_banner
from f_tqdm import tqdm_progress
from f_faker import faker_person
from f_dateutil import dateutil_add_months
from f_yaml import yaml_dump
from f_humanize import humanize_size
from f_emoji import emoji_convert
from f_random import random_choice
from f_math import math_circle
from f_datetime import datetime_now
from f_json import json_pretty
from f_statistics import statistics_median


def main():
    print(pyfiglet_banner("Lab 4"))
    colorama_print("=== Сторонні бібліотеки ===")

    nums, mean = numpy_stats()
    print("numpy:", nums, "середнє =", mean)

    people = [{"name": "Олег", "age": 30}, {"name": "Ірина", "age": 22}, {"name": "Андрій", "age": 27}]
    print("pandas:\n", pandas_table(people))

    tqdm_progress()

    person = faker_person()
    print("faker:", person)
    print("yaml:\n" + yaml_dump(person))

    print("dateutil:", dateutil_add_months("2026-12-14", 3))
    print("humanize:", humanize_size(5_300_000))
    print("emoji:", emoji_convert("Лаба готова :thumbs_up: :fire:"))

    colorama_print("=== Вбудовані бібліотеки ===")
    print("random:", random_choice(["a", "b", "c"]))
    print("math:", round(math_circle(5), 2))
    print("datetime:", datetime_now())
    print("json:\n" + json_pretty(person))
    print("statistics:", statistics_median(nums))


if __name__ == "__main__":
    main()
