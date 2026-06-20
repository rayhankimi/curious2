from typing import Optional, AsyncGenerator
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    create_async_engine,
    async_sessionmaker,
)



class PostgresDB:
    def __init__(
            self,
            uri: str,
            *,
            pool_size: int = 5,
            max_overflow: int = 10,
            pool_pre_ping: bool = True,
            echo: bool = True,
    ):
        self._uri = uri
        self._pool_size = pool_size
        self._max_overflow = max_overflow
        self._pool_pre_ping = pool_pre_ping
        self._echo = echo
        self._engine: Optional[AsyncEngine] = None
        self._session_maker: Optional[async_sessionmaker[AsyncSession]] = None

    async def connect(self) -> None:
        if self._engine is None:
            self._engine = create_async_engine(
                self._uri,
                pool_size=self._pool_size,
                max_overflow=self._max_overflow,
                pool_pre_ping=self._pool_pre_ping,
                echo=self._echo,
            )
            self._session_maker = async_sessionmaker(
                bind=self._engine,
                expire_on_commit=False,
            )

    async def disconnect(self) -> None:
        if self._engine is not None:
            await self._engine.dispose()
            self._engine = None
            self._session_maker = None

    def get_sessionmaker(self) -> AsyncGenerator[AsyncSession, None]:
        if self._session_maker is None:
            raise RuntimeError("Postgres engine hasn't been initialized")
        return self._session_maker

    async def session(self) -> AsyncGenerator[AsyncSession, None]:
        """Yield one session per call, rollback when error"""
        sessionmaker = self.get_sessionmaker()
        async with sessionmaker() as session:
            try:
                yield session
            except Exception:
                await session.rollback()
                raise
