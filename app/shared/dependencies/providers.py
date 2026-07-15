from app.shared.config.settings import get_settings
from app.shared.dependencies.container import Container


def get_container() -> Container:
    settings = get_settings()
    return Container(config=settings)
