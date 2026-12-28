import threading
import time
from collections import defaultdict, deque
from typing import Deque, Dict

from fastapi import HTTPException, Request, status

from app.core.config import settings


class InMemoryRateLimiter:
    """Limitador de tasa por IP en ventana deslizante.

    Nota: El almacenamiento en memoria aplica por instancia. En despliegues
    distribuidos con múltiples réplicas se debe utilizar un almacenamiento
    compartido como Redis.
    """

    def __init__(self) -> None:
        self._attempts: Dict[str, Deque[float]] = defaultdict(deque)
        self._lock = threading.Lock()

    def check_rate_limit(self, key: str, max_attempts: int, window_seconds: int) -> None:
        now = time.monotonic()
        cutoff = now - window_seconds

        with self._lock:
            timestamps = self._attempts[key]
            while timestamps and timestamps[0] <= cutoff:
                timestamps.popleft()

            if len(timestamps) >= max_attempts:
                retry_after = max(1, int(timestamps[0] + window_seconds - now) + 1)
                raise HTTPException(
                    status_code=status.HTTP_429_TOO_MANY_REQUESTS,
                    detail="Demasiados intentos de inicio de sesión. Intente nuevamente más tarde.",
                    headers={"Retry-After": str(retry_after)},
                )

            timestamps.append(now)

    def reset(self) -> None:
        with self._lock:
            self._attempts.clear()


login_rate_limiter = InMemoryRateLimiter()


def enforce_login_rate_limit(request: Request) -> None:
    """Aplica el límite de intentos por IP directa (sin confiar en X-Forwarded-For)."""
    client_ip = request.client.host if request.client else "unknown"
    login_rate_limiter.check_rate_limit(
        key=client_ip,
        max_attempts=settings.LOGIN_RATE_LIMIT_ATTEMPTS,
        window_seconds=settings.LOGIN_RATE_LIMIT_WINDOW_SECONDS,
    )
