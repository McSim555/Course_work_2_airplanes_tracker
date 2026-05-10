class AirplaneData():
    """Класс информации о самолёте"""
    def __init__(self, country_of_registration, call_sign, ground_speed, altitude, on_ground_status):
        self.country_of_registration = country_of_registration
        self.call_sign = call_sign
        self.ground_speed = ground_speed
        self.altitude = altitude
        self.on_ground_status = on_ground_status

    def speed_comparison(self, other):
        if not isinstance(other, AirplaneData):
            raise ValueError("Для сравнения нужны объекты одного класса AirplaneData")
        else:
            if self.on_ground_status is False and other.on_ground_status is False:
                if self.ground_speed > other.ground_speed:
                    return [self]
                elif self.ground_speed < other.ground_speed:
                    return [other]
                else:
                    return [self, other]
            elif self.on_ground_status is True and other.on_ground_status is False:
                return [other]
            elif self.on_ground_status is False and other.on_ground_status is True:
                return [self]
            else:
                return [self, other]

    def altitude_comparison(self, other):
        if not isinstance(other, AirplaneData):
            raise ValueError("Для сравнения нужны объекты одного класса AirplaneData")
        else:
            if self.altitude > other.altitude:
                return [self]
            elif self.altitude < other.altitude:
                return [other]
            else:
                return [self, other]

airplane1 = AirplaneData('Canada', '123', 1000, 10000, False)
airplane2 = AirplaneData('Canada', '124', 900, 11000, False)

# print(airplane1.speed_comparison(airplane2)[0].call_sign)
# print(airplane1.altitude_comparison(airplane2)[0].call_sign)