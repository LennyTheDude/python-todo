from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.todo import Todo


class TodoRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def list_by_user(self, user_id: UUID) -> list[Todo]:
        result = await self.session.execute(
            select(Todo).where(Todo.user_id == user_id).order_by(Todo.created_at.desc())
        )
        return list(result.scalars().all())

    async def get_by_id_for_user(self, todo_id: UUID, user_id: UUID) -> Todo | None:
        result = await self.session.execute(
            select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
        )
        return result.scalar_one_or_none()

    async def create(self, user_id: UUID, title: str) -> Todo:
        todo = Todo(user_id=user_id, title=title)
        self.session.add(todo)
        await self.session.flush()
        await self.session.refresh(todo)
        return todo

    async def update(self, todo: Todo, *, completed: bool) -> Todo:
        todo.completed = completed
        await self.session.flush()
        await self.session.refresh(todo)
        return todo

    async def delete(self, todo: Todo) -> None:
        await self.session.delete(todo)
        await self.session.flush()
