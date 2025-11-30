import requests
import json
from config import Config
import uuid
from typing import Optional, Dict, List


class APIClient:
    def __init__(self, base_url: str = None):
        self.base_url = base_url or Config.API_BASE_URL
        self.session_id = str(uuid.uuid4())
        self.timeout = 30

    def test_connection(self) -> bool:
        """Проверить соединение с backend"""
        try:
            response = requests.get(f"{self.base_url}/health", timeout=5)
            return response.status_code == 200
        except:
            return False

    def get_components(self) -> Optional[Dict]:
        """Получить список компонентов с сервера"""
        try:
            system_info = Config.get_system_info()
            params = {
                "os": system_info["os"],
                "arch": system_info["arch"],
                "channel": "stable"
            }

            response = requests.get(
                f"{self.base_url}{Config.COMPONENTS_ENDPOINT}",
                params=params,
                timeout=self.timeout
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"API Error: {e}")
            return None

    def send_event(self, event_type: str, component_id: str = None,
                   component_version: str = None, error_code: str = None,
                   error_message: str = None) -> bool:
        """Отправить событие на сервер"""
        try:
            system_info = Config.get_system_info()
            from datetime import datetime
            event_data = {
                "sessionId": self.session_id,
                "eventType": event_type,
                "componentId": component_id,
                "componentVersion": component_version,
                "os": system_info["os"],
                "arch": system_info["arch"],
                "installerVersion": system_info["installer_version"],
                "timestamp": datetime.now().isoformat()
            }

            if error_code:
                event_data["errorCode"] = error_code
                event_data["errorMessage"] = error_message

            response = requests.post(
                f"{self.base_url}{Config.EVENTS_ENDPOINT}",
                json=event_data,
                timeout=10
            )
            return response.status_code == 200
        except:
            return False  # Игнорируем ошибки отправки статистики

    def get_mock_components(self) -> Dict:
        """Mock данные для демонстрации, когда сервер недоступен"""
        return {
            "components": [
                {
                    "id": "rutoken-plugin",
                    "name": "Рутокен Плагин",
                    "description": "Расширение для работы с Рутокен в браузерах",
                    "version": "4.0.1",
                    "downloadUrl": "https://downloads.rutoken.ru/plugin/4.0.1/RutokenPlugin-setup.exe",
                    "checksum": "sha256:abc123mock",
                    "size": 15728640,
                    "isRequired": False,
                    "releaseNotes": "- Исправлена работа в Chrome\n- Улучшена стабильность"
                },
                {
                    "id": "rutoken-tools",
                    "name": "Рутокен Утилиты",
                    "description": "Набор утилит для управления токенами Рутокен",
                    "version": "3.2.5",
                    "downloadUrl": "https://downloads.rutoken.ru/tools/3.2.5/RutokenTools-setup.exe",
                    "checksum": "sha256:def456mock",
                    "size": 7340032,
                    "isRequired": False,
                    "releaseNotes": "- Добавлена поддержка Рутокен ECP\n- Исправлены ошибки"
                }
            ]
        }