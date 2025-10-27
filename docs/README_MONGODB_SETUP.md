# MongoDB Docker Setup Guide

## Quick Start

### 1. Start MongoDB in Docker

```bash
# Start MongoDB container
docker-compose up -d

# Verify it's running
docker ps | grep mongodb
```

### 2. Connect to Your Local MongoDB

The local MongoDB will be accessible at: `mongodb://localhost:27017`

**For authentication (recommended):**
- Username: `admin`
- Password: `admin123`
- Connection string: `mongodb://admin:admin123@localhost:27017`

### 3. Connect to Your Local MongoDB

The `DbConnector` class has been updated to support both local and remote MongoDB connections.

#### Connect to Local MongoDB with Authentication:

```python
from DbConnector import DbConnector

connector = DbConnector(
    DATABASE='movies_db',
    HOST='localhost',
    USER='admin',
    PASSWORD='admin123'
)
```

#### Connect to Remote MongoDB:

```python
connector = DbConnector(
    DATABASE='your_database',
    HOST='tdt4225-xx.idi.ntnu.no',
    USER='your_username',
    PASSWORD='your_password'
)
```

**Note:** The `DbConnector` automatically uses `authSource=admin` when connecting with credentials to MongoDB configured with a root user.

### 4. Test Your Connection

```bash
# Test the connection
python test_local_connection.py

# Run the original example
python example.py
```

### 5. Useful Docker Commands

```bash
# Start MongoDB
docker-compose up -d

# Stop MongoDB
docker-compose down

# View logs
docker-compose logs mongodb

# Stop and remove all data
docker-compose down -v

# Access MongoDB shell
docker exec -it mongodb-local mongosh

# In MongoDB shell, you can run:
# show dbs
# use movies_db
# show collections
```

### 6. Insert Your Movie Data

You can create a script to load your cleaned CSV files into MongoDB:

```python
import pandas as pd
from DbConnector import DbConnector

def load_movies_to_mongodb():
    connector = DbConnector(DATABASE='movies_db', 
                            HOST='localhost', 
                            USER=None, 
                            PASSWORD=None)
    
    # Read cleaned data
    movies = pd.read_csv('movies/cleaned/movies_metadata_cleaned.csv')
    credits = pd.read_csv('movies/cleaned/credits_cleaned.csv')
    keywords = pd.read_csv('movies/cleaned/keywords_cleaned.csv')
    ratings = pd.read_csv('movies/cleaned/ratings_cleaned.csv')
    
    # Convert to dictionaries
    movies_dict = movies.to_dict('records')
    credits_dict = credits.to_dict('records')
    keywords_dict = keywords.to_dict('records')
    ratings_dict = ratings.to_dict('records')
    
    # Insert into MongoDB
    connector.db.movies.insert_many(movies_dict)
    connector.db.credits.insert_many(credits_dict)
    connector.db.keywords.insert_many(keywords_dict)
    connector.db.ratings.insert_many(ratings_dict)
    
    print("Data loaded successfully!")
    connector.close_connection()

if __name__ == '__main__':
    load_movies_to_mongodb()
```

## Troubleshooting

### Port 27017 already in use
```bash
# Check what's using the port
lsof -i :27017

# Kill the process or use a different port in docker-compose.yml
```

### Connection refused
- Make sure the container is running: `docker ps`
- Check logs: `docker-compose logs mongodb`

### Data persistence
Data is stored in a Docker volume `mongodb_data` and persists across container restarts.
