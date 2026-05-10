from abc import ABC, abstractmethod

class FileWork(ABC):

    @abstractmethod
    def add_airplane_to_file(self):
        pass

    @abstractmethod
    def get_airplane_info_from_file(self):
        pass

    @abstractmethod
    def del_airplane_info_from_file(self):
        pass