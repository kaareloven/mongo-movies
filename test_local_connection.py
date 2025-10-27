"""
Test script to verify MongoDB local connection works
"""
from DbConnector import DbConnector


def test_local_connection():
    """Test connection to local MongoDB"""
    print("Testing local MongoDB connection...")
    
    try:
        # Connect to local MongoDB with authentication
        connector = DbConnector(
            DATABASE='test_db',
            HOST='localhost',
            USER='admin',
            PASSWORD='admin123'
        )
        
        # Test basic operations
        db = connector.db
        
        # Create a test collection
        test_collection = db['test_collection']
        
        # Insert a test document
        test_doc = {
            "_id": "test_001",
            "message": "MongoDB connection successful!",
            "test": True
        }
        test_collection.insert_one(test_doc)
        print("✓ Inserted test document")
        
        # Read the document back
        result = test_collection.find_one({"_id": "test_001"})
        print("✓ Retrieved document:", result)
        
        # Delete test document
        test_collection.delete_one({"_id": "test_001"})
        print("✓ Deleted test document")
        
        # Drop test collection
        test_collection.drop()
        print("✓ Dropped test collection")
        
        print("\n🎉 Local MongoDB connection test PASSED!")
        connector.close_connection()
        
    except Exception as e:
        print(f"❌ Connection test FAILED: {e}")
        raise


if __name__ == '__main__':
    test_local_connection()
