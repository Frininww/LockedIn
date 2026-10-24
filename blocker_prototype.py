import flet as ft
import psutil as psu
from time import monotonic
import asyncio as asy

blocked_apps = {
    "Calculator",
    "Safari",
    "steam_osx",
    "Chess",
}  # Names of processes that are to be blocked from opening (will be changed to a large list, different for Mac OS and Windows)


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
    "start_session": "Начать сессию",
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
    "start_session": "Start the learning session!",
}


def main(page: ft.Page):
    title = ft.Text(value="Welcome to LockedIn!")
    language_select = ft.Text("Choose your language:")
    page.add(title, language_select)

    def russian_chosen(e):
        lang = russian
        title.value = lang["welcome"]
        language_select.value = lang["minutes"]
        page.remove(button_eng, button_rus)
        locked_mode(lang)
        

    def english_chosen(e):
        lang = english
        title.value = lang["welcome"]
        language_select.value = lang["minutes"]
        page.remove(button_eng, button_rus)
        locked_mode(lang)
        

    def locked_mode(lang):
                locked_duration = ft.TextField(label=lang["enter_a_whole_number"], value="")
                page.add(locked_duration)
    
                async def session_start(e):
                    minutes_left = "..."
                    try:
                        minutes = int(locked_duration.value)
                    except ValueError:
                        locked_duration.error = "Enter a whole positive number."
                        page.update()
                        return
                    if minutes <= 0:
                        locked_duration.error = "Enter a whole positive number."
                        page.update()
                        return
                    
                    start_button.disabled = True
    
                    session_duration = minutes * 60
                    if minutes > 0:
                        page.remove(locked_duration)
                        left = ft.Text(f"Time left: {minutes_left} minutes")
                        page.add(left)
                        endtime = monotonic() + session_duration
                        while monotonic() < endtime:
                            time_left = endtime - monotonic()
                            minutes_left = time_left // 60
                            found = False
                            for process in psu.process_iter(["name"]):
                                try:
                                    if process.name() in blocked_apps:
                                        found = True
                                        process.kill()
                                except psu.NoSuchProcess:
                                    continue
                                except psu.AccessDenied:
                                    continue
                            left.value = f"Time left: {minutes_left} minutes"
                            page.update()
                            await asy.sleep(1)
                            page.update()
                        left.value = lang["session_end"]
                        page.update()
    
                start_button = ft.Button(
                    content=lang["start_session"], on_click=session_start
                )
                page.add(start_button)
                page.update()

    button_rus = ft.Button(content="Russian", on_click=russian_chosen)
    button_eng = ft.Button(content="English", on_click=english_chosen)
    page.add(button_rus, button_eng)


ft.run(main)
