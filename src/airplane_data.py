class AirplaneData:
    """Класс информации о самолёте"""

    def __init__(self, id: str, country_of_registration: str, call_sign: str, ground_speed: float, altitude: float, on_ground_status: bool):
        self.__id = id
        self.__country_of_registration = country_of_registration
        self.__call_sign = call_sign
        self.__ground_speed = ground_speed
        self.__altitude = altitude
        self.__on_ground_status = on_ground_status

    def speed_comparison(self, other):
        """Функция сравнения двух самолётов по скорости"""
        if not isinstance(other, AirplaneData):
            raise ValueError("Для сравнения нужны объекты одного класса AirplaneData")
        else:
            if self.__on_ground_status is False and other.__on_ground_status is False:
                if self.__ground_speed > other.__ground_speed:
                    print(f"Самолёт с бОльшей скоростью ID: {self.__id}\n")
                    return [self]
                elif self.__ground_speed < other.__ground_speed:
                    print(f"Самолёт с бОльшей скоростью ID: {other.__id}\n")
                    return [other]
                else:
                    print("Самолёты имеют одинаковую скорость")
                    return [self, other]
            elif self.__on_ground_status is True and other.__on_ground_status is False:
                print(f"Самолёт с бОльшей скоростью ID: {other.__id}\n")
                return [other]
            elif self.__on_ground_status is False and other.__on_ground_status is True:
                print(f"Самолёт с бОльшей скоростью ID: {self.__id}\n")
                return [self]
            else:
                print("Самолёты на земле")
                return [self, other]

    def altitude_comparison(self, other):
        """Функция сравнения двух самолётов по высоте"""
        if not isinstance(other, AirplaneData):
            raise ValueError("Для сравнения нужны объекты одного класса AirplaneData")
        else:
            if self.__altitude > other.__altitude:
                print(f"Самолёт с бОльшей высотой ID: {self.__id}\n")
                return [self]
            elif self.__altitude < other.__altitude:
                print(f"Самолёт с бОльшей высотой ID: {other.__id}\n")
                return [other]
            else:
                print("Самолёты на одинаковой высоте")
                return [self, other]

    @property
    def on_ground_status(self):
        return self.__on_ground_status

    @property
    def call_sign(self):
        return self.__call_sign

    @property
    def country_of_registration(self):
        return self.__country_of_registration

    @property
    def id(self):
        return self.__id

    def airplane_to_dict(self):
        """Возвращает объект в виде словаря"""
        airplane_dict = {
            "ID": self.__id,
            "call_sign": self.__call_sign,
            "registration_country": self.__country_of_registration,
            "flight_parameters": {
                "ground_speed": self.__ground_speed,
                "altitude": self.__altitude,
                "on_ground_status": self.__on_ground_status,
            },
        }
        return airplane_dict

