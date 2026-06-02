from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.exceptions import AppError
from app.repositories.todo import TodoRepository
from app.schemas.todo import TodoCreate, TodoResponse, TodoUpdate


class TodoService:
    def __init__(self, session: AsyncSession) -> None:
        self.todos = TodoRepository(session)

    async def list_todos(self, user_id: UUID) -> list[TodoResponse]:
        items = await self.todos.list_by_user(user_id)
        return [TodoResponse.model_validate(t) for t in items]

    async def create_todo(self, user_id: UUID, data: TodoCreate) -> TodoResponse:
        todo = await self.todos.create(user_id, data.title.strip())
        return TodoResponse.model_validate(todo)

    async def update_todo(self, user_id: UUID, todo_id: UUID, data: TodoUpdate) -> TodoResponse:
        todo = await self.todos.get_by_id_for_user(todo_id, user_id)
        if not todo:
            raise AppError("Todo not found", status_code=404)

        updated = await self.todos.update(todo, completed=data.completed)
        return TodoResponse.model_validate(updated)

    async def delete_todo(self, user_id: UUID, todo_id: UUID) -> None:
        todo = await self.todos.get_by_id_for_user(todo_id, user_id)
        if not todo:
            raise AppError("Todo not found", status_code=404)
        await self.todos.delete(todo)
