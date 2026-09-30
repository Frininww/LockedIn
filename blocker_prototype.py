# The project is in russian as for this version.

import psutil as psu
from time import sleep, monotonic

russian = {
    "welcome": "Добро пожаловть в LockedIn! Перед началом учебной сессии убедитесь в том, что все отвлекающие приложения закрыты, так как в начале сессии они будут принудительно закрыты.",
    "minutes": "\nСколько минут заниматься?",
    "enter_a_whole_number": "Введите целое число ",
    "enter_a_whole_number!": "Введите целое, положительное число!",
    "lesson_dur": "Длительность урока - {minutes} минут",
    "s_left": "Осталось {time_left:.0f} секунд работы",
    "d_app_found": "Найдено нежелательное приложение, его PID - {process.pid}",
    "no_access": "Нет доступа к процессу PID: {process.pid}",
    "no_apps_found": "Нежелательные приложения не найдены.",
    "session_end": "Сессия завершена!",
}

english = {
    "welcome": "Welcome to LockedIn! Make sure to close all distrcting apps, that LockedIn could block, as they will be force-quitted",
    "minutes": "\nHow long do you want to study (in minutes?)",
    "enter_a_whole_number": "Enter a whole number",
    "enter_a_whole_number!": "Enter a positive whole number!",
    "lesson_dur": "The duration of the lesson is {minutes} minutes",
    "s_left": "{time_left:.0f} seconds of studying left",
    "d_app_found": "Distracting process fond, PID:{process.pid}",
    "no_access": "No access, PID:{process.pid}",
    "no_apps_found": "No distractig processes found.",
    "session_end": "Learning session ended!",
}

blocked_apps = {
    "Calculator",
    "Safari",
    "steam_osx",
    "Chess",
}  # Names of processes that are to be blocked from opening (will be changed to a large list, different for Mac OS and Windows)


def lang():
    print("Welcome to LockedIn!\n Please choose your language:\n\nENG\nRU\n")
    while True:
        answer = input()
        if answer.strip().upper() in ("RU", "ENG"):
            return answer.strip().upper()
        else:
            print("Choose one of the options listed.")


def locked_mode(
    text,
):  # This function is responsible for setting the duration of a learning session.
    print(text["welcome"])
    print(text["minutes"])
    while True:
        try:
            minutes = int(input(text["enter_a_whole_number"]))
            if minutes <= 0:
                print(text["enter_a_whole_number!"])
            else:
                print(text["lesson_dur"].format(minutes=minutes))
                return minutes * 60
        except ValueError:
            print(text["enter_a_whole_number!"])


def blocker(
    session_duration, text
):  # This function is responsible for blocking any attempts of opening a blocked program.
    pf = None
    end_time = monotonic() + session_duration
    while monotonic() < end_time:
        time_left = end_time - monotonic()
        found = False
        print(text["s_left"].format(time_left=time_left))
        for process in psu.process_iter(["name"]):
            try:
                if process.name() in blocked_apps:
                    found = True
                    process.kill()
                    print(text["d_app_found"].format(process=process))
                    # break
            except psu.NoSuchProcess:
                continue
            except psu.AccessDenied:
                print(text["no_access"].format(process=process))
                continue
        if found == False:
            if pf != False:
                print(text["no_apps_found"])
        pf = found
        sleep(1)
        # time_left -= 1
    print(text["session_end"])


language = lang()
if language == "RU":
    text = russian
elif language == "ENG":
    text = english
blocker(locked_mode(text), text)
