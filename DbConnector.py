import os
from pymongo import MongoClient, version


class DbConnector:
    """
    Connects to a MongoDB server (local or remote).
    Supports both authenticated and non-authenticated connections.
    
    Remote Server Example:
    HOST = "tdt4225-00.idi.ntnu.no"  # Your server IP address/domain name
    USER = "testuser"  # This is the user you created and added privileges for
    PASSWORD = "test123"  # The password you set for said user
    
    Local Docker Example:
    HOST = "localhost"
    USER = None  # or "" for no authentication
    PASSWORD = None  # or "" for no authentication
    """

    def __init__(self,
                 DATABASE='DATABASE_NAME',
                 HOST="tdt4225-xx.idi.ntnu.no",
                 USER="TEST_USER",
                 PASSWORD="test123"):
        
        # Build connection URI based on whether credentials are provided
        if USER and PASSWORD and USER != "" and PASSWORD != "":
            # Authenticated connection - use authSource=admin for root user
            uri = f"mongodb://{USER}:{PASSWORD}@{HOST}/{DATABASE}?authSource=admin"
        else:
            # Non-authenticated connection (for local development)
            uri = f"mongodb://{HOST}/{DATABASE}"
        
        # Connect to the databases
        try:
            self.client = MongoClient(uri)
            self.db = self.client[DATABASE]
            print("You are connected to the database:", self.db.name)
            print("Connection URI:", uri.replace(PASSWORD if PASSWORD else "", "***"))
        except Exception as e:
            print("ERROR: Failed to connect to db:", e)
            raise

        print("-----------------------------------------------\n")

    def close_connection(self):
        # close the cursor
        # close the DB connection
        self.client.close()
        print("\n-----------------------------------------------")
        print("Connection to %s-db is closed" % self.db.name)
