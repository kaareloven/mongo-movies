# Schema Design

## Collection 1: movies

{
  _id: <tmdb_id>,  // Use TMDB ID as primary key (the id column in movies dataset)
  
  // Basic metadata
  title: String,
  original_title: String,
  original_language: String,
  overview: String,
  tagline: String,
  release_date: ISODate, // convert from Unix timestamp
  runtime: Int32,
  budget: Int32,
  revenue: Int32,
  status: String,
  vote_average: Double,
  vote_count: Int32,
  popularity: Double,
  adult: Boolean,
  video: Boolean,
  homepage: String,
  poster_path: String,
  
  // IDs for cross-referencing
  tmdb_id: Int32, // used for reference to ratings (note: _id is also tmdb_id)
  imdb_id: String, // not used so much, but we keep it in case we need it in the future
  
  // EMBEDDED: Small, bounded arrays (1:few relationship)
  genres: [{id: Int32, name: String}],
  keywords: [{id: Int32, name: String}],
  production_companies: [{id: Int32, name: String}],
  production_countries: [{iso_3166_1: String, name: String}],
  spoken_languages: [{iso_639_1: String, name: String}],
  
  // EMBEDDED: Collection info (nullable, small)
  belongs_to_collection: {
    id: Int32,
    name: String,
    poster_path: String,
    backdrop_path: String
  },
  
  // EMBEDDED: Cast and Crew (bounded, frequently accessed with movie)
  cast: [{
    cast_id: Int32,
    character: String,
    credit_id: String,
    gender: Int32,  // 0=unknown, 1=female, 2=male
    id: Int32,      // Actor ID
    name: String,
    order: Int32,   // Billing order
    profile_path: String
  }],
  
  crew: [{
    credit_id: String,
    department: String,
    gender: Int32,
    id: Int32,      // Crew member ID
    job: String,    // e.g., "Director", "Producer"
    name: String,
    profile_path: String
  }]
}

### Indexes for movies

// Text search (Query 7)
db.movies.createIndex({ overview: "text", tagline: "text" })

// Range queries on dates and filtering
db.movies.createIndex({ release_date: 1 })
db.movies.createIndex({ "belongs_to_collection.name": 1 })

// For joins with ratings
db.movies.createIndex({ tmdb_id: 1 })

// Compound index for decade/genre queries
db.movies.createIndex({ release_date: 1, "genres.name": 1 })

## Collection 2: ratings

{
  _id: ObjectId(),
  userId: Int32,
  tmdbId: Int32,     // References _id and tmdb_id in movies
  rating: Double,
  timestamp: ISODate  // Convert from Unix timestamp
}

### Indexes for ratings

// User aggregation
db.ratings.createIndex({ userId: 1 })

// Movie aggregation
db.ratings.createIndex({ tmdbId: 1 })

// Compound for filtered aggregations
db.ratings.createIndex({ userId: 1, rating: 1 })