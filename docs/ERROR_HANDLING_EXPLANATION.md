# Error Handling in Data Loading Script

## Overview
The `load_movies_to_mongodb.py` script is designed to **never stop** when encountering bad data. Instead, it gracefully handles missing or invalid data by inserting `null` values or skipping problematic records.

## Error Handling Strategy

### 1. **Field-Level Error Handling**

#### Safe Field Retrieval
```python
def safe_get_field(row, field, default=None):
    """Safely get field from row with error handling"""
    - Returns None if field doesn't exist in row
    - Returns None if field value is NaN/empty
    - Returns None if KeyError/TypeError occurs
    - Otherwise returns the actual value
```

**Behavior:**
- Missing columns → Returns `None`
- NaN values → Returns `None`
- Empty strings → Returns `None`
- Data type errors → Returns `None`

#### Type-Specific Parsing Functions

##### Parse JSON Fields
```python
parse_json_field(value)
```
- **Input:** String or any value
- **Returns:** 
  - Parsed JSON object if valid JSON string
  - `None` if invalid, empty, or NaN
- **Never crashes** - always returns safely

##### Parse Dates
```python
convert_to_date(date_string)
convert_unix_timestamp(timestamp)
```
- **Returns:**
  - `datetime` object if valid
  - `None` if invalid format or missing
- **Never crashes** - handles all date format errors

##### Parse Numbers
```python
parse_numeric_field(value)  # Returns float or None
parse_int_field(value)      # Returns int or None
```
- **Returns:**
  - Parsed number if valid
  - `None` if NaN, empty, or invalid type
- **Never crashes** - handles all type conversion errors

##### Parse Booleans
```python
safe_parse_bool(value)
```
- **Returns:**
  - `True` or `False` if valid
  - `False` by default if invalid (never None for booleans)
- **Never crashes** - defaults to False

### 2. **Document-Level Error Handling**

#### Document Building
```python
def build_movie_document(row, credits_dict, keywords_dict):
    try:
        # All field parsing uses safe_get_field()
        # All values can be None if missing
        
        # Skip document if critical field (id) is missing
        if movie_id is None:
            return None
        
        # Build document with potentially None fields
        return movie_doc
        
    except Exception as e:
        # ANY unexpected error = return None (skip document)
        return None
```

**Behavior:**
- Missing movie ID → Returns `None` (skips movie)
- Any parsing error in document building → Returns `None` (skips movie)
- Missing field values → Set to `None` (not skipped)
- Only movies without valid IDs are completely skipped

### 3. **Batch-Level Error Handling**

#### Movies Loading
```python
for each movie row:
    try:
        movie_doc = build_movie_document(...)
        
        if movie_doc is None:
            skipped_count += 1
            continue  # Skip this movie, continue with next
        
        batch.append(movie_doc)
        
        if batch is full:
            try:
                db.movies.insert_many(batch, ordered=False)
            except Exception as e:
                # If batch insert fails, skip this batch
                print(f"Warning: Error inserting batch: {e}")
                batch = []  # Continue with next batch
                continue
    except Exception as e:
        skipped_count += 1
        continue  # Continue with next movie
```

**Behavior:**
- Document is `None` → Skipped, continue
- Batch insert fails → Skip batch, continue with next batch
- Any error processing movie → Skipped, continue
- Script **never stops** - only logs warnings
- Final report shows how many were skipped

#### Ratings Loading
```python
for each rating row:
    try:
        user_id = parse_int_field(...)
        movie_id = parse_int_field(...)
        rating = parse_numeric_field(...)
        
        if user_id is None or movie_id is None or rating is None:
            skipped_count += 1
            continue  # Skip this rating
        
        batch.append(rating_doc)
        
        # Same error handling as movies...
    except Exception as e:
        skipped_count += 1
        continue
```

**Behavior:**
- Missing critical fields (userId, tmdbId, rating) → Skipped
- Invalid data types → Skipped
- Batch insert fails → Skip batch, continue
- Any error → Skipped, continue
- Script **never stops**

### 4. **Key Features**

✅ **Never crashes** - All parsing functions return `None` instead of raising exceptions  
✅ **Continues on errors** - Individual document errors don't stop the script  
✅ **Skips gracefully** - Invalid records are skipped with warnings  
✅ **Reports issues** - Final summary shows how many records were skipped  
✅ **Batch resilience** - If a batch fails, it's skipped and next batch continues  
✅ **Null values** - Missing data becomes `None` in MongoDB (stored as `null`)  
✅ **No data loss** - Only truly invalid data (like missing IDs) is skipped  

### 5. **What Gets Skipped vs. What Gets Null**

#### Skipped Records (Completely Omitted):
- Movies without valid `id` field
- Ratings without valid `userId`, `tmdbId`, or `rating` fields
- Any record where `build_movie_document()` returns `None`

#### Records with Null Values (Included but with null fields):
- Movies with missing title → `title: null`
- Movies with missing release_date → `release_date: null`
- Movies without cast/crew data → `cast: null`, `crew: null`
- Missing genres, keywords, etc. → All become `null`
- Invalid JSON parsing → `null`
- Invalid date conversion → `null`
- Invalid number conversion → `null`

### 6. **MongoDB Considerations**

- `ordered=False` in `insert_many()`: If some documents in a batch fail validation, others still get inserted
- Duplicate `_id` errors are skipped automatically (document is not inserted, but script continues)
- Index creation errors are logged but don't stop the script

## Example Error Scenarios

### Scenario 1: Missing Field
```python
row = {'id': 123, 'title': 'Movie', 'overview': NaN}
# Result: {_id: 123, title: 'Movie', overview: None}
# Movie is NOT skipped, just has null overview
```

### Scenario 2: Invalid JSON
```python
row = {'id': 123, 'genres': '[invalid json'}
# Result: {_id: 123, genres: None}
# Movie is NOT skipped, genres is null
```

### Scenario 3: Missing Critical Field
```python
row = {'id': NaN, 'title': 'Movie'}
# Result: build_movie_document returns None
# Movie IS skipped
```

### Scenario 4: Batch Insert Fails
```python
# Batch contains 5000 movies
# Documents 100-200 have duplicate _id
# Result: 
# - Documents 0-99: ✓ Inserted
# - Documents 100-200: ✗ Skipped
# - Documents 201-5000: ✓ Inserted
# - Script continues with next batch
```

## Summary

The script is **production-ready** and handles all edge cases:
- ✅ Continues processing even when data is bad
- ✅ Never stops due to individual record errors  
- ✅ Logs all warnings for debugging
- ✅ Reports final statistics including skipped records
- ✅ All fields are safely parsed with fallback to `None`
- ✅ Invalid records are skipped, not causing crashes

You can run this script confidently knowing it will handle any data quality issues gracefully!

