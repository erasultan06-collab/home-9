# ===== Подсистемы =====

class TV:
    def on(self):
        print("Телевизор включен.")
    def off(self):
        print("Телевизор выключен.")
    def set_channel(self, channel):
        print(f"Канал переключен на {channel}.")

class AudioSystem:
    def on(self):
        print("Аудиосистема включена.")
    def off(self):
        print("Аудиосистема выключена.")
    def set_volume(self, level):
        print(f"Громкость установлена на {level}.")

class DVDPlayer:
    def on(self):
        print("DVD-проигрыватель включен.")
    def off(self):
        print("DVD-проигрыватель выключен.")
    def play(self):
        print("Воспроизведение фильма...")
    def pause(self):
        print("Фильм на паузе.")
    def stop(self):
        print("Воспроизведение остановлено.")

class GameConsole:
    def on(self):
        print("Игровая консоль включена.")
    def start_game(self, game):
        print(f"Запуск игры: {game}")


# ===== Фасад =====

class HomeTheaterFacade:
    def __init__(self, tv, audio, dvd, console):
        self.tv = tv
        self.audio = audio
        self.dvd = dvd
        self.console = console

    def watch_movie(self):
        print("\n🎬 --- Подготовка к просмотру фильма ---")
        self.tv.on()
        self.audio.on()
        self.dvd.on()
        self.audio.set_volume(5)
        self.dvd.play()

    def listen_music(self):
        print("\n🎵 --- Режим прослушивания музыки ---")
        self.tv.on()
        self.audio.on()
        self.audio.set_volume(4)
        print("Телевизор настроен на аудиовход.")

    def play_game(self, game):
        print("\n🎮 --- Режим игры ---")
        self.tv.on()
        self.audio.on()
        self.console.on()
        self.audio.set_volume(6)
        self.console.start_game(game)

    def shutdown(self):
        print("\n🔌 --- Выключение системы ---")
        self.dvd.stop()
        self.dvd.off()
        self.audio.off()
        self.tv.off()

    def set_volume(self, level):
        self.audio.set_volume(level)


# ===== Клиентский код =====
if __name__ == "__main__":
    tv = TV()
    audio = AudioSystem()
    dvd = DVDPlayer()
    console = GameConsole()

    home = HomeTheaterFacade(tv, audio, dvd, console)

    home.watch_movie()
    home.set_volume(7)
    home.play_game("GTA V")
    home.listen_music()
    home.shutdown()
