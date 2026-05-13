class AirplaneData():
    """Класс информации о самолёте"""
    def __init__(self, id, country_of_registration, call_sign, ground_speed, altitude, on_ground_status):
        self.__id = id
        self.__country_of_registration = country_of_registration
        self.__call_sign = call_sign
        self.__ground_speed = ground_speed
        self.__altitude = altitude
        self.__on_ground_status = on_ground_status

    def speed_comparison(self, other):
        if not isinstance(other, AirplaneData):
            raise ValueError("Для сравнения нужны объекты одного класса AirplaneData")
        else:
            if self.__on_ground_status is False and other.__on_ground_status is False:
                if self.__ground_speed > other.__ground_speed:
                    print(f'Самолёт с бОльшей скоростью ID: {self.__id}')
                    return [self]
                elif self.__ground_speed < other.__ground_speed:
                    print(f'Самолёт с бОльшей скоростью ID: {other.__id}')
                    return [other]
                else:
                    print(f'Самолёты имеют одинаковую скорость')
                    return [self, other]
            elif self.__on_ground_status is True and other.__on_ground_status is False:
                print(f'Самолёт с бОльшей скоростью ID: {other.__id}')
                return [other]
            elif self.__on_ground_status is False and other.__on_ground_status is True:
                print(f'Самолёт с бОльшей скоростью ID: {self.__id}')
                return [self]
            else:
                print('Самолёты на земле')
                return [self, other]

    def altitude_comparison(self, other):
        if not isinstance(other, AirplaneData):
            raise ValueError("Для сравнения нужны объекты одного класса AirplaneData")
        else:
            if self.__altitude > other.__altitude:
                print(f'Самолёт с бОльшей высотой ID: {self.__id}')
                return [self]
            elif self.__altitude < other.__altitude:
                print(f'Самолёт с бОльшей высотой ID: {other.__id}')
                return [other]
            else:
                print('Самолёты на одинаковой высоте')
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
        airplane_dict = {'ID': self.__id, 'call_sign': self.__call_sign, 'registration_country': self.__country_of_registration, 'flight_parameters':{'ground_speed': self.__ground_speed,'altitude': self.__altitude, 'on_ground_status': self.__on_ground_status}}
        return airplane_dict


# airplane1 = AirplaneData('Canada', '123', 1000, 10000, False)
# airplane2 = AirplaneData('Canada', '124', 900, 11000, False)
#
# print(airplane1.speed_comparison(airplane2)[0].call_sign)
# print(airplane1.altitude_comparison(airplane2)[0].call_sign)
# print(airplane1.airplane_to_dict())