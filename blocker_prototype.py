import flet as ft
import psutil as psu
from time import monotonic
import asyncio as asy
from math import ceil
from windows_processes import WINDOWS_PROCESSES

russian = {
    "welcome": "Добро пожаловать в LockedIn!",
    "warning": "Перед началом учебной сессии убедитесь в том, что все отвлекающие приложения закрыты, так как в начале сессии они будут принудительно закрыты. А также данная программа не может быть закрыта до остановки сессии.",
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
    "prep": "Готово к началу.",
    "small_big": "Число должно быть положительным и <720",
}

english = {
    "welcome": "Welcome to LockedIn!",
    "warning": "Make sure to close all distracting apps, that LockedIn could block, as they will be forcefully quit. Also mind that LockedIn can not be closed until the end of the session.",
    "minutes": "\nHow many minutes would you like to study for?",
    "enter_a_whole_number": "Enter a whole number",
    "enter_a_whole_number!": "Enter a positive whole number!",
    "lesson_dur": "The duration of the lesson is {minutes} minutes",
    "s_left": "{time_left:.0f} seconds of studying left",
    "d_app_found": "Distracting process fond, PID:{process.pid}",
    "no_access": "No access, PID:{process.pid}",
    "no_apps_found": "No distractig processes found.",
    "session_end": "Learning session ended!",
    "start_session": "Start the learning session!",
    "prep": "Ready to start.",
    "small_big": "The number should be positive and <720",
}


def main(page: ft.Page):
    page.title = "LockedIn"
    page.window.width = 450
    page.window.height = 410
    page.window.resizable = False
    page.window.maximizable = False

    title = ft.Text(value="Welcome to LockedIn!", size=25)
    language_select = ft.Text("Choose your language:")
    page.add(title, language_select)
    screen = ft.Container()
    page.add(screen)

    def russian_chosen(e):
        lang = russian
        title.value = lang["welcome"]
        page.remove(button_eng, button_rus, language_select)
        locked_mode(lang)

    def english_chosen(e):
        lang = english
        title.value = lang["welcome"]
        page.remove(button_eng, button_rus, language_select)
        locked_mode(lang)

    def locked_mode(lang):
        locked_duration = ft.TextField(label=lang["minutes"], value="")
        left = ft.Text(lang["prep"], size=25)

        async def session_start(e):
            minutes_left = "..."
            try:
                minutes = int(locked_duration.value)
            except ValueError:
                locked_duration.error = lang["enter_a_whole_number!"]
                page.update()
                return
            if minutes <= 0 or minutes >= 720:
                locked_duration.error = lang["small_big"]
                page.update()
                return
            start_button.disabled = True
            session_duration = minutes * 60
            page.window.prevent_close = True
            page.update()
            if minutes > 0 and minutes < 720:
                locked_duration.disabled = True
                locked_duration.error = None
                endtime = monotonic() + session_duration
                while monotonic() < endtime:
                    time_left = ceil(endtime - monotonic())
                    minutes_left = time_left // 60
                    seconds_left = time_left % 60
                    ms_left = f"{minutes_left:02d}:{seconds_left:02d}"
                    left.value = f"Time left: {ms_left}"
                    page.update()
                    for process in psu.process_iter(["name"]):
                        try:
                            if process.name().casefold() in WINDOWS_PROCESSES:
                                process.kill()
                        except psu.NoSuchProcess:
                            continue
                        except psu.AccessDenied:
                            continue
                    await asy.sleep(1)
                left.value = lang["session_end"]
                start_button.disabled = False
                locked_duration.disabled = False
                page.window.prevent_close = False
                page.update()

        start_button = ft.Button(content=lang["start_session"], on_click=session_start)
        c = ft.Column(controls=[locked_duration, left, start_button], spacing=20)
        blocker = ft.Container(
            content=c, padding=20, bgcolor="#1c243d", border_radius=10, width=400
        )
        warning = ft.Text(lang["warning"], color="#FF6B6B")
        main_screen = ft.Column(controls=[warning, blocker], spacing=20)
        screen.content = main_screen
        page.update()

    button_rus = ft.Button(content="Russian", on_click=russian_chosen)
    button_eng = ft.Button(content="English", on_click=english_chosen)
    page.add(button_rus, button_eng)


ft.run(main)
