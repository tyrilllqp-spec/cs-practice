from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


DAYS = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
VISITORS = [42, 55, 61, 58, 76, 33, 18]
COURSES = ["Python", "Английский", "Дизайн", "Робототехника"]
STUDENTS = [34, 21, 17, 28]
TRAVEL_MINUTES = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])
STUDY_HOURS = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
TEST_SCORE = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]


def draw_library(ax):
    ax.plot(DAYS, VISITORS, marker="o", color="#285d9b")
    ax.set(title="Посещения библиотеки за неделю",
           xlabel="День недели", ylabel="Посетители, чел.")
    ax.grid(alpha=0.35)


def draw_courses(ax):
    bars = ax.bar(COURSES, STUDENTS, color="#357c73")
    ax.bar_label(bars, padding=3)
    ax.set(title="Запись на факультативы",
           xlabel="Факультатив", ylabel="Студенты, чел.", ylim=(0, 40))


def save_chart(fig, path):
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)


def main():
    charts = Path(__file__).resolve().parent / "charts"
    charts.mkdir(exist_ok=True)

    fig, ax = plt.subplots(figsize=(7, 4))
    draw_library(ax)
    save_chart(fig, charts / "01_library.png")

    fig, ax = plt.subplots(figsize=(7, 4))
    draw_courses(ax)
    save_chart(fig, charts / "02_courses.png")

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.set_axisbelow(True)
    ax.hist(TRAVEL_MINUTES, bins=6, color="#547fa7", edgecolor="white")
    ax.set(title="Время на дорогу до университета",
           xlabel="Время, мин", ylabel="Число студентов")
    ax.grid(axis="y", alpha=0.35)
    save_chart(fig, charts / "03_travel_time.png")

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.scatter(STUDY_HOURS, TEST_SCORE, s=70, alpha=0.7, color="#924c73")
    ax.set(title="Подготовка и результат теста",
           xlabel="Подготовка, часы", ylabel="Баллы")
    save_chart(fig, charts / "04_study_score.png")

    fig, axes = plt.subplots(1, 2, figsize=(12, 4), layout="constrained")
    draw_library(axes[0])
    draw_courses(axes[1])
    fig.suptitle("Данные студенческого кампуса")
    save_chart(fig, charts / "05_two_panels.png")


if __name__ == "__main__":
    main()
