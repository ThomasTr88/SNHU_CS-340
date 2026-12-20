# Python CRUD Module for Austin Animal Center

from pymongo import MongoClient


class AnimalShelter(object):
    """CRUD operations for the Animal collection in MongoDB."""

    def __init__(self, username, password):
        """Initialize the MongoDB connection using user credentials."""

        # MongoDB connection settings
        HOST = 'localhost'
        PORT = 27017
        DB = 'aac'
        COL = 'animals'

        # Connect to MongoDB using the provided credentials.
        self.client = MongoClient(
            host=HOST,
            port=PORT,
            username=username,
            password=password,
            authSource="admin"
        )

        # Select the AAC database and animals collection.
        self.database = self.client[DB]
        self.collection = self.database[COL] 

            
    # Complete this create method to implement the C in CRUD. 
    def create(self, data):
        """Insert a new animal record into MongoDB."""

        try:
            # Check that data is a non-empty dictionary.
            if not isinstance(data, dict) or not data:
                return False

            # Insert the document into the animals collection.
            result = self.collection.insert_one(data)

            # Return True if MongoDB successfully inserted the document.
            return result.acknowledged

        except Exception as e:
            # Display the error and return False if insertion fails.
            print("Error creating document:", e)
            return False

    # Create method to implement the R in CRUD.
    def read(self, query):
        """Retrieve animal records matching the search criteria."""

        try:
            # Check that the query is a dictionary.
            if not isinstance(query, dict):
                return []

            # Find matching documents in the animals collection.
            results = self.collection.find(query)

            # Convert the MongoDB cursor into a Python list.
            return list(results)

        except Exception as e:
            # Display the error and return an empty list.
            print("Error reading documents:", e)
            return []
        
    # Update matching animal records in MongoDB.
    def update(self, query, new_values):
        """Update animal records and return the number modified."""

        try:
            # Check that both arguments are non-empty dictionaries.
            if not isinstance(query, dict) or not query:
                return 0

            if not isinstance(new_values, dict) or not new_values:
                return 0

            # Update all documents matching the search criteria.
            result = self.collection.update_many(
                query,
                {"$set": new_values}
            )

            # Return the number of documents actually modified.
            return result.modified_count

        except Exception as e:
            # Display the error and return zero if the update fails.
            print("Error updating documents:", e)
            return 0
        
    # Delete matching animal records from MongoDB.
    def delete(self, query):
        """Delete animal records and return the number removed."""

        try:
            # Check that the query is a non-empty dictionary.
            if not isinstance(query, dict) or not query:
                return 0

            # Delete documents matching the search criteria.
            result = self.collection.delete_many(query)

            # Return the number of documents deleted.
            return result.deleted_count

        except Exception as e:
            # Display the error and return zero if deletion fails.
            print("Error deleting documents:", e)
            return 0