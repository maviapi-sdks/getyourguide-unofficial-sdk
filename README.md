# GetYourGuide Unofficial SDK

Unofficial **GetYourGuide API** client for Python, JavaScript/TypeScript, Go, PHP, Ruby, Java and C#. Tour & activity listings from GetYourGuide — prices, ratings, availability dates and destinations, plus per-activity detail and bulk sitemap discovery.

- **9 endpoints**, each returning JSON, with one method per endpoint in every language.
- **Works with no setup.** With no key, a client uses a shared demo key (30 requests a minute and 300 a day per network).
- **Your own key lifts the limit.** [Create a free key](https://maviapi.com/sign-up?utm_source=github&utm_medium=readme&utm_campaign=sdk-getyourguide): a 7-day trial with 5,000 credits, no card.
- **Kept working.** The API is hosted by [maviapi](https://maviapi.com/apis/getyourguide?utm_source=github&utm_medium=readme&utm_campaign=sdk-getyourguide), which monitors it and repairs it when the website changes.

> This project is not affiliated with, endorsed by or sponsored by GetYourGuide (getyourguide.com). All trademarks belong to their owners.

## Quick start

### Python

```bash
pip install "git+https://github.com/maviapi-sdks/getyourguide-unofficial-sdk#subdirectory=python"
```

```python
from getyourguide_sdk import GetyourguideClient

client = GetyourguideClient()  # or GetyourguideClient("mvk_live_...")
result = client.activities_by_location(location="venice-l35", limit=5)
print(result)
```

### JavaScript / TypeScript

```bash
npm install github:maviapi-sdks/getyourguide-unofficial-sdk
```

```javascript
import { GetyourguideClient } from "getyourguide-unofficial-sdk";

const client = new GetyourguideClient(); // or new GetyourguideClient({ apiKey: "mvk_live_..." })
const result = await client.activitiesByLocation({ location: "venice-l35", limit: 5 });
console.log(result);
```

### Go

```bash
go get github.com/maviapi-sdks/getyourguide-unofficial-sdk
```

```go
package main

import (
	"context"
	"fmt"
	"log"

	getyourguide "github.com/maviapi-sdks/getyourguide-unofficial-sdk"
)

func main() {
	client := getyourguide.New("") // or getyourguide.New("mvk_live_...")
	result, err := client.ActivitiesByLocation(context.Background(), getyourguide.Params{"location": "venice-l35", "limit": 5})
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(string(result))
}
```

### PHP

```bash
composer config repositories.getyourguide-unofficial-sdk vcs https://github.com/maviapi-sdks/getyourguide-unofficial-sdk
composer require maviapi-sdks/getyourguide-unofficial-sdk:dev-main
```

```php
<?php

require 'vendor/autoload.php';

use GetyourguideSdk\GetyourguideClient;

$client = new GetyourguideClient(); // or new GetyourguideClient('mvk_live_...')
$result = $client->activitiesByLocation(location: 'venice-l35', limit: 5);
print_r($result);
```

### Ruby

```ruby
# Gemfile
gem "getyourguide_sdk", git: "https://github.com/maviapi-sdks/getyourguide-unofficial-sdk", branch: "main"
```

```ruby
require "getyourguide_sdk"

client = GetyourguideSdk::Client.new # or GetyourguideSdk::Client.new(api_key: "mvk_live_...")
result = client.activities_by_location(location: "venice-l35", limit: 5)
puts result
```

### Java

```xml
<!-- pom.xml: the JitPack repository, then the dependency -->
<repository>
  <id>jitpack.io</id>
  <url>https://jitpack.io</url>
</repository>

<dependency>
  <groupId>com.github.maviapi-sdks</groupId>
  <artifactId>getyourguide-unofficial-sdk</artifactId>
  <version>main-SNAPSHOT</version>
</dependency>
```

The client is one file with no dependencies, so you can also copy [`GetyourguideClient.java`](java/src/main/java/com/maviapi/getyourguide/GetyourguideClient.java) into your project.

```java
import com.maviapi.getyourguide.GetyourguideClient;
import java.util.Map;

public class Example {
    public static void main(String[] args) {
        GetyourguideClient client = new GetyourguideClient(); // or new GetyourguideClient("mvk_live_...")
        String json = client.activitiesByLocation(Map.of("location", "venice-l35", "limit", 5));
        System.out.println(json);
    }
}
```

### C#

```bash
git clone https://github.com/maviapi-sdks/getyourguide-unofficial-sdk
dotnet add reference getyourguide-unofficial-sdk/csharp/GetyourguideSdk.csproj
```

The client is one file with no dependencies, so you can also copy [`GetyourguideClient.cs`](csharp/GetyourguideClient.cs) into your project.

```csharp
using GetyourguideSdk;

var client = new GetyourguideClient(); // or new GetyourguideClient("mvk_live_...")
var result = await client.ActivitiesByLocationAsync(new Dictionary<string, object?> { ["location"] = "venice-l35", ["limit"] = 5 });
Console.WriteLine(result);
```

## Endpoints

| Endpoint | What it returns | Credits per call |
|---|---|---|
| [`GET /activities-all/{location}`](#get-activities-alllocation) | Every tour and activity GetYourGuide lists for a place, with price, rating, duration and next availability. | 5 |
| [`GET /activities/{location}`](#get-activitieslocation) | The first page (24 rows) of tour and activity listings for a GetYourGuide place, in popularity order. | 5 |
| [`GET /activity-full/{id}`](#get-activity-fullid) | Full detail for one GetYourGuide activity, including meeting point, places visited, duration and cancellation policy. | 5 |
| [`GET /activity/{id}`](#get-activityid) | Full detail for one activity: title, description, images, starting price, average rating, review count and a sample of recent reviews (author, rating, title, text, date). | 5 |
| [`GET /catalog`](#get-catalog) | Activity URLs from one GetYourGuide activity sitemap file, each with its activity id and place slug. | 5 |
| [`GET /explore`](#get-explore) | A place's first page of tour and activity listings (24 rows), with the top listings optionally carrying full detail. | 5 |
| [`GET /explore-all`](#get-explore-all) | Every tour and activity GetYourGuide lists for a place, with the top ones optionally carrying full detail. | 5 |
| [`GET /locations`](#get-locations) | GetYourGuide places whose name matches the text, with the place slug the other endpoints take as location. | 5 |
| [`GET /search`](#get-search) | One page (24 rows) of GetYourGuide tour and activity search results by text and/or place, with filters and sort orders. | 5 |

Try each one in the browser on the [GetYourGuide API page](https://maviapi.com/apis/getyourguide?utm_source=github&utm_medium=readme&utm_campaign=sdk-getyourguide).

## Authentication

A client takes the key you give it. With none, it reads the `MAVIAPI_API_KEY` environment variable, and then uses the shared demo key (30 requests a minute and 300 a day per network). To get your own, [sign up](https://maviapi.com/sign-up?utm_source=github&utm_medium=readme&utm_campaign=sdk-getyourguide) and create a key on the [keys page](https://maviapi.com/dashboard/keys). A successful request uses the credits its endpoint lists; a failed request is free. Plans are on the [pricing page](https://maviapi.com/pricing?utm_source=github&utm_medium=readme&utm_campaign=sdk-getyourguide).

## Errors

A request the API answers with an error status raises an `ApiError` (in Go, returns an `*Error`) with the HTTP status, a machine-readable code and a message. In Java it carries the status and the response body.

| Status | Code | Meaning |
|---|---|---|
| 400 | `bad_request` | A parameter is missing or cannot be used (`bad_request`), or, with the `x-maviapi-strict: 1` request header, a query param the operation does not take was sent (`unknown_param`, with the names in `params`). |
| 401 | `missing_api_key` | No API key was sent, or the key is invalid or revoked (`missing_api_key`, `invalid_api_key`). |
| 402 | `credit_limit_reached` | The plan's credits for this period are used up. |
| 403 | `account_banned` | The account that owns the key is suspended. |
| 429 | `rate_limited` | Too many requests for this key (`rate_limited`), or too many at once for its plan (`concurrency_limited`). Wait the number of seconds in `Retry-After`. |
| 502 | `scrape_failed` | The source site could not be read this time. Retrying later usually works. |

## Endpoint reference

Base URL: `https://api.maviapi.com/v1/sites/getyourguide`. API version 2026-12-04. The same contract is in [`openapi.json`](openapi.json).

### `GET /activities-all/{location}`

Every tour and activity GetYourGuide lists for a place, with price, rating, duration and next availability.

total is the site's own count. Rows come in the site's popularity order, then the remaining activities by ascending price.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `activities_all_by_location` (Python, Ruby) · `activitiesAllByLocation` (JavaScript/TypeScript, PHP, Java) · `ActivitiesAllByLocation` (Go) · `ActivitiesAllByLocationAsync` (C#)

Parameters:

- `location` (string, required, in the path): GetYourGuide place slug in the {city}-l{id} form, e.g. venice-l35 (from /locations, /catalog or an activity URL). Example: `venice-l35`.
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "location": "venice-l35",
    "location_id": "35",
    "total": 1173,
    "complete": false,
    "count": 155,
    "activities": [
      {
        "id": "6849",
        "title": "Venice: Marco Polo Airport Water Taxi Transfer",
        "abstract": "Make your arrival in Venice unforgettable with a water taxi transfer to your hotel or the nearest accessible point from Venice Airport. Enjoy a scenic ride and get a stunning first look at Venice.",
        "url": "https://www.getyourguide.com/venice-l35/venice-marco-polo-airport-transfer-shared-water-taxi-t6849/",
        "price": 39,
        "original_price": 39,
        "currency": "EUR",
        "price_label": "per person",
        "rating": 4.37,
        "rating_count": 29137,
        "category": "transfer",
        "duration": "50 - 100 minutes",
        "free_cancellation": true,
        "available_from": "2026-12-04T08:00:00+01:00",
        "location": "Venice",
        "image": "https://cdn.getyourguide.com/img/tour/1d9ec02a63f56551.jpeg/132.jpg",
        "position": 1
      }
    ],
    "pagination": {
      "count": 155,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-12-04T02:58:11.392Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /activities/{location}`

The first page (24 rows) of tour and activity listings for a GetYourGuide place, in popularity order.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `activities_by_location` (Python, Ruby) · `activitiesByLocation` (JavaScript/TypeScript, PHP, Java) · `ActivitiesByLocation` (Go) · `ActivitiesByLocationAsync` (C#)

Parameters:

- `location` (string, required, in the path): GetYourGuide place slug in the {city}-l{id} form, e.g. venice-l35 (from /locations, /catalog or an activity URL). Example: `venice-l35`.
- `limit` (integer, optional): Rows in one page, 1 to 200 (default 50).
- `offset` (integer, optional): Rows to skip before the page starts (default 0).
- `fields` (string, optional): Row fields to keep in a list answer, comma separated (at most 50). A dot reaches into an object, or into each object of an array (venue.city). A name no row has is a 400 that lists the fields a row has.
- `cursor` (string, optional): pagination.next_cursor of the previous page, sent with the same other params: the next page of the same stored copy of the list, so a walk never skips or repeats a row when the cache refreshes or the site reorders. A cursor for other params is 400 invalid_cursor; a copy that is gone is 410 cursor_expired (start again without cursor).
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "location": "venice-l35",
    "count": 24,
    "activities": [
      {
        "id": "6849",
        "title": "Venice: Marco Polo Airport Water Taxi Transfer",
        "url": "https://www.getyourguide.com/venice-l35/venice-marco-polo-airport-transfer-shared-water-taxi-t6849/",
        "price": 39,
        "currency": "EUR",
        "rating": 4.37,
        "rating_count": 29137,
        "available_from": "2026-12-04T08:00:00+01:00",
        "location": "Venice",
        "image": "https://cdn.getyourguide.com/img/tour/1d9ec02a63f56551.jpeg/132.jpg",
        "position": 1
      }
    ],
    "pagination": {
      "count": 24,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-12-04T02:58:11.411Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "pagination": {
    "total": null,
    "limit": null,
    "offset": null,
    "count": null,
    "has_more": null,
    "next_cursor": null
  },
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /activity-full/{id}`

Full detail for one GetYourGuide activity, including meeting point, places visited, duration and cancellation policy.

Includes everything /activity returns, plus start and end points, pickup, guide languages, and the city and country.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `activity_full_by_id` (Python, Ruby) · `activityFullById` (JavaScript/TypeScript, PHP, Java) · `ActivityFullById` (Go) · `ActivityFullByIdAsync` (C#)

Parameters:

- `id` (string, required, in the path): numeric activity id, the number after -t in an activity URL (e.g. 631866). Example: `631866`.
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "id": "631866",
    "title": "Rome: Colosseum 3-in-1 Tour with Underground Option",
    "description": "Step onto the Colosseum's Arena Floor—an experience few visitors enjoy, explore ancient temples and tombs in the Roman Forum, and visit Caesar's Palace on Palatine Hill, all with a local expert guide.",
    "images": [
      "https://cdn.getyourguide.com/img/tour/de83673bd7f4f95ff8d7be25c511284d096843c63fb6f69ea5da5ec0e5e15fda.jpg/53.jpg"
    ],
    "price": 48,
    "currency": "EUR",
    "rating": 4.546925737102655,
    "review_count": 1775,
    "reviews": [
      {
        "author": "Jeremy",
        "rating": 5,
        "title": null,
        "text": "Our guide was great! The tour was in the morning so we had enough time to have a relaxed tour through the Forum and Palatine Hill before moving onto the Colosseum. We took about 45 minutes to an hour in the Colosseum itself. Great access to the arena floor as well as the upper 2 floors. Would recommend this tour if you are looking to visit the Colosseum with a guide. It was thorough, well organized, and informative!",
        "date": "2026-12-03T15:52:51+01:00"
      }
    ],
    "url": "https://www.getyourguide.com/rome-l33/rome-colosseum-underground-experience-with-roman-forum-t631866/",
    "meeting_point": {
      "name": "Arch of Constantine",
      "address": "Piazza del Colosseo, 00184 Roma RM, Italy",
      "description": "Meet your guide at the Arch of Constantine, specifically the corner of the arch furthest from the Colosseum. Our meeting point coordinator will be holding a \"Let's See Italy\" sign so they're easy to recognize.",
      "latitude": 41.8898113,
      "longitude": 12.49067819999999
    },
    "meeting_point_note": null,
    "pickup_available": false,
    "start_points": [
      null
    ],
    "end_points": [
      null
    ],
    "end_point_note": "You'll return to the meeting point at the end of the activity.",
    "attraction": {
      "id": "2618",
      "name": "Roman Forum",
      "latitude": 41.8924623,
      "longitude": 12.485325,
      "url": "https://www.getyourguide.com/roman-forum-l2618/"
    },
    "places_visited": [
      {
        "name": "Roman Forum",
        "description": "Guided tour 45 minutes",
        "latitude": 41.8924623,
        "longitude": 12.485325,
        "main": true
      }
    ],
    "city": {
      "id": "33",
      "name": "Rome",
      "slug": "rome-l33"
    },
    "country": {
      "id": "169011",
      "name": "Italy"
    },
    "duration": "2.5 - 3 hours",
    "duration_minutes": 150,
    "duration_max_minutes": 180,
    "languages": [
      "English"
    ],
    "language_options": [
      {
        "type": "Live tour guide",
        "languages": [
          "English"
        ]
      }
    ],
    "category": "guidedTour",
    "category_ids": [
      0
    ],
    "free_cancellation": true,
    "cancellation_policy": "Cancel up to 7 days in advance for a full refund",
    "fetched_at": "2026-12-04T02:59:10.767Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /activity/{id}`

Full detail for one activity: title, description, images, starting price, average rating, review count and a sample of recent reviews (author, rating, title, text, date).

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `activity_by_id` (Python, Ruby) · `activityById` (JavaScript/TypeScript, PHP, Java) · `ActivityById` (Go) · `ActivityByIdAsync` (C#)

Parameters:

- `id` (string, required, in the path): numeric activity id, the number after -t in an activity URL (e.g. 6851). Example: `6851`.
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "id": "6851",
    "title": "Venice: Grand Canal Boat Tour",
    "description": "Enjoy a boat tour on the Grand Canal of Venice, where you will see the bustling Venetian waterfront and iconic historical landmarks like the luxurious Hotel Gritti, Ca' Pisani Moretta, and the ancient Rialto Bridge.",
    "images": [
      "https://cdn.getyourguide.com/img/tour/b73a785a983f8e415467c0186558555d41f52496f68c5878596d9b03eab5b0ab.jpg/53.jpg"
    ],
    "price": 45,
    "currency": "EUR",
    "rating": 4.127170705431156,
    "review_count": 1189,
    "reviews": [
      {
        "author": "Cinzia",
        "rating": 5,
        "title": null,
        "text": "A lovely tour; a lot was explained, and you could take great photos!",
        "date": "2026-10-30T09:18:01+01:00"
      }
    ],
    "pagination": {
      "count": 10,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-12-04T02:58:38.666Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /catalog`

Activity URLs from one GetYourGuide activity sitemap file, each with its activity id and place slug.

About 5000 URLs per file. URLs whose slugs hold characters other than lowercase letters, digits and hyphens are left out.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `catalog` (Python, JavaScript/TypeScript, PHP, Ruby, Java) · `Catalog` (Go) · `CatalogAsync` (C#)

Parameters:

- `index` (integer, optional): which activity sitemap file to read, 0-based (0 to about 60). Example: `0`.
- `limit` (integer, optional): Rows in one page, 1 to 1000 (default 100).
- `offset` (integer, optional): Rows to skip before the page starts (default 0).
- `fields` (string, optional): Row fields to keep in a list answer, comma separated (at most 50). A dot reaches into an object, or into each object of an array (venue.city). A name no row has is a 400 that lists the fields a row has.
- `cursor` (string, optional): pagination.next_cursor of the previous page, sent with the same other params: the next page of the same stored copy of the list, so a walk never skips or repeats a row when the cache refreshes or the site reorders. A cursor for other params is 400 invalid_cursor; a copy that is gone is 410 cursor_expired (start again without cursor).
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "index": 0,
    "count": 4999,
    "activities": [
      {
        "id": "524792",
        "url": "https://www.getyourguide.com/podgorica-l2392/podgorica-highlights-ostrog-and-zeta-nature-park-day-trip-t524792/",
        "location": "podgorica-l2392",
        "location_id": "2392"
      }
    ],
    "pagination": {
      "count": 4999,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-12-04T02:57:23.600Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "pagination": {
    "total": null,
    "limit": null,
    "offset": null,
    "count": null,
    "has_more": null,
    "next_cursor": null
  },
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /explore`

A place's first page of tour and activity listings (24 rows), with the top listings optionally carrying full detail.

Same rows and order as /activities. Detail (description, images, recent reviews) is in a detail object on the top enrich listings.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `explore` (Python, JavaScript/TypeScript, PHP, Ruby, Java) · `Explore` (Go) · `ExploreAsync` (C#)

Parameters:

- `location` (string, optional): GetYourGuide place slug, e.g. venice-l35 (from /locations). Example: `venice-l35`.
- `detail` (string, optional): "true" to add detail to the top listings; "false" for listings only. One of: `true`, `false`. Example: `false`.
- `enrich` (integer, optional): how many top listings get detail when detail=true (1-5). Example: `3`.
- `limit` (integer, optional): Rows in one page, 1 to 200 (default 50).
- `offset` (integer, optional): Rows to skip before the page starts (default 0).
- `fields` (string, optional): Row fields to keep in a list answer, comma separated (at most 50). A dot reaches into an object, or into each object of an array (venue.city). A name no row has is a 400 that lists the fields a row has.
- `cursor` (string, optional): pagination.next_cursor of the previous page, sent with the same other params: the next page of the same stored copy of the list, so a walk never skips or repeats a row when the cache refreshes or the site reorders. A cursor for other params is 400 invalid_cursor; a copy that is gone is 410 cursor_expired (start again without cursor).
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "location": "venice-l35",
    "detail": false,
    "count": 24,
    "activities": [
      {
        "id": "6849",
        "title": "Venice: Marco Polo Airport Water Taxi Transfer",
        "url": "https://www.getyourguide.com/venice-l35/venice-marco-polo-airport-transfer-shared-water-taxi-t6849/",
        "price": 39,
        "currency": "EUR",
        "rating": 4.37,
        "rating_count": 29137,
        "available_from": "2026-12-04T08:00:00+01:00",
        "location": "Venice",
        "image": "https://cdn.getyourguide.com/img/tour/1d9ec02a63f56551.jpeg/132.jpg",
        "position": 1
      }
    ],
    "pagination": {
      "count": 24,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-12-04T02:59:10.777Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "pagination": {
    "total": null,
    "limit": null,
    "offset": null,
    "count": null,
    "has_more": null,
    "next_cursor": null
  },
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /explore-all`

Every tour and activity GetYourGuide lists for a place, with the top ones optionally carrying full detail.

Same rows as /activities-all; total is the site's count. Detail (description, images, recent reviews) is in a detail object on the top enrich activities.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `explore_all` (Python, Ruby) · `exploreAll` (JavaScript/TypeScript, PHP, Java) · `ExploreAll` (Go) · `ExploreAllAsync` (C#)

Parameters:

- `location` (string, optional): GetYourGuide place slug, e.g. venice-l35 (from /locations). Example: `venice-l35`.
- `detail` (string, optional): "true" to add detail to the top activities; "false" for listings only. One of: `true`, `false`. Example: `false`.
- `enrich` (integer, optional): how many top activities get detail when detail=true (1-5). Example: `3`.
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "location": "venice-l35",
    "location_id": "35",
    "detail": false,
    "enrich": 0,
    "total": 1173,
    "complete": false,
    "count": 155,
    "activities": [
      {
        "id": "6849",
        "title": "Venice: Marco Polo Airport Water Taxi Transfer",
        "abstract": "Make your arrival in Venice unforgettable with a water taxi transfer to your hotel or the nearest accessible point from Venice Airport. Enjoy a scenic ride and get a stunning first look at Venice.",
        "url": "https://www.getyourguide.com/venice-l35/venice-marco-polo-airport-transfer-shared-water-taxi-t6849/",
        "price": 39,
        "original_price": 39,
        "currency": "EUR",
        "price_label": "per person",
        "rating": 4.37,
        "rating_count": 29137,
        "category": "transfer",
        "duration": "50 - 100 minutes",
        "free_cancellation": true,
        "available_from": "2026-12-04T08:00:00+01:00",
        "location": "Venice",
        "image": "https://cdn.getyourguide.com/img/tour/1d9ec02a63f56551.jpeg/132.jpg",
        "position": 1
      }
    ],
    "pagination": {
      "count": 155,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-12-04T02:59:10.801Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /locations`

GetYourGuide places whose name matches the text, with the place slug the other endpoints take as location.

Relevance order, at most the site's top 20 suggestions. Each place has an id, name, type and a descriptor such as 'City in Italy'.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `locations` (Python, JavaScript/TypeScript, PHP, Ruby, Java) · `Locations` (Go) · `LocationsAsync` (C#)

Parameters:

- `q` (string, optional): name of a city, region, country or attraction (any case, accents optional). Example: `venice`.
- `limit` (integer, optional): Rows in one page, 1 to 200 (default 50).
- `offset` (integer, optional): Rows to skip before the page starts (default 0).
- `fields` (string, optional): Row fields to keep in a list answer, comma separated (at most 50). A dot reaches into an object, or into each object of an array (venue.city). A name no row has is a 400 that lists the fields a row has.
- `cursor` (string, optional): pagination.next_cursor of the previous page, sent with the same other params: the next page of the same stored copy of the list, so a walk never skips or repeats a row when the cache refreshes or the site reorders. A cursor for other params is 400 invalid_cursor; a copy that is gone is 410 cursor_expired (start again without cursor).
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "query": "venice",
    "count": 20,
    "locations": [
      {
        "id": "35",
        "name": "Venice",
        "slug": "venice-l35",
        "type": "city",
        "descriptor": "City in Italy",
        "url": "https://www.getyourguide.com/venice-l35/",
        "image": "https://cdn.getyourguide.com/img/location/5ffeb43d54f6e.jpeg/132.jpg"
      }
    ],
    "pagination": {
      "count": 20,
      "has_more": false,
      "next_cursor": null
    },
    "fetched_at": "2026-12-04T02:58:26.866Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "pagination": {
    "total": null,
    "limit": null,
    "offset": null,
    "count": null,
    "has_more": null,
    "next_cursor": null
  },
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

### `GET /search`

One page (24 rows) of GetYourGuide tour and activity search results by text and/or place, with filters and sort orders.

total is the site's own count of results for the query; has_more says whether page+1 holds more.

Each successful request uses 5 credits.

An answer is kept up to 6 hours and given again to the same request; `age` (or the `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or `max_age=0` to read the site now.

Methods: `search` (Python, JavaScript/TypeScript, PHP, Ruby, Java) · `Search` (Go) · `SearchAsync` (C#)

Parameters:

- `q` (string, optional): free text as typed in the site's search box (an activity, attraction or place). Give q, location or both; with neither, the example search for 'gondola' runs.
- `location` (string, optional): limit to one place: a place slug from /locations (venice-l35) or its numeric id (35).
- `date_from` (string, optional): only activities available on or after this date (YYYY-MM-DD); alone, it searches that one day.
- `date_to` (string, optional): last day of the date range (YYYY-MM-DD); needs date_from.
- `min_price` (string, optional): lowest starting price, in EUR.
- `max_price` (string, optional): highest starting price, in EUR.
- `sort` (string, optional): popularity, price_asc, price_desc or rating_desc; with q the text match is weighed in too. One of: `popularity`, `price_asc`, `price_desc`, `rating_desc`. Example: `popularity`.
- `languages` (string, optional): guide/audio languages, comma separated ISO codes (en, de, fr, es, it, ...): activities offered in any of them.
- `duration` (string, optional): durations, comma separated: 0-3h, 3-5h, 5-7h, full-day, 2-days, 3-days, 4-days, 5-days-plus.
- `min_rating` (string, optional): minimum average rating: 3.0, 3.5, 4.0 or 4.5.
- `start_time` (string, optional): start times, comma separated: morning (before 12 PM), afternoon (12-5 PM), evening (after 5 PM).
- `features` (string, optional): comma separated: private, small-group, skip-the-line, wheelchair-accessible, hotel-pickup, originals.
- `categories` (string, optional): category ids, comma separated: the tc<n> in a category page address (gondola-tours-tc264 -> tc-264 or 264). With several, the rows of each category are merged and total is the sum of their counts.
- `departs_from` (string, optional): departure places, comma separated place slugs or ids from /locations.
- `page` (integer, optional): page of the site's results, 24 per page (1 to 34; the site serves no pages past about 34). Narrow the query with filters to reach more rows. Example: `1`.
- `limit` (integer, optional): Rows in one page, 1 to 200 (default 50).
- `offset` (integer, optional): Rows to skip before the page starts (default 0).
- `fields` (string, optional): Row fields to keep in a list answer, comma separated (at most 50). A dot reaches into an object, or into each object of an array (venue.city). A name no row has is a 400 that lists the fields a row has.
- `cursor` (string, optional): pagination.next_cursor of the previous page, sent with the same other params: the next page of the same stored copy of the list, so a walk never skips or repeats a row when the cache refreshes or the site reorders. A cursor for other params is 400 invalid_cursor; a copy that is gone is 410 cursor_expired (start again without cursor).
- `max_age` (integer, optional): Serve a stored answer only when it was read at most this many seconds ago (0 to 86400); older, the site is read again. Without it a stored answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is refresh=true. Any other value is 400 invalid_max_age.

<details>
<summary>Example response</summary>

```json
{
  "data": {
    "query": "gondola",
    "location": null,
    "filters": {
      "date_from": null,
      "date_to": null,
      "min_price": null,
      "max_price": null,
      "languages": [
        null
      ],
      "duration": [
        null
      ],
      "min_rating": null,
      "start_time": [
        null
      ],
      "features": [
        null
      ],
      "categories": [
        null
      ],
      "departs_from": [
        null
      ]
    },
    "sort": "popularity",
    "page": 1,
    "page_size": 24,
    "total": 1088,
    "has_more": true,
    "count": 24,
    "activities": [
      {
        "id": "221382",
        "title": "Venice: Grand Canal Gondola Ride with App Commentary",
        "abstract": "Ride a traditional gondola through quiet side canals and along the Grand Canal with in-app audio commentary, and visit the Gondola Gallery with a short virtual-reality film.",
        "url": "https://www.getyourguide.com/venice-l35/venice-grand-canal-gondola-ride-with-app-commentary-t221382/",
        "price": 37.05,
        "original_price": 39,
        "currency": "EUR",
        "price_label": "per person",
        "rating": 4.2,
        "rating_count": 26740,
        "category": "waterActivity",
        "duration": "30 minutes - 2 hours",
        "free_cancellation": true,
        "available_from": "2026-12-04T09:30:00+01:00",
        "location": "Venice",
        "image": "https://cdn.getyourguide.com/img/tour/db8da9c4a17fa436ebc371b7f64d3a758ed4efb13bdf296d36224719613a15b7.jpg/132.jpg",
        "position": 1
      }
    ],
    "pagination": {
      "count": 24,
      "has_more": true,
      "next_cursor": "WzEsIjhhZjEzOWI3IixudWxsLDAseyJwYWdlIjoyfV0"
    },
    "fetched_at": "2026-12-04T02:59:15.385Z",
    "age": 0
  },
  "cached": null,
  "source": null,
  "pagination": {
    "total": null,
    "limit": null,
    "offset": null,
    "count": null,
    "has_more": null,
    "next_cursor": null
  },
  "fetched_at": "2026-11-25T09:30:00.000Z",
  "age": 0
}
```

</details>

## More

- [GetYourGuide API page](https://maviapi.com/apis/getyourguide?utm_source=github&utm_medium=readme&utm_campaign=sdk-getyourguide): live examples and the changelog.
- [OpenAPI document](https://api.maviapi.com/v1/apis/getyourguide/openapi.json) and [Postman collection](https://api.maviapi.com/v1/apis/getyourguide/postman.json).
- [maviapi MCP server](https://maviapi.com/docs#mcp): the same API as tools for Claude, Cursor and other AI agents.
- [All maviapi APIs](https://maviapi.com/apis?utm_source=github&utm_medium=readme&utm_campaign=sdk-getyourguide). Need a website that is not there? [Ask for it](https://maviapi.com/?utm_source=github&utm_medium=readme&utm_campaign=sdk-getyourguide) and get an API for it.

Other unofficial SDKs: [A101](https://github.com/maviapi-sdks/a101-unofficial-sdk) · [Airbnb](https://github.com/maviapi-sdks/airbnb-unofficial-sdk) · [Amazon Türkiye](https://github.com/maviapi-sdks/amazon-tr-unofficial-sdk) · [Booking.com](https://github.com/maviapi-sdks/booking-unofficial-sdk) · [Brave Search](https://github.com/maviapi-sdks/search-brave-unofficial-sdk) · [Bubilet](https://github.com/maviapi-sdks/bubilet-unofficial-sdk) · [FlightList](https://github.com/maviapi-sdks/flightlist-unofficial-sdk) · [Google Maps](https://github.com/maviapi-sdks/google-maps-unofficial-sdk) · [Google Search](https://github.com/maviapi-sdks/google-search-unofficial-sdk) · [Hepsiburada](https://github.com/maviapi-sdks/hepsiburada-unofficial-sdk) · [Instagram](https://github.com/maviapi-sdks/instagram-unofficial-sdk) · [Kiwi.com](https://github.com/maviapi-sdks/kiwi-unofficial-sdk) · [Madrid Cultural Agenda](https://github.com/maviapi-sdks/madrid-cultural-agenda-unofficial-sdk) · [MarineTraffic](https://github.com/maviapi-sdks/marinetraffic-unofficial-sdk) · [Speedtest](https://github.com/maviapi-sdks/speedtest-unofficial-sdk) · [Trainline](https://github.com/maviapi-sdks/trainline-unofficial-sdk) · [Trendyol](https://github.com/maviapi-sdks/trendyol-unofficial-sdk) · [Tripadvisor](https://github.com/maviapi-sdks/tripadvisor-unofficial-sdk) · [Yemeksepeti](https://github.com/maviapi-sdks/yemeksepeti-unofficial-sdk) · [YouTube](https://github.com/maviapi-sdks/youtube-unofficial-sdk)

## License

MIT. See [LICENSE](LICENSE).
