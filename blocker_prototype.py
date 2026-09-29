# The project is in russian as for this version.

import psutil as psu
from time import sleep, monotonic

blocked_apps = {
    "Calculator",
    "Safari",
    "steam_osx",
    "Chess",
}  # Names of processes that are to be blocked from opening (will be changed to a large list, different for Mac OS and Windows)


def locked_mode():  # This function is responsible for setting the duration of a learning session.
    print(
        "Добро пожаловть в LockedIn! Перед началом учебной сессии убедитесь в том, что все отвлекающие приложения закрыты, так как в начале сессии они будут принудительно закрыты."
    )
    print("\nСколько минут заниматься?", end=" ")
    while True:
        try:
            minutes = int(input("Введите целое число "))
            if minutes <= 0:
                print("Введите целое, положительное число!")
            else:
                print(f"Длительность урока - {minutes} минут")
                return minutes * 60
        except ValueError:
            print("Введите целое положительное число")


def blocker(
    session_duration,
):  # This function is responsible for blocking any attempts of opening a blocked program.
    pf = None
    end_time = monotonic() + session_duration
    while monotonic() < end_time:
        time_left = end_time - monotonic()
        found = False
        print(f"Осталось {time_left:.0f} секунд работы")
        for process in psu.process_iter(["name"]):
            try:
                if process.name() in blocked_apps:
                    found = True
                    process.kill()
                    print(f"Найдено нежелательное приложение, его PID - {process.pid}")
                    # break
            except psu.NoSuchProcess:
                continue
            except psu.AccessDenied:
                print(f"Нет доступа к процессу PID: {process.pid}")
                continue
        if found == False:
            if pf != False:
                print("Нежелательные приложения не найдены.")
        pf = found
        sleep(1)
        # time_left -= 1
    print("Сессия завершена!")


duration = locked_mode()
blocker(duration)
