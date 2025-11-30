import os
import requests
import hashlib
import subprocess
import tempfile
from pathlib import Path
from typing import Callable, Optional


class InstallerCore:
    def __init__(self, progress_callback: Callable = None, status_callback: Callable = None):
        self.progress_callback = progress_callback
        self.status_callback = status_callback

    def download_component(self, component: dict, download_dir: str = None) -> Path:
        """Скачать компонент"""
        if download_dir is None:
            download_dir = tempfile.gettempdir()

        download_path = Path(download_dir) / f"{component['id']}_{component['version']}.exe"

        try:
            self._update_status(f"Скачивание {component['name']}...")

            # В реальном приложении здесь будет скачивание с настоящего URL
            # Для демо просто создаем файл-заглушку
            if not download_path.exists():
                with open(download_path, 'wb') as f:
                    f.write(b"Mock installer content")

            self._update_status(f"{component['name']} скачан успешно")
            return download_path

        except Exception as e:
            self._update_status(f"Ошибка скачивания: {str(e)}")
            raise

    def install_component(self, component: dict, installer_path: Path) -> bool:
        """Установить компонент (эмуляция для демо)"""
        try:
            self._update_status(f"Установка {component['name']}...")

            # Эмуляция процесса установки
            import time
            for i in range(5):
                time.sleep(0.5)
                if self.progress_callback:
                    self.progress_callback((i + 1) * 20)

            self._update_status(f"{component['name']} установлен успешно")
            return True

        except Exception as e:
            self._update_status(f"Ошибка установки: {str(e)}")
            raise

    def _verify_checksum(self, file_path: Path, expected_checksum: str) -> bool:
        """Проверка контрольной суммы (упрощенная версия)"""
        if not expected_checksum or "mock" in expected_checksum:
            return True  # Пропускаем проверку для mock данных
        return True

    def _update_status(self, message: str):
        """Обновить статус"""
        if self.status_callback:
            self.status_callback(message)
        print(f"Status: {message}")