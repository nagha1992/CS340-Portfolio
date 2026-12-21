from pymongo import MongoClient
from bson.objectid import ObjectId

class AnimalShelter(object):
    """ CRUD operations for Animal collection in MongoDB """

    def __init__(self, username, password):
        # Initializing the MongoClient to access MongoDB databases and collections
        # Using the aacuser credentials created in Module Three
        self.client = MongoClient(f'mongodb://{username}:{password}@localhost:27017/?authMechanism=DEFAULT&authSource=admin')
        self.database = self.client['aac']

    # Implements the C in CRUD (Create)
    def create(self, data):
        try:
            if data is not None:
                self.database.animals.insert_one(data)  # data should be a dictionary
                return True
            else:
                raise Exception("Nothing to save, data parameter is empty")
        except Exception as e:
            print(f"An exception occurred: {e}")
            return False

    # Implements the R in CRUD (Read)
    def read(self, query=None):
        try:
            if query is not None:
                # find() returns a cursor, convert it to a list
                result = list(self.database.animals.find(query))
            else:
                result = list(self.database.animals.find({}))
            return result
        except Exception as e:
            print(f"An exception occurred: {e}")
            return []

    # Implements the U in CRUD (Update)
    def update(self, query, new_values):
        try:
            if query is not None and new_values is not None:
                # Update matching documents using $set and return modified count
                result = self.database.animals.update_many(query, {"$set": new_values})
                return result.modified_count
            else:
                raise Exception("Query or update values cannot be empty")
        except Exception as e:
            print(f"An exception occurred during update: {e}")
            return 0

    # Implements the D in CRUD (Delete)
    def delete(self, query):
        try:
            if query is not None:
                # Delete matching documents and return deleted count
                result = self.database.animals.delete_many(query)
                return result.deleted_count
            else:
                raise Exception("Query parameter cannot be empty")
        except Exception as e:
            print(f"An exception occurred during delete: {e}")
            return 0