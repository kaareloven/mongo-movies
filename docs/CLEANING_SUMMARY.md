# Data Cleaning Summary

## Overview
This document summarizes the data cleaning process performed on the movie datasets to prepare them for analysis.

## Initial Dataset Shapes
- **Movies Metadata**: 45,466 rows × 24 columns
- **Credits**: 45,476 rows × 3 columns
- **Keywords**: 46,419 rows × 2 columns
- **Links**: 45,843 rows × 3 columns
- **Ratings**: 26,024,289 rows × 4 columns

---

## Step 1: Clean Movies Metadata

### Issues Found:
- 30 duplicate movie IDs
- 6 rows with excessive NaN values (corrupted/shifted data)
- imdb_id format inconsistent (contains "tt" prefix)
- Some non-boolean values in adult column

### Cleaning Actions:
1. **Remove duplicate IDs** - Keep first occurrence (45,466 → 45,436 rows)
2. **Delete rows with excessive NaNs** (>8 NaN values) - Remove 6 problematic rows (45,436 → 45,430 rows)
3. **Fix imdb_id format** - Remove "tt" prefix from all imdb_id values
4. **Handle adult column** - Convert to proper boolean, non-boolean values set to False
5. **Convert id to float64** - For consistent matching with other datasets

### Final Result:
- **Cleaned Movies**: 45,430 rows × 24 columns
- **IDs converted to float64** for consistent matching

---

## Step 2: Clean Credits

### Issues Found:
- 44 duplicate IDs
- Some rows don't have matching movies in metadata

### Cleaning Actions:
1. **Remove duplicate IDs** - Keep first occurrence (45,476 → 45,432 rows)
2. **Remove orphaned records** - Keep only rows that match movies metadata
3. **Convert id to float64** for consistent matching

### Final Result:
- **Cleaned Credits**: 45,429 rows × 3 columns
- All rows now have valid matching movies

---

## Step 3: Clean Keywords

### Issues Found:
- 987 duplicate IDs
- Some rows don't have matching movies in metadata

### Cleaning Actions:
1. **Remove duplicate IDs** - Keep first occurrence (46,419 → 45,432 rows)
2. **Remove orphaned records** - Keep only rows that match movies metadata
3. **Convert id to float64** for consistent matching

### Final Result:
- **Cleaned Keywords**: 45,429 rows × 2 columns
- All rows now have valid matching movies

---

## Step 4: Clean Links

### Issues Found:
- 248 duplicate tmdbId values
- 219 NaN tmdbId values
- Some rows where neither imdbId nor tmdbId link to existing movies

### Cleaning Actions:
1. **Keep rows with valid links** - Keep rows where tmdbId OR imdbId matches a movie
2. **Remove duplicate tmdbId** - Keep first occurrence
3. **Convert imdbId to string** for consistent matching

### Cleaning Strategy:
- Match via tmdbId first (45,460 matches)
- Match via imdbId if tmdbId doesn't match
- Remove rows where neither ID is valid

### Final Result:
- **Cleaned Links**: 45,430 rows × 3 columns
- All 45,430 links have valid tmdbId (100% match rate)
- 15,391 links have valid imdbId

---

## Step 5: Clean Ratings

### Issues Found:
- Some ratings have movieIds that don't exist in links

### Cleaning Actions:
1. **Keep only ratings with valid movieIds** - Only keep ratings where movieId exists in cleaned links
2. **Convert movieId to float64** for consistent matching

### Final Result:
- **Cleaned Ratings**: 25,980,582 rows × 4 columns
- All ratings now have valid movieIds that exist in links

---

## Step 6: Denormalize Ratings

### Purpose:
Replace movieId (from links) with tmdbId (from links dataset) to eliminate the need for an intermediate links lookup.

### Actions:
1. **Create mapping** - Map movieId → tmdbId from cleaned links dataset
2. **Replace movieId** - Replace all movieId values with corresponding tmdbId
3. **Rename column** - Rename `movieId` to `tmdbId` for clarity
4. **Convert to float64** - Ensure consistent data type

### Result:
- **Ratings**: 25,980,582 rows × 4 columns
- Column renamed from `movieId` to `tmdbId`
- Ratings now directly reference movies via tmdbId
- **Links dataset no longer needed** (denormalized into ratings)

---

## Step 7: Validation Checks

### Checks Performed:
1. **No duplicates remaining** in any dataset
2. **Data integrity** - All credits and keywords have matching movies
3. **Links validation** - All tmdbIds and imdbIds are valid
4. **Ratings validation** - All tmdbIds in ratings match movies

### Results:
- ✅ 0 duplicates in movies
- ✅ 0 duplicates in credits
- ✅ 0 duplicates in keywords
- ✅ 0 duplicates in links
- ✅ All credits have valid movie IDs
- ✅ All keywords have valid movie IDs
- ✅ 45,430/45,430 links have valid tmdbId (100%)
- ✅ 15,391/45,430 links have valid imdbId
- ✅ All ratings have valid tmdbIds that match movies

---

## Step 8: Convert IDs to Int64

### Purpose:
Since all IDs are whole numbers without decimals, convert from float64 to Int64 for:
- More efficient storage
- Proper data representation
- Cleaner CSV output

### Actions:
1. Convert `movies_df_cleaned['id']` to Int64
2. Convert `credits_df_cleaned['id']` to Int64
3. Convert `keywords_df_cleaned['id']` to Int64
4. Convert `ratings_df_cleaned['tmdbId']` to Int64

### Note:
Using `Int64` (capital I) instead of `int64` (lowercase i) because it allows for NaN values to be preserved in the column.

---

## Step 9: Save Cleaned Datasets

### Output Files:
1. **movies_metadata_cleaned.csv** (45,430 rows × 24 columns)
2. **credits_cleaned.csv** (45,429 rows × 3 columns)
3. **keywords_cleaned.csv** (45,429 rows × 2 columns)
4. **ratings_cleaned.csv** (25,980,582 rows × 4 columns)

**Note:** Links dataset is not saved as it has been denormalized into the ratings dataset.

---

## Summary Statistics

### Data Reduction:
- **Movies**: 36 rows removed (0.08%)
- **Credits**: 47 rows removed (0.10%)
- **Keywords**: 990 rows removed (2.13%)
- **Links**: 413 rows removed (0.90%), dataset later denormalized
- **Ratings**: 43,707 rows removed (0.17%)

### Final Dataset Count:
- **Total rows processed**: 26,207,493
- **Total rows in cleaned datasets**: 26,162,300
- **Total rows removed**: 45,193 (0.17%)

### Key Data Quality Improvements:
1. ✅ Removed all duplicate IDs across all datasets
2. ✅ Removed orphaned records (no matching movies)
3. ✅ Fixed data format inconsistencies
4. ✅ Standardized ID data types (Int64)
5. ✅ Denormalized links into ratings for efficiency
6. ✅ Maintained referential integrity across all datasets

---

## Data Type Handling

### ID Columns:
- **Movies `id`**: object → Int64
- **Credits `id`**: int64 → Int64
- **Keywords `id`**: int64 → Int64
- **Ratings `tmdbId`**: float64 → Int64

### Key Fix:
All ID columns were converted to float64 during cleaning for consistent matching, then converted to Int64 before saving since they're all whole numbers.

---

## Lessons Learned

1. **Data Type Consistency**: Ensuring all IDs use the same type (float64 → Int64) is crucial for proper matching
2. **Denormalization**: Replacing intermediate lookup tables (links) with direct references (tmdbId in ratings) simplifies the data model
3. **NaN Handling**: Using `Int64` instead of `int64` allows for proper NaN preservation in integer columns
4. **Validation**: Multiple validation checks ensure data integrity is maintained throughout the cleaning process

