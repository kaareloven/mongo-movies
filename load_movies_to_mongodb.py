"""
Load cleaned movie datasets into MongoDB according to schema design
"""
import pandas as pd
import json
import ast
from datetime import datetime
from pprint import pprint
import sys
from DbConnector import DbConnector


def parse_json_field(value):
    """Parse JSON or Python literal string field, handle NaN/None"""
    if pd.isna(value) or value == '' or value is None:
        return None
    try:
        # First try JSON parsing (double quotes)
        return json.loads(value)
    except (json.JSONDecodeError, TypeError):
        try:
            # If JSON fails, try Python literal eval (single quotes)
            return ast.literal_eval(value)
        except (ValueError, TypeError, SyntaxError):
            return None


def convert_to_date(date_string):
    """Convert date string to ISODate (datetime object)"""
    if pd.isna(date_string) or date_string == '':
        return None
    try:
        # Try parsing as YYYY-MM-DD format
        return datetime.strptime(date_string, '%Y-%m-%d')
    except (ValueError, TypeError):
        return None


def convert_unix_timestamp(timestamp):
    """Convert Unix timestamp to ISODate"""
    if pd.isna(timestamp):
        return None
    try:
        return datetime.fromtimestamp(float(timestamp))
    except (ValueError, TypeError):
        return None


def parse_numeric_field(value):
    """Parse numeric field, handle NaN"""
    if pd.isna(value):
        return None
    return float(value) if value != '' else None


def parse_int_field(value):
    """Parse integer field, handle NaN"""
    if pd.isna(value) or value == '':
        return None
    try:
        return int(float(value))
    except (ValueError, TypeError):
        return None


def safe_get_field(row, field, default=None):
    """Safely get field from row with error handling"""
    try:
        if field not in row or pd.isna(row[field]):
            return default
        return row[field]
    except (KeyError, TypeError):
        return default


def safe_parse_bool(value):
    """Safely parse boolean, default to False if invalid"""
    try:
        if pd.isna(value):
            return False
        return bool(value)
    except (ValueError, TypeError):
        return False


def build_movie_document(row, credits_dict, keywords_dict):
    """Build a complete movie document from row data with robust error handling"""
    try:
        # Safely get movie ID
        movie_id = parse_int_field(safe_get_field(row, 'id'))
        if movie_id is None:
            # Skip movies without valid IDs
            return None
        
        movie_doc = {
            "_id": movie_id,  # Use tmdb_id as _id
            "tmdb_id": movie_id,
            
            # Basic metadata - all fields handle missing data gracefully
            "title": safe_get_field(row, 'title'),
            "original_title": safe_get_field(row, 'original_title'),
            "original_language": safe_get_field(row, 'original_language'),
            "overview": safe_get_field(row, 'overview'),
            "tagline": safe_get_field(row, 'tagline'),
            "release_date": convert_to_date(safe_get_field(row, 'release_date')),
            "runtime": parse_int_field(safe_get_field(row, 'runtime')),
            "budget": parse_int_field(safe_get_field(row, 'budget')),
            "revenue": parse_int_field(safe_get_field(row, 'revenue')),
            "status": safe_get_field(row, 'status'),
            "vote_average": parse_numeric_field(safe_get_field(row, 'vote_average')),
            "vote_count": parse_int_field(safe_get_field(row, 'vote_count')),
            "popularity": parse_numeric_field(safe_get_field(row, 'popularity')),
            "adult": safe_parse_bool(safe_get_field(row, 'adult')),
            "video": safe_parse_bool(safe_get_field(row, 'video')),
            "homepage": safe_get_field(row, 'homepage'),
            "poster_path": safe_get_field(row, 'poster_path'),
            
            # IDs
            "imdb_id": str(safe_get_field(row, 'imdb_id')) if safe_get_field(row, 'imdb_id') else None,
            
            # Parse embedded arrays
            "genres": parse_json_field(safe_get_field(row, 'genres')),
            "keywords": parse_json_field(safe_get_field(row, 'keywords')),  # Will be updated from keywords_dict
            "production_companies": parse_json_field(safe_get_field(row, 'production_companies')),
            "production_countries": parse_json_field(safe_get_field(row, 'production_countries')),
            "spoken_languages": parse_json_field(safe_get_field(row, 'spoken_languages')),
            
            # Parse belongs_to_collection
            "belongs_to_collection": parse_json_field(safe_get_field(row, 'belongs_to_collection'))
        }
        
        # Merge keywords from keywords_dict (gracefully if not found)
        if movie_id in keywords_dict:
            keywords_data = parse_json_field(keywords_dict[movie_id])
            if keywords_data:
                movie_doc['keywords'] = keywords_data
        
        # Merge cast and crew from credits_dict (gracefully if not found)
        if movie_id in credits_dict:
            if isinstance(credits_dict[movie_id], dict):
                # Already parsed credits
                movie_doc['cast'] = credits_dict[movie_id].get('cast', None)
                movie_doc['crew'] = credits_dict[movie_id].get('crew', None)
            else:
                # Need to parse credits
                credits_data = parse_json_field(credits_dict[movie_id])
                if credits_data:
                    movie_doc['cast'] = credits_data.get('cast', None)
                    movie_doc['crew'] = credits_data.get('crew', None)
        
        return movie_doc
        
    except Exception as e:
        # Return None if any unexpected error occurs during document building
        return None


def load_movies_to_mongodb():
    """
    Load all cleaned movie datasets into MongoDB collections
    """
    print("=" * 80)
    print("Loading Movie Datasets to MongoDB")
    print("=" * 80)
    
    # Connect to MongoDB
    connector = DbConnector(
        DATABASE='movies_db',
        HOST='localhost',
        USER='admin',
        PASSWORD='admin123'
    )
    
    db = connector.db
    
    try:
        # Step 1: Read datasets
        print("\n[1/6] Reading cleaned CSV files...")
        movies_df = pd.read_csv('movies/cleaned/movies_metadata_cleaned.csv')
        credits_df = pd.read_csv('movies/cleaned/credits_cleaned.csv')
        keywords_df = pd.read_csv('movies/cleaned/keywords_cleaned.csv')
        ratings_df = pd.read_csv('movies/cleaned/ratings_cleaned.csv')
        
        print(f"   ✓ Movies metadata: {len(movies_df)} rows")
        print(f"   ✓ Credits: {len(credits_df)} rows")
        print(f"   ✓ Keywords: {len(keywords_df)} rows")
        print(f"   ✓ Ratings: {len(ratings_df)} rows")
        
        # Step 2: Create lookup dictionaries
        print("\n[2/6] Creating lookup dictionaries...")
        credits_dict = dict(zip(credits_df['id'], credits_df['cast'].astype(str) + '|SEPARATOR|' + credits_df['crew'].astype(str)))
        keywords_dict = dict(zip(keywords_df['id'], keywords_df['keywords']))
        print(f"   ✓ Credits lookup: {len(credits_dict)} entries")
        print(f"   ✓ Keywords lookup: {len(keywords_dict)} entries")
        
        # Clean up credits_dict to separate cast and crew
        def parse_credits(value):
            if pd.isna(value) or value == '':
                return {'cast': None, 'crew': None}
            try:
                cast_str, crew_str = value.split('|SEPARATOR|')
                return {
                    'cast': parse_json_field(cast_str),
                    'crew': parse_json_field(crew_str)
                }
            except:
                return {'cast': None, 'crew': None}
        
        credits_dict = {k: parse_credits(v) for k, v in credits_dict.items()}
        
        # Step 3: Drop existing collections
        print("\n[3/6] Dropping existing collections...")
        collections_to_drop = ['movies', 'ratings']
        for coll_name in collections_to_drop:
            if coll_name in db.list_collection_names():
                db[coll_name].drop()
                print(f"   ✓ Dropped collection: {coll_name}")
        
        # Step 4: Load movies in batches
        print("\n[4/6] Loading movies into MongoDB...")
        batch_size = 5000
        total_movies = len(movies_df)
        movie_batches = []
        skipped_count = 0
        
        for idx, (_, row) in enumerate(movies_df.iterrows(), 1):
            try:
                movie_doc = build_movie_document(row, credits_dict, keywords_dict)
                
                # Skip None documents (invalid data)
                if movie_doc is None:
                    skipped_count += 1
                    continue
                
                movie_batches.append(movie_doc)
                
                if len(movie_batches) >= batch_size:
                    try:
                        db.movies.insert_many(movie_batches, ordered=False)
                        print(f"   Progress: {idx}/{total_movies} movies ({len(movie_batches)} in batch)")
                        movie_batches = []
                    except Exception as e:
                        print(f"   Warning: Error inserting batch: {e}")
                        movie_batches = []
                        continue
            except Exception as e:
                skipped_count += 1
                continue
        
        # Insert remaining movies
        if movie_batches:
            try:
                db.movies.insert_many(movie_batches, ordered=False)
                print(f"   Progress: {total_movies}/{total_movies} movies ({len(movie_batches)} in final batch)")
            except Exception as e:
                print(f"   Warning: Error inserting final batch: {e}")
        
        if skipped_count > 0:
            print(f"   ⚠ Skipped {skipped_count} movies with invalid data")
        
        movie_count = db.movies.count_documents({})
        print(f"   ✓ Loaded {movie_count} movies into MongoDB")
        
        # Step 5: Load ratings in batches
        print("\n[5/6] Loading ratings into MongoDB...")
        batch_size = 10000
        total_ratings = len(ratings_df)
        rating_batches = []
        skipped_count = 0
        
        for idx, (_, row) in enumerate(ratings_df.iterrows(), 1):
            try:
                # Safely get and parse fields
                user_id = parse_int_field(safe_get_field(row, 'userId'))
                movie_id = parse_int_field(safe_get_field(row, 'tmdbId'))
                rating_value = parse_numeric_field(safe_get_field(row, 'rating'))
                timestamp = convert_unix_timestamp(safe_get_field(row, 'timestamp'))
                
                # Skip if critical fields are missing
                if user_id is None or movie_id is None or rating_value is None:
                    skipped_count += 1
                    continue
                
                rating_doc = {
                    # Omit _id to let MongoDB auto-generate unique ObjectId
                    "userId": user_id,
                    "tmdbId": movie_id,
                    "rating": rating_value,
                    "timestamp": timestamp
                }
                rating_batches.append(rating_doc)
                
                if len(rating_batches) >= batch_size:
                    try:
                        db.ratings.insert_many(rating_batches, ordered=False)
                        print(f"   Progress: {idx}/{total_ratings} ratings ({len(rating_batches)} in batch)")
                        rating_batches = []
                    except Exception as e:
                        print(f"   Warning: Error inserting batch: {e}")
                        rating_batches = []
                        continue
            except Exception as e:
                skipped_count += 1
                continue
        
        # Insert remaining ratings
        if rating_batches:
            try:
                db.ratings.insert_many(rating_batches, ordered=False)
                print(f"   Progress: {total_ratings}/{total_ratings} ratings ({len(rating_batches)} in final batch)")
            except Exception as e:
                print(f"   Warning: Error inserting final batch: {e}")
        
        if skipped_count > 0:
            print(f"   ⚠ Skipped {skipped_count} ratings with invalid data")
        
        rating_count = db.ratings.count_documents({})
        print(f"   ✓ Loaded {rating_count} ratings into MongoDB")
        
        # Step 6: Create indexes
        print("\n[6/6] Creating indexes...")
        
        # Movies indexes
        db.movies.create_index({ "overview": "text", "tagline": "text" }, name="text_search_idx")
        db.movies.create_index({ "release_date": 1 }, name="release_date_idx")
        db.movies.create_index({ "belongs_to_collection.name": 1 }, name="collection_name_idx")
        db.movies.create_index({ "tmdb_id": 1 }, name="tmdb_id_idx")
        db.movies.create_index({ "release_date": 1, "genres.name": 1 }, name="decade_genre_idx")
        
        # Ratings indexes
        db.ratings.create_index({ "userId": 1 }, name="user_id_idx")
        db.ratings.create_index({ "tmdbId": 1 }, name="movie_id_idx")
        db.ratings.create_index({ "userId": 1, "rating": 1 }, name="user_rating_idx")
        
        print("   ✓ All indexes created successfully")
        
        # Verification
        print("\n" + "=" * 80)
        print("VERIFICATION")
        print("=" * 80)
        
        print(f"\n✓ Movies collection: {db.movies.count_documents({})} documents")
        print(f"✓ Ratings collection: {db.ratings.count_documents({})} documents")
        
        # Show a sample movie
        print("\n✓ Sample movie:")
        sample_movie = db.movies.find_one({})
        if sample_movie:
            print(f"   Title: {sample_movie.get('title')}")
            print(f"   TMDB ID: {sample_movie.get('_id')}")
            genres = sample_movie.get('genres') or []
            cast = sample_movie.get('cast') or []
            crew = sample_movie.get('crew') or []
            print(f"   Genres: {len(genres)} genre(s)")
            print(f"   Cast: {len(cast)} cast member(s)")
            print(f"   Crew: {len(crew)} crew member(s)")
        
        # Show index information
        print(f"\n✓ Movies indexes: {len(db.movies.index_information())} index(es)")
        print(f"✓ Ratings indexes: {len(db.ratings.index_information())} index(es)")
        
        print("\n" + "=" * 80)
        print("✓ Data loaded successfully!")
        print("=" * 80)
        
    except Exception as e:
        print(f"\n❌ Error loading data: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    
    finally:
        connector.close_connection()


if __name__ == '__main__':
    load_movies_to_mongodb()

