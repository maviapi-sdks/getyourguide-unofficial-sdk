// Unofficial GetYourGuide API client for Java 11+.
// Not affiliated with GetYourGuide. Endpoint reference: https://maviapi.com/apis/getyourguide

package com.maviapi.getyourguide;

import java.io.IOException;
import java.io.UncheckedIOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.Map;

/** GetYourGuide API client. Every method returns the response body: a JSON document. */
public class GetyourguideClient {
    public static final String DEMO_KEY = "mvk_test_playground_5f3c1a8d";

    /** An error status answered by the API. Its body is a JSON object with "error" and "message". */
    public static class ApiError extends RuntimeException {
        private final int status;
        private final String body;

        public ApiError(int status, String body) {
            super(status + ": " + body);
            this.status = status;
            this.body = body;
        }

        public int getStatus() {
            return status;
        }

        public String getBody() {
            return body;
        }
    }

    private final String apiKey;
    private final String baseUrl;
    private final HttpClient http = HttpClient.newHttpClient();

    /** Uses the MAVIAPI_API_KEY environment variable, then the shared demo key. */
    public GetyourguideClient() {
        this(null, null);
    }

    public GetyourguideClient(String apiKey) {
        this(apiKey, null);
    }

    public GetyourguideClient(String apiKey, String baseUrl) {
        this.apiKey = first(apiKey, System.getenv("MAVIAPI_API_KEY"), DEMO_KEY);
        String root = first(baseUrl, System.getenv("MAVIAPI_BASE_URL"), "https://api.maviapi.com");
        while (root.endsWith("/")) {
            root = root.substring(0, root.length() - 1);
        }
        this.baseUrl = root + "/v1/sites/getyourguide";
    }

    /**
     * Every tour and activity GetYourGuide lists for a place, with price, rating, duration
     * and next availability.
     *
     * total is the site's own count. Rows come in the site's popularity order, then the
     * remaining activities by ascending price.
     *
     * Each successful request uses 5 credits.
     *
     * An answer is kept up to 6 hours and given again to the same request; `age` (or the
     * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
     * `max_age=0` to read the site now.
     *
     * Parameters:
     *   location (string, required): GetYourGuide place slug in the {city}-l{id} form,
     *     e.g. venice-l35 (from /locations, /catalog or an activity URL)
     *   max_age (integer): Serve a stored answer only when it was read at most this many
     *     seconds ago (0 to 86400); older, the site is read again. Without it a stored
     *     answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
     *     refresh=true. Any other value is 400 invalid_max_age
     */
    public String activitiesAllByLocation(Map<String, Object> params) {
        return get("/activities-all/{location}", params, "location");
    }

    /**
     * The first page (24 rows) of tour and activity listings for a GetYourGuide place, in
     * popularity order.
     *
     * Each successful request uses 5 credits.
     *
     * An answer is kept up to 6 hours and given again to the same request; `age` (or the
     * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
     * `max_age=0` to read the site now.
     *
     * Parameters:
     *   location (string, required): GetYourGuide place slug in the {city}-l{id} form,
     *     e.g. venice-l35 (from /locations, /catalog or an activity URL)
     *   limit (integer): Rows in one page, 1 to 200 (default 50)
     *   offset (integer): Rows to skip before the page starts (default 0)
     *   fields (string): Row fields to keep in a list answer, comma separated (at most
     *     50). A dot reaches into an object, or into each object of an array (venue.city).
     *     A name no row has is a 400 that lists the fields a row has
     *   cursor (string): pagination.next_cursor of the previous page, sent with the same
     *     other params: the next page of the same stored copy of the list, so a walk never
     *     skips or repeats a row when the cache refreshes or the site reorders. A cursor
     *     for other params is 400 invalid_cursor; a copy that is gone is 410
     *     cursor_expired (start again without cursor)
     *   max_age (integer): Serve a stored answer only when it was read at most this many
     *     seconds ago (0 to 86400); older, the site is read again. Without it a stored
     *     answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
     *     refresh=true. Any other value is 400 invalid_max_age
     */
    public String activitiesByLocation(Map<String, Object> params) {
        return get("/activities/{location}", params, "location");
    }

    /**
     * Full detail for one GetYourGuide activity, including meeting point, places visited,
     * duration and cancellation policy.
     *
     * Includes everything /activity returns, plus start and end points, pickup, guide
     * languages, and the city and country.
     *
     * Each successful request uses 5 credits.
     *
     * An answer is kept up to 6 hours and given again to the same request; `age` (or the
     * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
     * `max_age=0` to read the site now.
     *
     * Parameters:
     *   id (string, required): numeric activity id, the number after -t in an activity
     *     URL (e.g. 631866)
     *   max_age (integer): Serve a stored answer only when it was read at most this many
     *     seconds ago (0 to 86400); older, the site is read again. Without it a stored
     *     answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
     *     refresh=true. Any other value is 400 invalid_max_age
     */
    public String activityFullById(Map<String, Object> params) {
        return get("/activity-full/{id}", params, "id");
    }

    /**
     * Full detail for one activity: title, description, images, starting price, average
     * rating, review count and a sample of recent reviews (author, rating, title, text,
     * date).
     *
     * Each successful request uses 5 credits.
     *
     * An answer is kept up to 6 hours and given again to the same request; `age` (or the
     * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
     * `max_age=0` to read the site now.
     *
     * Parameters:
     *   id (string, required): numeric activity id, the number after -t in an activity
     *     URL (e.g. 6851)
     *   max_age (integer): Serve a stored answer only when it was read at most this many
     *     seconds ago (0 to 86400); older, the site is read again. Without it a stored
     *     answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
     *     refresh=true. Any other value is 400 invalid_max_age
     */
    public String activityById(Map<String, Object> params) {
        return get("/activity/{id}", params, "id");
    }

    /**
     * Activity URLs from one GetYourGuide activity sitemap file, each with its activity id
     * and place slug.
     *
     * About 5000 URLs per file. URLs whose slugs hold characters other than lowercase
     * letters, digits and hyphens are left out.
     *
     * Each successful request uses 5 credits.
     *
     * An answer is kept up to 6 hours and given again to the same request; `age` (or the
     * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
     * `max_age=0` to read the site now.
     *
     * Parameters:
     *   index (integer): which activity sitemap file to read, 0-based (0 to about 60)
     *   limit (integer): Rows in one page, 1 to 1000 (default 100)
     *   offset (integer): Rows to skip before the page starts (default 0)
     *   fields (string): Row fields to keep in a list answer, comma separated (at most
     *     50). A dot reaches into an object, or into each object of an array (venue.city).
     *     A name no row has is a 400 that lists the fields a row has
     *   cursor (string): pagination.next_cursor of the previous page, sent with the same
     *     other params: the next page of the same stored copy of the list, so a walk never
     *     skips or repeats a row when the cache refreshes or the site reorders. A cursor
     *     for other params is 400 invalid_cursor; a copy that is gone is 410
     *     cursor_expired (start again without cursor)
     *   max_age (integer): Serve a stored answer only when it was read at most this many
     *     seconds ago (0 to 86400); older, the site is read again. Without it a stored
     *     answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
     *     refresh=true. Any other value is 400 invalid_max_age
     */
    public String catalog(Map<String, Object> params) {
        return get("/catalog", params);
    }

    /**
     * A place's first page of tour and activity listings (24 rows), with the top listings
     * optionally carrying full detail.
     *
     * Same rows and order as /activities. Detail (description, images, recent reviews) is
     * in a detail object on the top enrich listings.
     *
     * Each successful request uses 5 credits.
     *
     * An answer is kept up to 6 hours and given again to the same request; `age` (or the
     * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
     * `max_age=0` to read the site now.
     *
     * Parameters:
     *   location (string): GetYourGuide place slug, e.g. venice-l35 (from /locations)
     *   detail (string): "true" to add detail to the top listings; "false" for listings
     *     only. One of: true, false
     *   enrich (integer): how many top listings get detail when detail=true (1-5)
     *   limit (integer): Rows in one page, 1 to 200 (default 50)
     *   offset (integer): Rows to skip before the page starts (default 0)
     *   fields (string): Row fields to keep in a list answer, comma separated (at most
     *     50). A dot reaches into an object, or into each object of an array (venue.city).
     *     A name no row has is a 400 that lists the fields a row has
     *   cursor (string): pagination.next_cursor of the previous page, sent with the same
     *     other params: the next page of the same stored copy of the list, so a walk never
     *     skips or repeats a row when the cache refreshes or the site reorders. A cursor
     *     for other params is 400 invalid_cursor; a copy that is gone is 410
     *     cursor_expired (start again without cursor)
     *   max_age (integer): Serve a stored answer only when it was read at most this many
     *     seconds ago (0 to 86400); older, the site is read again. Without it a stored
     *     answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
     *     refresh=true. Any other value is 400 invalid_max_age
     */
    public String explore(Map<String, Object> params) {
        return get("/explore", params);
    }

    /**
     * Every tour and activity GetYourGuide lists for a place, with the top ones optionally
     * carrying full detail.
     *
     * Same rows as /activities-all; total is the site's count. Detail (description,
     * images, recent reviews) is in a detail object on the top enrich activities.
     *
     * Each successful request uses 5 credits.
     *
     * An answer is kept up to 6 hours and given again to the same request; `age` (or the
     * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
     * `max_age=0` to read the site now.
     *
     * Parameters:
     *   location (string): GetYourGuide place slug, e.g. venice-l35 (from /locations)
     *   detail (string): "true" to add detail to the top activities; "false" for
     *     listings only. One of: true, false
     *   enrich (integer): how many top activities get detail when detail=true (1-5)
     *   max_age (integer): Serve a stored answer only when it was read at most this many
     *     seconds ago (0 to 86400); older, the site is read again. Without it a stored
     *     answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
     *     refresh=true. Any other value is 400 invalid_max_age
     */
    public String exploreAll(Map<String, Object> params) {
        return get("/explore-all", params);
    }

    /**
     * GetYourGuide places whose name matches the text, with the place slug the other
     * endpoints take as location.
     *
     * Relevance order, at most the site's top 20 suggestions. Each place has an id, name,
     * type and a descriptor such as 'City in Italy'.
     *
     * Each successful request uses 5 credits.
     *
     * An answer is kept up to 6 hours and given again to the same request; `age` (or the
     * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
     * `max_age=0` to read the site now.
     *
     * Parameters:
     *   q (string): name of a city, region, country or attraction (any case, accents
     *     optional)
     *   limit (integer): Rows in one page, 1 to 200 (default 50)
     *   offset (integer): Rows to skip before the page starts (default 0)
     *   fields (string): Row fields to keep in a list answer, comma separated (at most
     *     50). A dot reaches into an object, or into each object of an array (venue.city).
     *     A name no row has is a 400 that lists the fields a row has
     *   cursor (string): pagination.next_cursor of the previous page, sent with the same
     *     other params: the next page of the same stored copy of the list, so a walk never
     *     skips or repeats a row when the cache refreshes or the site reorders. A cursor
     *     for other params is 400 invalid_cursor; a copy that is gone is 410
     *     cursor_expired (start again without cursor)
     *   max_age (integer): Serve a stored answer only when it was read at most this many
     *     seconds ago (0 to 86400); older, the site is read again. Without it a stored
     *     answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
     *     refresh=true. Any other value is 400 invalid_max_age
     */
    public String locations(Map<String, Object> params) {
        return get("/locations", params);
    }

    /**
     * One page (24 rows) of GetYourGuide tour and activity search results by text and/or
     * place, with filters and sort orders.
     *
     * total is the site's own count of results for the query; has_more says whether page+1
     * holds more.
     *
     * Each successful request uses 5 credits.
     *
     * An answer is kept up to 6 hours and given again to the same request; `age` (or the
     * `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
     * `max_age=0` to read the site now.
     *
     * Parameters:
     *   q (string): free text as typed in the site's search box (an activity, attraction
     *     or place). Give q, location or both; with neither, the example search for
     *     'gondola' runs
     *   location (string): limit to one place: a place slug from /locations (venice-l35)
     *     or its numeric id (35)
     *   date_from (string): only activities available on or after this date
     *     (YYYY-MM-DD); alone, it searches that one day
     *   date_to (string): last day of the date range (YYYY-MM-DD); needs date_from
     *   min_price (string): lowest starting price, in EUR
     *   max_price (string): highest starting price, in EUR
     *   sort (string): popularity, price_asc, price_desc or rating_desc; with q the text
     *     match is weighed in too. One of: popularity, price_asc, price_desc, rating_desc
     *   languages (string): guide/audio languages, comma separated ISO codes (en, de,
     *     fr, es, it, ...): activities offered in any of them
     *   duration (string): durations, comma separated: 0-3h, 3-5h, 5-7h, full-day,
     *     2-days, 3-days, 4-days, 5-days-plus
     *   min_rating (string): minimum average rating: 3.0, 3.5, 4.0 or 4.5
     *   start_time (string): start times, comma separated: morning (before 12 PM),
     *     afternoon (12-5 PM), evening (after 5 PM)
     *   features (string): comma separated: private, small-group, skip-the-line,
     *     wheelchair-accessible, hotel-pickup, originals
     *   categories (string): category ids, comma separated: the tc<n> in a category page
     *     address (gondola-tours-tc264 -> tc-264 or 264). With several, the rows of each
     *     category are merged and total is the sum of their counts
     *   departs_from (string): departure places, comma separated place slugs or ids from
     *     /locations
     *   page (integer): page of the site's results, 24 per page (1 to 34; the site
     *     serves no pages past about 34). Narrow the query with filters to reach more rows
     *   limit (integer): Rows in one page, 1 to 200 (default 50)
     *   offset (integer): Rows to skip before the page starts (default 0)
     *   fields (string): Row fields to keep in a list answer, comma separated (at most
     *     50). A dot reaches into an object, or into each object of an array (venue.city).
     *     A name no row has is a 400 that lists the fields a row has
     *   cursor (string): pagination.next_cursor of the previous page, sent with the same
     *     other params: the next page of the same stored copy of the list, so a walk never
     *     skips or repeats a row when the cache refreshes or the site reorders. A cursor
     *     for other params is 400 invalid_cursor; a copy that is gone is 410
     *     cursor_expired (start again without cursor)
     *   max_age (integer): Serve a stored answer only when it was read at most this many
     *     seconds ago (0 to 86400); older, the site is read again. Without it a stored
     *     answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
     *     refresh=true. Any other value is 400 invalid_max_age
     */
    public String search(Map<String, Object> params) {
        return get("/search", params);
    }

    private static String first(String... values) {
        for (String value : values) {
            if (value != null && !value.isEmpty()) {
                return value;
            }
        }
        return "";
    }

    private String get(String path, Map<String, Object> params, String... required) {
        for (String name : required) {
            if (params.get(name) == null) {
                throw new IllegalArgumentException("Missing required parameter: " + name);
            }
        }
        StringBuilder query = new StringBuilder();
        for (Map.Entry<String, Object> entry : params.entrySet()) {
            if (entry.getValue() == null) {
                continue;
            }
            String token = "{" + entry.getKey() + "}";
            String text = URLEncoder.encode(String.valueOf(entry.getValue()), StandardCharsets.UTF_8);
            if (path.contains(token)) {
                path = path.replace(token, text.replace("+", "%20"));
            } else {
                query.append(query.length() == 0 ? "?" : "&")
                    .append(URLEncoder.encode(entry.getKey(), StandardCharsets.UTF_8))
                    .append("=")
                    .append(text);
            }
        }
        HttpRequest request = HttpRequest.newBuilder(URI.create(baseUrl + path + query))
            .timeout(Duration.ofSeconds(120))
            .header("Authorization", "Bearer " + apiKey)
            .header("Accept", "application/json")
            .header("User-Agent", "getyourguide-unofficial-sdk/0.1.0 (java)")
            .GET()
            .build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString());
            if (response.statusCode() >= 400) {
                throw new ApiError(response.statusCode(), response.body());
            }
            return response.body();
        } catch (IOException e) {
            throw new UncheckedIOException(e);
        } catch (InterruptedException e) {
            Thread.currentThread().interrupt();
            throw new IllegalStateException(e);
        }
    }
}
