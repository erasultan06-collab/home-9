from abc import ABC, abstractmethod

# ===== Абстрактный компонент =====
class FileSystemComponent(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def display(self, indent=""):
        pass

    @abstractmethod
    def get_size(self):
        pass


# ===== Лист (Файл) =====
class File(FileSystemComponent):
    def __init__(self, name, size):
        super().__init__(name)
        self.size = size

    def display(self, indent=""):
        print(f"{indent}- Файл: {self.name} ({self.size} КБ)")

    def get_size(self):
        return self.size


# ===== Компоновщик (Папка) =====
class Directory(FileSystemComponent):
    def __init__(self, name):
        super().__init__(name)
        self.components = []

    def add_component(self, component):
        if component not in self.components:
            self.components.append(component)
            print(f"Добавлено: {component.name} в {self.name}")
        else:
            print(f"Компонент уже существует в папке: {self.name}")

    def remove_component(self, component):
        if component in self.components:
            self.components.remove(component)
            print(f"Удалено: {component.name} из {self.name}")
        else:
            print(f"Компонент не найден в {self.name}")

    def display(self, indent=""):
        print(f"{indent}[Папка] {self.name}")
        for c in self.components:
            c.display(indent + "  ")

    def get_size(self):
        return sum(c.get_size() for c in self.components)


# ===== Клиентский код =====
if __name__ == "__main__":
    root = Directory("Root")
    docs = Directory("Documents")
    pics = Directory("Pictures")

    file1 = File("resume.docx", 120)
    file2 = File("photo.jpg", 340)
    file3 = File("song.mp3", 5000)

    docs.add_component(file1)
    pics.add_component(file2)
    root.add_component(docs)
    root.add_component(pics)
    root.add_component(file3)

    print("\n📂 Структура файловой системы:")
    root.display()

    print(f"\n📊 Общий размер папки Root: {root.get_size()} КБ")
