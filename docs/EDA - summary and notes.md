# Exercise 3

# EDA

## CSV files

### movies_metadata

**24 columns** and **45466 rows**

|  | adult | belongs_to_collection | budget | genres | homepage | id | imdb_id | original_language | original_title | overview | popularity | poster_path | production_companies | production_countries | release_date | revenue | runtime | spoken_languages | status | tagline | title | video | vote_average | vote_count |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Description | Not quite sure..  | If the movie is part of a movie collection | Production budget in USD | The genres of the movie | URL to the movies or the collections homepage  | TMDB movie identifier (unique key) | IMDB identifier | original language in movie | Title in the original language | Short description of the plot | ??? | URL to a movie poster | Array of production company objects | Array of country objects with ISO codes | Release date of the movie | Worldwide gross revenue in USD | Duration in minutes | Array of language objects with ISO codes | Released or rumored | The movies punchline | international movie title | If the movie has a trailer? | Average TMDB user rating (0–10) |  Number of votes contributing to the rating |
| Datatype(raw) | bool | JSON object | object | object | object | object | object | object | object | object | object | object | object | object | object | float64 | float64 | object | object | object | object | object | float64 | float64 |
| Datatype | bool | JSON object | int | Array of JSON objects | string? | int? | string | string | string | string | float | string | Array of JSON objects | Array of JSON objects | datetime | int | int | Array of JSON objects | string | string | string | bool | float64 | float64 |
| Examples | True, 
False | {
"id": 645,
"name": "James Bond Collection",
"poster_path": "/HORpg5CSkmeQlAolx3bKMrKgfi.jpg",
"backdrop_path": "/6VcVl48kNKvdXOZfJPdarlUGOsk.jpg"
} | 58000000,
30000000,
16000000
 | [
{
"id": 16,
"name": "Animation"
},
{
"id": 35,
"name": "Comedy"
}
] | [http://toystory.disney.com/toy-story](http://toystory.disney.com/toy-story) | | 862,
8844,
15602 | tt0114709,
tt0113497,
tt0113228 | en,
fr,
zh,
it,
fa | Toy Story,
Jumanji,
Grumpier Old Men,
Waiting to Exhale,
Father of the Bride Part II | Led by Woody, Andy's toys live happily in his room until Andy's birthday brings Buzz Lightyear onto the scene. Afraid of losing his place in Andy's heart, Woody plots against Buzz. But when circumstances separate Buzz and Woody from their owner, the duo eventually learns to put aside their differences. | 21.9469,
17.0155,
11.7129,
3.85949,
 | [/rhIRbceoE9lR4veEXuwCC2wARtG.jpg](https://file+.vscode-resource.vscode-cdn.net/rhIRbceoE9lR4veEXuwCC2wARtG.jpg),
[/vzmL6fP7aPKNKPRTFnZmiUfciyV.jpg](https://file+.vscode-resource.vscode-cdn.net/vzmL6fP7aPKNKPRTFnZmiUfciyV.jpg),
[/6ksm1sjKMFLbO7UY2i6G1ju9SML.jpg](https://file+.vscode-resource.vscode-cdn.net/6ksm1sjKMFLbO7UY2i6G1ju9SML.jpg) | [
{
"name": "Warner Bros.",
"id": 6194
},
{
"name": "Lancaster Gate",
"id": 19464
}
] | [
{
"iso_3166_1": "US",
"name": "United States of America"
}
]
 | 1995-10-30,
1995-12-15,
1995-12-22,
1995-12-22,
1995-02-10 | 107879496,
64350171,
4300000 | 84,
102,
104,
97 | [
{
"iso_639_1": "en",
"name": "English"
},
{
"iso_639_1": "fr",
"name": "Français"
}
] | Released,
Rumored,
Post Production,
In Production,
Planned,
Cancelled
 | Roll the dice and unleash the excitement!,
Still Yelling. Still Fighting. Still Ready for Love.     | Toy Story,
Jumanji,
Grumpier Old Men,
Waiting to Exhale,
Father of the Bride Part II | False,
True | 7.7,
6.5,
6.9,
5.7 | 5415,
2413,
92,
32, |
| Insights | false count: 45454
true count: 9 | Movies in a collection: 4494
Alonestanding movies: 40972
Unique collections: 1698

**Top three collections:**
The Bowery Boys - 29 movies
Totò Collection - 27 movies
James Bond Collection - 26 | 36576 movies with 0 in budget

Average: 21604277
Max: 380000000
Min: 1
 | **Distribution of number of genres per movie:**
0:   2442
1:    14559
2:    14480
3:     9586
4:    3380
5:     835
6:     157
7:       24
8:        3

**Total number of unique genres:** 32 | Movies with homepage: 7782 | Total number of unique IDs: 45436
Total number of rows: 45466 | Rows without imdb_id: 17 | unique languages: 92

en movies: 32269

 | All rows have a title

 | Average length of the overview: 323 characters | Highest popularity: 547.488
Lowest popularity: 0.0
Average popularity: 2.921 |  | Number of rows with a production_companies: 45463
Number of rows missing a production_companies: 3
Total unique production companies: 23537

Warner Bros: 1250 movies

Movies with no production companies: 11881
Movies with 1 production company: 16577
Movies with 2 production companies: 7963
Movies with 3 production companies: 4716
Movies with 4 production companies: 1948
Movies with 5+ production companies: 16102 | Total unique production countries: 160

Movies with no production countries: 6288
Movies with 1 production country: 32151
Movies with 2 production countries: 4875
Movies with 3 production countries: 1469
Movies with 4 production countries: 462
Movies with 5+ production countries: 1267

USA: 21153 movies | Number of rows with a release_date: 45376
Number of rows without a release_date: 90

Date range: 1874-12-09 to 2020-12-16

Year with most movies: 2014 (1974 movies)
Year with least movies: 1874 (1 movie) | Movies with a revenue: 45460
Movies with a nan revenue: 6
Movies  with a revenue of 0: 38052

Revenue Range Distribution:
Zero revenue: 38052 movies
Under $1M: 1355 movies
$1M - $10M: 1706 movies
$10M - $100M: 2980 movies
$100M - $1B: 1338 movies
Over $1B: 29 movies | Movies with a runtime: 45203
Movies  with a nan runtime: 263
Movies with a runtime of 0: 1558

0-30 min     |  2,839 movies | 
30-60 min    |  1,093 movies | 
60-90 min    | 11,517 movies |
90-120 min   | 24,154 movies |
120-150 min  |  4,113 movies | 
150-180 min  |    891 movies | 
180-210 min  |    293 movies | 
210-240 min  |     79 movies | 
240+ min     |    224 movies | | Movies with a spoken_languages: 45460
Movies with a nan spoken_languages: 6

Movies with no languages: 3835
Movies with 1 language: 33736
Movies with 2 languages: 5371
Movies with 3 languages: 1705
Movies with 4 languages: 550
Movies with 5+ languages: 1507 | Movies with a status: 45379
Movies  with a nan status: 87

Number of unique statuses: 6
Released           45014
Rumored              230
Post Production       98
In Production         20
Planned               15
Canceled               2 | Movies with a tagline: 20412
Movies with a nan tagline: 25054

 | Movies with a title: 45460
Number of rows with a nan title: 6 | Movies with a video: 45460
Movies with a nan video: 6

False    45367
True        93

 | Movies with a vote_average: 45460
Movies with a nan vote_average: 6
Movies with a vote_average of 0: 2998 | Movies a vote_count: 45460
Movies with a nan vote_count: 6
Movies with a vote_count of 0: 2899

Average vote count: 110
Median vote count: 10
Standard deviation: 491 |
| Problems and possible solutions | 3 rows with not bool values…

—> Set to False? | None |  |  |  | 29 duplicated IDs

—> true duplicates, safely remove the duplicates. Landing at 45436 | 17 rows missing the imdb_id

All the 17 rows have tmdb id, so linkage to ratings is still possible 

remove the “tt” before each id | 11 rows missing the language

Some rows having a number as the language? |  | 954 movies with no overview | 1 row with a title in the popularity column

—> should be converted to a zero or nan value | 386 movies missing a poster | 3 movies with NaN
11881 with no production company | 3 movies with NaN
6288 movies without a production country | 90 movies without a release date | A lot of movies with no / zero revenue… | Some movies with missing / zero runtime | A lot of movies with none spoken languages | 87 movies with a missing status | A lot of movies does not have a tagline | 6 movies with a missing title:

—> Some of them should be deleted, while the others can take the original title, delete all | Same 6 rows here: they have a lot of nan values, should just be removed actually. | Same 6 rows with nan values here | Same 6 rows as before;

A lot of movies with 0 votes |

### credits

**3 columns** and **45476 rows**

|  | cast | crew | id |
| --- | --- | --- | --- |
| Description | Information about the cast | Information about the crew | TMBD id |
| Datatype(raw) | object | object | int64 |
| Datatype | Array of JSON objects | Array of JSON objects | int64 |
| Examples | [
{
"cast_id": 14,
"character": "Woody (voice)",
"credit_id": "52fe4284c3a36847f8024f95",
"gender": 2,
"id": 31,
"name": "Tom Hanks",
"order": 0,
"profile_path": "/pQFoyx7rp09CJTAb932F2g8Nlho.jpg"
},
{
"cast_id": 15,
"character": "Buzz Lightyear (voice)",
"credit_id": "52fe4284c3a36847f8024f99",
"gender": 2,
"id": 12898,
"name": "Tim Allen",
"order": 1,
"profile_path": "/uX2xVf6pMmPepxnvFWyBtjexzgY.jpg"
}
] | [
{
"credit_id": "52fe4284c3a36847f8024f49",
"department": "Directing",
"gender": 2,
"id": 7879,
"job": "Director",
"name": "John Lasseter",
"profile_path": "/7EdqiNbr4FRjIhKHyPPdFfEEEFG.jpg"
},
{
"credit_id": "52fe4284c3a36847f8024f4f",
"department": "Writing",
"gender": 2,
"id": 12891,
"job": "Screenplay",
"name": "Joss Whedon",
"profile_path": "/dTiVsuaTVTeGmvkhcyJvKp2A5kr.jpg"
}
] | 862,
8844,
15602,
31357,
11862 |
| Insights | Total movies analyzed: 45,476
Movies with cast members: 43,058
Movies without cast members: 2,418

No cast        : 2,418 movies ( 5.32%)
1-5 members    : 8,535 movies (18.77%)
6-10 members   : 13,607 movies (29.92%)
11-20 members  : 15,045 movies (33.08%)
21-50 members  : 5,070 movies (11.15%)
51-100 members :   710 movies ( 1.56%)
100+ members   :    91 movies ( 0.20%) | Movies with crew data: 45476
Movies without crew: 771
Movies with crew: 44705

No crew        :   771 movies ( 1.70%)
1-10 members   : 31,181 movies (68.57%)
11-25 members  : 10,119 movies (22.25%)
26-50 members  : 2,264 movies ( 4.98%)
51-100 members :   833 movies ( 1.83%)
101-200 members:   296 movies ( 0.65%)
200+ members   :    12 movies ( 0.03%) |  |
| Problems and possible solutions |  |  | 44 rows with duplicate ids..

—> Safe to drop these rows. Landing at 45432 |

### keywords

**2 coulmns** and **46419 rows**

|  | id | keywords |
| --- | --- | --- |
| Description | TMBD id | Plot keywords for movies |
| Datatype(raw) | int64 | object |
| Datatype | int64 | Array of JSON objects |
| Examples | 862,
8844,
15602,
31357,
11862 | [
{
"id": 931,
"name": "jealousy"
},
{
"id": 4290,
"name": "toy"
},
{
"id": 6054,
"name": "friendship"
},
{
"id": 170722,
"name": "new toy"
},
]
 |
| Insights | Number of unique IDs: 45432
Number of duplicate IDs: 987 | Rows with keywords: 158680
Rows with no keywords: 14795

Rows with 0 keywords: 14795
Rows with 1-5 keywords: 21874
Rows with 6-10 keywords: 6145
Rows with 11+ keywords: 3605 |
| Problems and possible solutions | Many duplicates → but same data, can be safely deleted |  |

### ratings / ratings_small (subset of ratings)

**4 columns** and **26024289 rows**

|  | userId | movieId | rating | timestamp |
| --- | --- | --- | --- | --- |
| Description | user identificator | links identificator | from 0 to 5 | unix format |
| Datatype(raw) | int64 | int64 | float64 | int64 |
| Datatype | int64 | int64 | float64 | datetime |
| Examples | 1,
2,
3,
4 | 110,
147,
858,
1221 | 1,
4.5,
5,
5,
 | 1425942435,
1425941546,
1425941556
 |
| Insights | unique users: 270896
avg ratings per user: 96
user45811 with 18276 ratings
user140410 with 1 rating | unique movieIds: 45115 | Number of nan values in rating: 0
Range of ratings: 0.5 - 5.0
Average rating: 3.52
Median rating: 3.5 | Oldest rating: 1995-01-09 11:46:44
Newest rating: 2017-08-04 06:57:50 |
| Problems and possible solutions | good | good | good | good |

### links / links_small (subset of links)

**3 columns** and **45843 rows**

|  | movieId | imdbId | tmbdId |
| --- | --- | --- | --- |
| Description | identifier to rating | imdb movie identifier | tmbd movie identifier |
| Datatype(raw) | int64 | int64 | float64 |
| Datatype | int64 | int64 | float64 |
| Examples | 1,
2,
3,
4,
5 | 114709,
114319,
114885 |  |
| Insights | Number of unique movie ID: 45843
Movie ID range: 1 - 176279 | All values are there and unique | Unique ids: 45594
nan values: 219
duplicate ids: 30 |
| Problems and possible solutions | Clean |  | Yes both missing and duplicate values… maybe this should be the case? |

# Objects and their Relationship with Movies:

Cast member:

- Data: Heavy - 8 fields
- Relationship: A movie has many cast members, anywhere from 0 to 100+, average is about 10 cast members

Crew member:

- Data: Heavy - 7 fields
- Relationship: A movie has many crew members, anywhere from 0 to 200+, average is about 15 crew members

Movie collection:

- Data: Medium - 4 fields
- Relationship: Most movies has no collection, some have one or two

Genre:

- Data: Light - 2 fields
- Relationship: Movies have anywhere from 0 to 8 different genres, with an average of 3 genres

Production Company:

- Data: Light - 2 fields
- Relationship: Movies have anywhere from none to 5+ production companies, average is one or two

Rating:

- Data: Medium - 3 fields
- Relationship: Movies can have anywhere from 1 to 10000 ratings, with the average at about 576 ratings

Keywords:

- Data: Light - 2 fields
- Relationship: Movies can have anywhere from none to 11+ keywords, with most movies just having a couple

Country (production):

- Data: Light - 2 fields
- Relationship: Movies have mostly just one production country, but some have zero and some have more than one

Language (spoken):

- Data: Light - 2 fields
- Relationship: Movies have mostly just one spoken language, but some have zero and some have more than one

# Data cleaning

**Movies_metadata:**

- Remove duplicate ids (safe)
- Delete 6 rows with incomplete data (too many nans, and shifted data)
- remove “tt” from imdb id

**Credits:**

- Remove duplicate ids (safe)
- Make sure all rows have a matching row in the movies metadata, if not → delete

**Keywords:**

- Delete duplicate ids (safe)
- Make sure all rows have a matching row in the movies metadata, if not → delete

**Links:**

- Remove the links where either imdbid or tmbdid does not link to a movie

**Ratings:**

- Delete ratings that cant be matched with a movieId link