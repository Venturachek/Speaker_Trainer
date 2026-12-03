from sqlalchemy import insert, update, delete
from pydantic import BaseModel

from src.repositories.mappers.base import *



class BaseRepository():
    model: type[DBModelType]
    mapper: type[DataMapper[DBModelType, SchemaType]]

    def __init__(self, session):
        self.session = session


    async def add(self, data: BaseModel):
        query = insert(self.model).values(self.mapper.map_to_persistance(data)).returning(self.model)
        result = await self.session.execute(query)
        model = result.scalars().one()
        return self.mapper.map_to_domain(model)


    async def edit(self, data: BaseModel, **filter_by):
        edit_stmt = update(self.model).filter_by(**filter_by).values(**data.model_dump()).returning(self.model)
        res = await self.session.execute(edit_stmt)
        return self.mapper.map_to_domain(res.scalars().one())


    async def patch(self, data: BaseModel, **filter_by):
        patch_stmt = update(self.model).filter_by(**filter_by).values(**data.model_dump(exclude_unset=True)).returning(self.model)
        res = await self.session.execute(patch_stmt)
        return self.mapper.map_to_domain(res.scalars().one())


    async def delete(self, **filter_by):
        del_stmt = delete(self.model).filter_by(**filter_by)
        await self.session.execute(del_stmt)


