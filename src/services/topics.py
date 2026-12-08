from src.schemas.topics import TopicsAdd, TopicsPatch
from src.services.base import BaseService



class TopicsService(BaseService):


    async def add_topic(self, data: TopicsAdd):
        data = await self.db.topics.add(data)
        await self.db.commit()
        return data


    async def delete_topic(self, topic_id: int):
        await self.db.topics.delete(id=topic_id)
        await self.db.commit()


    async def edit_topic(self, topic_id: int, data: TopicsAdd):
        await self.db.topics.edit(id=topic_id, data=data)
        await self.db.commit()


    async def patch_topic(self, topic_id: int, data: TopicsPatch):
        await self.db.topics.patch(id=topic_id, data=data)
        await self.db.commit()
