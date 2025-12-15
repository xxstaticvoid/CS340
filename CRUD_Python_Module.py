# Example Python Code to Insert a Document
from pymongo import MongoClient 
from bson.objectid import ObjectId 


class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, user: str, pwd: str): 
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 
        # 
        # Connection Variables 
        # 
        USER = user  ###  aacuser  ###
        PASS = pwd ###  supersecure12  ###
        HOST = 'localhost' 
        PORT = 27017 
        DB = 'aac' 
        COL = 'animals' 
        # 
        # Initialize Connection 
        # 
        self.client = MongoClient('mongodb://%s:%s@%s:%d' % (USER,PASS,HOST,PORT)) 
        self.database = self.client['%s' % (DB)] 
        self.collection = self.database['%s' % (COL)] 
        
        
    def __del__(self):
        try:
            print(self.client.close())
        except Exception as e:
            print(f"oops... {e}")
            
            
    # Create a method to return the next available record number for use in the create method
    def find_next(self) -> int:
        return self.database.animals.count_documents()
    
    
    # Complete this create method to implement the C in CRUD. 
    def create(self, item: dict) -> bool:
        if not item:
            raise Exception("Nothing to save, because object is empty")
        self.database.animals.insert_one(item)  # data should be dictionary
        result_id = self.database.animals.find_one(item)["_id"]
        if self.database.animals.find_one({ "_id": result_id }) != item:
            print("Insertion Failed. Not matching _id")
            return False
        return True
     
            
    # Create method to implement the R in CRUD.
    def read(self, data: dict) -> list:
        if data is None:
            data = {}
            
        result_cursor = self.database.animals.find(data) #returns pointer
        return list(result_cursor)
    
    
    # Create method to implement the U in CRUD.
    def update_one(self, query: dict, update: dict) -> str:
        result = self.database.animals.update_one(query, { "$set": update })
        return result.modified_count
    
    def update_all(self, query: dict, update: dict) -> str:
        result = self.database.animals.update_many(query, { "$set": update })
        return result.modified_count
        
    
    # Create method to implement the D in CRUD.
    def delete_one(self, query: dict) -> bool:
        return self.database.animals.delete_one(query) #deletes first found item
    
        
    def delete_all(self, query: dict) -> bool:
        return self.database.animals.delete_many(query)
        