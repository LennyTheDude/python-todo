from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import AppError
from app.core.security import create_access_token, hash_password, verify_password
from app.repositories.user import UserRepository
from app.schemas.auth import LoginRequest, RegisterRequest, TokenResponse


class AuthService:
    def __init__(self, session: AsyncSession) -> None:
        self.users = UserRepository(session)

    async def register(self, data: RegisterRequest) -> TokenResponse:
        existing = await self.users.get_by_email(data.email)
        if existing:
            raise AppError("Email already registered", status_code=409)

        user = await self.users.create(data.email, hash_password(data.password))
        token = create_access_token(user.id)
        return TokenResponse(access_token=token)

    async def login(self, data: LoginRequest) -> TokenResponse:
        user = await self.users.get_by_email(data.email)
        if not user or not verify_password(data.password, user.password_hash):
            raise AppError("Invalid email or password", status_code=401)

        token = create_access_token(user.id)
        return TokenResponse(access_token=token)

    async def get_user_id(self, user_id: UUID) -> UUID:
        user = await self.users.get_by_id(user_id)
        if not user:
            raise AppError("User not found", status_code=404)
        return user.id
