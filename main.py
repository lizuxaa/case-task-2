"""
Кейс-задача №2
Тестовая программа, демонстрирующая работу методов
базового и производного классов (наследование, переопределение методов,
вызов метода базового класса через super(), полиморфизм).
"""


class Vehicle:
    """Базовый класс — транспортное средство."""

    def __init__(self, brand: str, max_speed: int):
        self.brand = brand
        self.max_speed = max_speed

    def info(self) -> str:
        """Метод базового класса."""
        return f"Транспортное средство: {self.brand}, макс. скорость: {self.max_speed} км/ч"

    def move(self) -> str:
        """Метод базового класса."""
        return f"{self.brand} едет по дороге."


class Car(Vehicle):
    """Производный класс — автомобиль (наследует Vehicle)."""

    def __init__(self, brand: str, max_speed: int, doors: int):
        super().__init__(brand, max_speed)  # вызов конструктора базового класса
        self.doors = doors

    def info(self) -> str:
        """Переопределённый метод: дополняет информацию базового класса."""
        base_info = super().info()  # вызов метода базового класса
        return f"{base_info}, количество дверей: {self.doors}"

    def open_trunk(self) -> str:
        """Метод, существующий только в производном классе."""
        return f"{self.brand}: багажник открыт."


class ElectricCar(Car):
    """Ещё один уровень наследования — электромобиль (наследует Car)."""

    def __init__(self, brand: str, max_speed: int, doors: int, battery_kwh: int):
        super().__init__(brand, max_speed, doors)
        self.battery_kwh = battery_kwh

    def move(self) -> str:
        """Переопределение метода move() базового класса Vehicle."""
        return f"{self.brand} едет тихо на электротяге (заряд батареи {self.battery_kwh} кВт*ч)."

    def info(self) -> str:
        base_info = super().info()  # вызов info() класса Car -> Vehicle
        return f"{base_info}, батарея: {self.battery_kwh} кВт*ч"


def demo():
    print("=== Базовый класс ===")
    v = Vehicle("Generic Vehicle", 120)
    print(v.info())
    print(v.move())

    print("\n=== Производный класс Car ===")
    car = Car("Toyota Camry", 210, 4)
    print(car.info())          # переопределённый метод
    print(car.move())          # унаследованный метод базового класса
    print(car.open_trunk())    # метод только производного класса

    print("\n=== Производный класс ElectricCar (второй уровень наследования) ===")
    ecar = ElectricCar("Tesla Model 3", 250, 4, 75)
    print(ecar.info())
    print(ecar.move())         # своя версия move()
    print(ecar.open_trunk())   # унаследован от Car

    print("\n=== Полиморфизм: один и тот же вызов, разное поведение ===")
    vehicles = [v, car, ecar]
    for item in vehicles:
        print(f"- {item.move()}")

    print("\n=== Проверка isinstance / issubclass ===")
    print(f"ecar — экземпляр Vehicle? {isinstance(ecar, Vehicle)}")
    print(f"ElectricCar — подкласс Car? {issubclass(ElectricCar, Car)}")


if __name__ == "__main__":
    demo()