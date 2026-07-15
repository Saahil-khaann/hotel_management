import pytest

@pytest.fixture
async def anyio_backend():
    return "asyncio"
