from typing import Any
from abc import ABC, abstractmethod

class Component(ABC):
    """
    Базовый интерфейс Компонента определяет поведение, которое изменяется
    декораторами.
    """
    @abstractmethod
    def operation(self) -> Any:
        pass

class Decorator(Component):
    """
    Базовый класс Декоратора следует тому же интерфейсу, что и другие
    компоненты. Основная цель этого класса - определить интерфейс обёртки для
    всех конкретных декораторов. Реализация кода обёртки по умолчанию может
    включать в себя поле для хранения завёрнутого компонента и средства его
    инициализации.
    """

    _component: Component = None

    def __init__(self, component: Component) -> None:
        self._component = component

    @property
    def component(self):
        return self._component

    def operation(self) -> Any:
        return self._component.operation()

class GetCourses(Component):
    """
    Конкретный компонент для получения курсов валют Центробанка
    """

    import requests

    def __init__(self, courses: list[str] | None = None) -> None:
        super().__init__()
        self._courses = courses

    def operation(self) -> list[dict]:
        response = self.requests.get("https://www.cbr-xml-daily.ru/daily_json.js")
        response.raise_for_status()
        
        data = response.json()

        valutes = data['Valute']
        result: list[dict] = []

        for v in valutes:
            result.append(valutes[v])

        if self._courses is not None:
            return list(filter(lambda x: x['CharCode'] in self._courses, result))
        else:
            return result
            
class ToYAML(Decorator):
    """
    Конкретный декоратор для преобразования результата компонента в формат YAML
    """
    import yaml
    def operation(self) -> str:
        return self.yaml.safe_dump(self.component.operation(), allow_unicode=True)

class ToCSV(Decorator):
    """
    Конкретный декоратор для преобразования результата компонента в формат CSV
    """
    import io
    import csv
    def operation(self) -> str:
        data = self.component.operation()
        if len(data) == 0:
            return ""
        buffer = self.io.StringIO()
        writer = self.csv.DictWriter(buffer, fieldnames=data[0].keys(), lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)
        return buffer.getvalue()

if __name__ == "__main__":
    component = GetCourses(['USD', 'EUR', 'GBP', 'CNY'])
    print("Результат:")
    print(component.operation())
    print("Результат в YAML:")
    print(ToYAML(component).operation())
    print("Результат в CSV:")
    print(ToCSV(component).operation())
