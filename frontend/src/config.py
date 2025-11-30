import platform
import psutil


class Config:
    # API endpoints
    API_BASE_URL = "http://localhost:8000/v1"
    COMPONENTS_ENDPOINT = "/components"
    EVENTS_ENDPOINT = "/events"

    # System info
    OS = platform.system()
    OS_VERSION = platform.version()
    ARCH = platform.machine()
    INSTALLER_VERSION = "1.0.0"

    # Installation paths
    DEFAULT_INSTALL_PATH = "C:\\Program Files\\Rutoken"

    @classmethod
    def get_system_info(cls):
        return {
            "os": f"{cls.OS}-{cls.OS_VERSION}",
            "arch": cls.ARCH,
            "installer_version": cls.INSTALLER_VERSION,
            "ram_gb": round(psutil.virtual_memory().total / (1024 ** 3), 1),
            "disk_free_gb": round(psutil.disk_usage('C:').free / (1024 ** 3), 1)
        }