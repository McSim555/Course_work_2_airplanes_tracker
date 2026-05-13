from abc import ABC, abstractmethod


class FileWork(ABC):
    """Абстрактный класс для работы с файлами"""

    @abstractmethod
    def add_airplane_to_file(self, airplanes):
        pass

    @abstractmethod
    def get_airplane_info_from_file(self, id_to_find):
        pass

    @abstractmethod
    def del_airplane_info_from_file(self, id_to_delete):
        pass
