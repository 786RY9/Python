# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import pymongo
import hashlib

class QuotesPipeline:
    COLLECTION_NAME = 'quotes'
    
    def __init__(self, mongo_uri, mongo_db):
        self.mongo_uri = mongo_uri
        self.mongo_db = mongo_db
        
    @classmethod
    def from_crawler(cls, crawler):
        return cls(
            mongo_uri = crawler.settings.get('MONGO_URI'),
            mongo_db= crawler.settings.get('MONGO_DATABASE'),
        )
    def open_spider(self, spider):
        try:
            self.client = pymongo.MongoClient(self.mongo_uri)
            self.db = self.client[self.mongo_db]
            spider.logger.info(f"Connected to MongoDB: {self.mongo_db}")
            # Test the connection
            self.client.admin.command('ping')
            spider.logger.info("MongoDB connection successful")
        except Exception as e:
            spider.logger.error(f"Failed to connect to MongoDB: {e}")
        
    def close_spider(self, spider):
        self.client.close()
        
    def process_item(self, item, spider):
        try:
            item_id = self.compute_item_id(item)
            item_dict = ItemAdapter(item).asdict()
            
            result = self.db[self.COLLECTION_NAME].update_one(
                filter={"_id": item_id},
                update={"$set": item_dict},
                upsert=True
            )
            spider.logger.info(f"Processed item: {item_dict['quote'][:50]}... - Modified: {result.modified_count}, Upserted: {result.upserted_id}")
            return item
        except Exception as e:
            spider.logger.error(f"Error processing item: {e}")
            return item
    def compute_item_id(self, item):
        encoder = item["author"] +item['quote']
        return hashlib.sha256(encoder.encode("utf-8")).hexdigest()