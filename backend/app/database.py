from typing import Dict, List
from .models import Component, Event
import json
import datetime


class Database:
    def __init__(self):
        self.components: List[Component] = []
        self.events: List[Event] = []
        self._init_mock_data()

    def _init_mock_data(self):
        """Инициализация mock данных для демонстрации"""
        self.components = [
            Component(
                id="rutoken-plugin",
                name="Рутокен Плагин",
                description="Расширение для работы с Рутокен в браузерах",
                version="4.0.1",
                download_url="https://downloads.rutoken.ru/plugin/4.0.1/RutokenPlugin-setup.exe",
                checksum="sha256:abc123mock",
                size=15728640,
                is_required=False,
                release_notes="- Исправлена работа в Chrome\n- Улучшена стабильность"
            ),
            Component(
                id="rutoken-tools",
                name="Рутокен Утилиты",
                description="Набор утилит для управления токенами Рутокен",
                version="3.2.5",
                download_url="https://downloads.rutoken.ru/tools/3.2.5/RutokenTools-setup.exe",
                checksum="sha256:def456mock",
                size=7340032,
                is_required=False,
                release_notes="- Добавлена поддержка Рутокен ECP\n- Исправлены ошибки"
            ),
            Component(
                id="rutoken-drivers",
                name="Драйверы Рутокен",
                description="Базовые драйверы для работы с токенами Рутокен",
                version="2.1.8",
                download_url="https://downloads.rutoken.ru/drivers/2.1.8/RutokenDrivers-setup.exe",
                checksum="sha256:ghi789mock",
                size=52428800,
                is_required=True,
                release_notes="- Добавлена поддержка Windows 11\n- Обновлены сертификаты"
            )
        ]

    def get_components(self, os: str, arch: str) -> List[Component]:
        """Получить компоненты для указанной ОС и архитектуры"""
        # В реальном приложении здесь была бы фильтрация по ОС
        return self.components

    def add_event(self, event: Event):
        """Добавить событие в базу"""
        event.timestamp = datetime.datetime.now()
        self.events.append(event)
        print(f"Event logged: {event.event_type} for {event.component_id}")

    def get_events(self) -> List[Event]:
        """Получить все события (для админки)"""
        return self.events


# Global database instance
db = Database()