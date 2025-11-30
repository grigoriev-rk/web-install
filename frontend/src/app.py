import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
from api_client import APIClient
from installer import InstallerCore
from config import Config


class RutokenInstallerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Рутокен Веб-Инсталлятор")
        self.root.geometry("800x600")

        self.api_client = APIClient()
        self.installer = InstallerCore(
            progress_callback=self.update_progress,
            status_callback=self.update_status
        )

        self.components = []
        self.selected_components = {}
        self.backend_available = False

        self.setup_ui()
        self.check_backend_and_load_components()

    def setup_ui(self):
        # Основной фрейм
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Заголовок
        title_label = ttk.Label(main_frame, text="Рутокен Веб-Инсталлятор",
                                font=("Arial", 16, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 10))

        # Статус подключения
        self.connection_status = ttk.Label(main_frame, text="Проверка подключения...", foreground="orange")
        self.connection_status.grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))

        # Фрейм выбора компонентов
        components_frame = ttk.LabelFrame(main_frame, text="Выберите компоненты для установки", padding="10")
        components_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))

        # Treeview для компонентов
        self.tree = ttk.Treeview(components_frame, columns=("name", "version", "size", "description"),
                                 show="headings", height=8)
        self.tree.heading("name", text="Компонент")
        self.tree.heading("version", text="Версия")
        self.tree.heading("size", text="Размер")
        self.tree.heading("description", text="Описание")

        self.tree.column("name", width=150)
        self.tree.column("version", width=80)
        self.tree.column("size", width=80)
        self.tree.column("description", width=300)

        self.tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Scrollbar для treeview
        scrollbar = ttk.Scrollbar(components_frame, orient=tk.VERTICAL, command=self.tree.yview)
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.tree.configure(yscrollcommand=scrollbar.set)

        # Фрейм управления
        control_frame = ttk.Frame(main_frame)
        control_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))

        # Кнопки
        self.btn_select_all = ttk.Button(control_frame, text="Выбрать все", command=self.select_all)
        self.btn_select_all.grid(row=0, column=0, padx=(0, 5))

        self.btn_deselect_all = ttk.Button(control_frame, text="Снять все", command=self.deselect_all)
        self.btn_deselect_all.grid(row=0, column=1, padx=(0, 5))

        self.btn_install = ttk.Button(control_frame, text="Установить выбранное",
                                      command=self.start_installation, state=tk.DISABLED)
        self.btn_install.grid(row=0, column=2, padx=(0, 5))

        self.btn_refresh = ttk.Button(control_frame, text="Обновить список",
                                      command=self.check_backend_and_load_components)
        self.btn_refresh.grid(row=0, column=3, padx=(0, 5))

        # Прогресс бар
        self.progress = ttk.Progressbar(main_frame, orient=tk.HORIZONTAL, length=100, mode='determinate')
        self.progress.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 5))

        # Статус
        self.status_var = tk.StringVar(value="Готов к работе")
        status_label = ttk.Label(main_frame, textvariable=self.status_var)
        status_label.grid(row=5, column=0, columnspan=2, sticky=tk.W)

        # Лог
        log_frame = ttk.LabelFrame(main_frame, text="Лог установки", padding="5")
        log_frame.grid(row=6, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(10, 0))

        self.log_text = scrolledtext.ScrolledText(log_frame, height=10, width=80)
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Настройка весов строк и столбцов
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(6, weight=1)
        components_frame.columnconfigure(0, weight=1)
        components_frame.rowconfigure(0, weight=1)
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)

        # Привязка событий
        self.tree.bind('<<TreeviewSelect>>', self.on_component_select)

    def check_backend_and_load_components(self):
        """Проверить доступность backend и загрузить компоненты"""
        self.update_status("Проверка подключения к серверу...")

        def check_thread():
            self.backend_available = self.api_client.test_connection()

            if self.backend_available:
                self.root.after(0, lambda: self.connection_status.config(
                    text="✓ Подключение к серверу установлено", foreground="green"))
                self.load_components_from_backend()
            else:
                self.root.after(0, lambda: self.connection_status.config(
                    text="⚠ Сервер недоступен, используются демо-данные", foreground="orange"))
                self.load_mock_components()

        threading.Thread(target=check_thread, daemon=True).start()

    def load_components_from_backend(self):
        """Загрузить компоненты с backend сервера"""
        self.update_status("Загрузка компонентов с сервера...")

        def load_thread():
            try:
                data = self.api_client.get_components()
                if data:
                    self.components = data.get('components', [])
                    self.api_client.send_event("ping")
                    self.root.after(0, self.populate_components)
                    self.update_status("Компоненты загружены с сервера")
                else:
                    self.load_mock_components()

            except Exception as e:
                self.root.after(0, lambda: self.load_mock_components())
                self.update_status("Ошибка загрузки с сервера, используем демо-данные")

        threading.Thread(target=load_thread, daemon=True).start()

    def load_mock_components(self):
        """Загрузить демо-компоненты"""
        self.update_status("Загрузка демо-компонентов...")
        data = self.api_client.get_mock_components()
        self.components = data.get('components', [])
        self.root.after(0, self.populate_components)
        self.update_status("Демо-компоненты загружены")

    def populate_components(self):
        """Заполнить список компонентов"""
        for item in self.tree.get_children():
            self.tree.delete(item)

        for component in self.components:
            size_mb = round(component.get('size', 0) / (1024 * 1024), 1)
            self.tree.insert("", "end", values=(
                component['name'],
                component['version'],
                f"{size_mb} MB",
                component['description']
            ), tags=(component['id'],))

            # Автоматически выбираем обязательные компоненты
            if component.get('isRequired', False):
                component_id = component['id']
                self.selected_components[component_id] = component
                # Выделяем в treeview
                for item in self.tree.get_children():
                    if self.tree.item(item)['tags'][0] == component_id:
                        self.tree.selection_add(item)

        self.update_install_button()

    def on_component_select(self, event):
        """Обработчик выбора компонента"""
        selection = self.tree.selection()
        for item in selection:
            component_id = self.tree.item(item)['tags'][0]
            component = next((c for c in self.components if c['id'] == component_id), None)
            if component and component_id not in self.selected_components:
                self.selected_components[component_id] = component

        # Удаляем невыбранные
        for component_id in list(self.selected_components.keys()):
            if not any(self.tree.item(item)['tags'][0] == component_id for item in self.tree.selection()):
                del self.selected_components[component_id]

        self.update_install_button()

    def select_all(self):
        """Выбрать все компоненты"""
        self.selected_components = {comp['id']: comp for comp in self.components}
        for item in self.tree.get_children():
            self.tree.selection_add(item)
        self.update_install_button()

    def deselect_all(self):
        """Снять выбор со всех компонентов"""
        self.selected_components = {}
        self.tree.selection_set()
        self.update_install_button()

    def update_install_button(self):
        """Обновить состояние кнопки установки"""
        if self.selected_components:
            self.btn_install.config(state=tk.NORMAL)
        else:
            self.btn_install.config(state=tk.DISABLED)

    def start_installation(self):
        """Начать установку"""
        if not messagebox.askyesno("Подтверждение",
                                   f"Установить {len(self.selected_components)} компонентов?"):
            return

        self.btn_install.config(state=tk.DISABLED)
        self.log_text.delete(1.0, tk.END)

        def install_thread():
            try:
                total = len(self.selected_components)
                current = 0

                for component_id, component in self.selected_components.items():
                    current += 1
                    self.update_status(f"Установка ({current}/{total}): {component['name']}")

                    try:
                        # Скачивание
                        download_path = self.installer.download_component(component)

                        # Установка
                        success = self.installer.install_component(component, download_path)

                        if success and self.backend_available:
                            # Отправка события об успешной установке
                            self.api_client.send_event(
                                "install",
                                component_id=component_id,
                                component_version=component['version']
                            )

                        self.log(f"✓ Успешно: {component['name']} {component['version']}")

                    except Exception as e:
                        self.log(f"✗ Ошибка: {component['name']} - {str(e)}")
                        if self.backend_available:
                            self.api_client.send_event(
                                "error",
                                component_id=component_id,
                                component_version=component['version'],
                                error_code="INSTALL_FAILED",
                                error_message=str(e)
                            )

                self.update_status("Установка завершена")
                self.root.after(0, lambda: messagebox.showinfo("Готово", "Установка завершена!"))

            except Exception as e:
                self.update_status(f"Ошибка установки: {str(e)}")
                self.root.after(0, lambda: messagebox.showerror("Ошибка", f"Ошибка установки: {str(e)}"))

            finally:
                self.root.after(0, lambda: self.btn_install.config(state=tk.NORMAL))

        threading.Thread(target=install_thread, daemon=True).start()

    def update_progress(self, value):
        """Обновить прогресс бар"""
        self.root.after(0, lambda: self.progress.config(value=value))

    def update_status(self, message):
        """Обновить статус"""
        self.root.after(0, lambda: self.status_var.set(message))
        self.log(f"Статус: {message}")

    def log(self, message):
        """Добавить запись в лог"""
        self.root.after(0, lambda: self.log_text.insert(tk.END, message + "\n"))
        self.root.after(0, lambda: self.log_text.see(tk.END))