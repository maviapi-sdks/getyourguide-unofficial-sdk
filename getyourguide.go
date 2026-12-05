// Package getyourguide is an unofficial GetYourGuide API client.
//
// Tour & activity listings from GetYourGuide — prices, ratings, availability dates and
// destinations, plus per-activity detail and bulk sitemap discovery.
//
// Not affiliated with GetYourGuide. Endpoint reference: https://maviapi.com/apis/getyourguide
package getyourguide

import (
	"context"
	"encoding/json"
	"fmt"
	"io"
	"net/http"
	"net/url"
	"os"
	"strings"
	"time"
)

const (
	Version = "0.1.0"
	// DemoKey is the shared demo key a client uses when it is given no key.
	DemoKey = "mvk_test_playground_5f3c1a8d"
)

// Params are an endpoint's parameters by name. Those named in the endpoint's
// path go there, the rest in the query string.
type Params map[string]any

// Error is an error status answered by the API.
type Error struct {
	Status  int
	Code    string
	Message string
}

func (e *Error) Error() string { return fmt.Sprintf("%d %s: %s", e.Status, e.Code, e.Message) }

// Client calls the GetYourGuide API. Its fields may be changed after New.
type Client struct {
	APIKey     string
	BaseURL    string
	HTTPClient *http.Client
}

// New returns a client. With an empty apiKey it uses the MAVIAPI_API_KEY
// environment variable, then the shared demo key.
func New(apiKey string) *Client {
	if apiKey == "" {
		apiKey = os.Getenv("MAVIAPI_API_KEY")
	}
	if apiKey == "" {
		apiKey = DemoKey
	}
	root := os.Getenv("MAVIAPI_BASE_URL")
	if root == "" {
		root = "https://api.maviapi.com"
	}
	return &Client{
		APIKey:     apiKey,
		BaseURL:    strings.TrimRight(root, "/") + "/v1/sites/getyourguide",
		HTTPClient: &http.Client{Timeout: 120 * time.Second},
	}
}

// ActivitiesAllByLocation: Every tour and activity GetYourGuide lists for a place, with price, rating, duration
// and next availability.
//
// total is the site's own count. Rows come in the site's popularity order, then the
// remaining activities by ascending price.
//
// Each successful request uses 5 credits.
//
// An answer is kept up to 6 hours and given again to the same request; `age` (or the
// `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
// `max_age=0` to read the site now.
//
// Parameters:
//
//   - location (string, required): GetYourGuide place slug in the {city}-l{id} form,
//     e.g. venice-l35 (from /locations, /catalog or an activity URL)
//   - max_age (integer): Serve a stored answer only when it was read at most this many
//     seconds ago (0 to 86400); older, the site is read again. Without it a stored
//     answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
//     refresh=true. Any other value is 400 invalid_max_age
func (c *Client) ActivitiesAllByLocation(ctx context.Context, params Params) (json.RawMessage, error) {
	return c.get(ctx, "/activities-all/{location}", params, "location")
}

// ActivitiesByLocation: The first page (24 rows) of tour and activity listings for a GetYourGuide place, in
// popularity order.
//
// Each successful request uses 5 credits.
//
// An answer is kept up to 6 hours and given again to the same request; `age` (or the
// `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
// `max_age=0` to read the site now.
//
// Parameters:
//
//   - location (string, required): GetYourGuide place slug in the {city}-l{id} form,
//     e.g. venice-l35 (from /locations, /catalog or an activity URL)
//   - limit (integer): Rows in one page, 1 to 200 (default 50)
//   - offset (integer): Rows to skip before the page starts (default 0)
//   - fields (string): Row fields to keep in a list answer, comma separated (at most
//     50). A dot reaches into an object, or into each object of an array (venue.city).
//     A name no row has is a 400 that lists the fields a row has
//   - cursor (string): pagination.next_cursor of the previous page, sent with the same
//     other params: the next page of the same stored copy of the list, so a walk never
//     skips or repeats a row when the cache refreshes or the site reorders. A cursor
//     for other params is 400 invalid_cursor; a copy that is gone is 410
//     cursor_expired (start again without cursor)
//   - max_age (integer): Serve a stored answer only when it was read at most this many
//     seconds ago (0 to 86400); older, the site is read again. Without it a stored
//     answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
//     refresh=true. Any other value is 400 invalid_max_age
func (c *Client) ActivitiesByLocation(ctx context.Context, params Params) (json.RawMessage, error) {
	return c.get(ctx, "/activities/{location}", params, "location")
}

// ActivityFullById: Full detail for one GetYourGuide activity, including meeting point, places visited,
// duration and cancellation policy.
//
// Includes everything /activity returns, plus start and end points, pickup, guide
// languages, and the city and country.
//
// Each successful request uses 5 credits.
//
// An answer is kept up to 6 hours and given again to the same request; `age` (or the
// `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
// `max_age=0` to read the site now.
//
// Parameters:
//
//   - id (string, required): numeric activity id, the number after -t in an activity
//     URL (e.g. 631866)
//   - max_age (integer): Serve a stored answer only when it was read at most this many
//     seconds ago (0 to 86400); older, the site is read again. Without it a stored
//     answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
//     refresh=true. Any other value is 400 invalid_max_age
func (c *Client) ActivityFullById(ctx context.Context, params Params) (json.RawMessage, error) {
	return c.get(ctx, "/activity-full/{id}", params, "id")
}

// ActivityById: Full detail for one activity: title, description, images, starting price, average
// rating, review count and a sample of recent reviews (author, rating, title, text,
// date).
//
// Each successful request uses 5 credits.
//
// An answer is kept up to 6 hours and given again to the same request; `age` (or the
// `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
// `max_age=0` to read the site now.
//
// Parameters:
//
//   - id (string, required): numeric activity id, the number after -t in an activity
//     URL (e.g. 6851)
//   - max_age (integer): Serve a stored answer only when it was read at most this many
//     seconds ago (0 to 86400); older, the site is read again. Without it a stored
//     answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
//     refresh=true. Any other value is 400 invalid_max_age
func (c *Client) ActivityById(ctx context.Context, params Params) (json.RawMessage, error) {
	return c.get(ctx, "/activity/{id}", params, "id")
}

// Catalog: Activity URLs from one GetYourGuide activity sitemap file, each with its activity id
// and place slug.
//
// About 5000 URLs per file. URLs whose slugs hold characters other than lowercase
// letters, digits and hyphens are left out.
//
// Each successful request uses 5 credits.
//
// An answer is kept up to 6 hours and given again to the same request; `age` (or the
// `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
// `max_age=0` to read the site now.
//
// Parameters:
//
//   - index (integer): which activity sitemap file to read, 0-based (0 to about 60)
//   - limit (integer): Rows in one page, 1 to 1000 (default 100)
//   - offset (integer): Rows to skip before the page starts (default 0)
//   - fields (string): Row fields to keep in a list answer, comma separated (at most
//     50). A dot reaches into an object, or into each object of an array (venue.city).
//     A name no row has is a 400 that lists the fields a row has
//   - cursor (string): pagination.next_cursor of the previous page, sent with the same
//     other params: the next page of the same stored copy of the list, so a walk never
//     skips or repeats a row when the cache refreshes or the site reorders. A cursor
//     for other params is 400 invalid_cursor; a copy that is gone is 410
//     cursor_expired (start again without cursor)
//   - max_age (integer): Serve a stored answer only when it was read at most this many
//     seconds ago (0 to 86400); older, the site is read again. Without it a stored
//     answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
//     refresh=true. Any other value is 400 invalid_max_age
func (c *Client) Catalog(ctx context.Context, params Params) (json.RawMessage, error) {
	return c.get(ctx, "/catalog", params)
}

// Explore: A place's first page of tour and activity listings (24 rows), with the top listings
// optionally carrying full detail.
//
// Same rows and order as /activities. Detail (description, images, recent reviews) is
// in a detail object on the top enrich listings.
//
// Each successful request uses 5 credits.
//
// An answer is kept up to 6 hours and given again to the same request; `age` (or the
// `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
// `max_age=0` to read the site now.
//
// Parameters:
//
//   - location (string): GetYourGuide place slug, e.g. venice-l35 (from /locations)
//   - detail (string): "true" to add detail to the top listings; "false" for listings
//     only. One of: true, false
//   - enrich (integer): how many top listings get detail when detail=true (1-5)
//   - limit (integer): Rows in one page, 1 to 200 (default 50)
//   - offset (integer): Rows to skip before the page starts (default 0)
//   - fields (string): Row fields to keep in a list answer, comma separated (at most
//     50). A dot reaches into an object, or into each object of an array (venue.city).
//     A name no row has is a 400 that lists the fields a row has
//   - cursor (string): pagination.next_cursor of the previous page, sent with the same
//     other params: the next page of the same stored copy of the list, so a walk never
//     skips or repeats a row when the cache refreshes or the site reorders. A cursor
//     for other params is 400 invalid_cursor; a copy that is gone is 410
//     cursor_expired (start again without cursor)
//   - max_age (integer): Serve a stored answer only when it was read at most this many
//     seconds ago (0 to 86400); older, the site is read again. Without it a stored
//     answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
//     refresh=true. Any other value is 400 invalid_max_age
func (c *Client) Explore(ctx context.Context, params Params) (json.RawMessage, error) {
	return c.get(ctx, "/explore", params)
}

// ExploreAll: Every tour and activity GetYourGuide lists for a place, with the top ones optionally
// carrying full detail.
//
// Same rows as /activities-all; total is the site's count. Detail (description,
// images, recent reviews) is in a detail object on the top enrich activities.
//
// Each successful request uses 5 credits.
//
// An answer is kept up to 6 hours and given again to the same request; `age` (or the
// `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
// `max_age=0` to read the site now.
//
// Parameters:
//
//   - location (string): GetYourGuide place slug, e.g. venice-l35 (from /locations)
//   - detail (string): "true" to add detail to the top activities; "false" for
//     listings only. One of: true, false
//   - enrich (integer): how many top activities get detail when detail=true (1-5)
//   - max_age (integer): Serve a stored answer only when it was read at most this many
//     seconds ago (0 to 86400); older, the site is read again. Without it a stored
//     answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
//     refresh=true. Any other value is 400 invalid_max_age
func (c *Client) ExploreAll(ctx context.Context, params Params) (json.RawMessage, error) {
	return c.get(ctx, "/explore-all", params)
}

// Locations: GetYourGuide places whose name matches the text, with the place slug the other
// endpoints take as location.
//
// Relevance order, at most the site's top 20 suggestions. Each place has an id, name,
// type and a descriptor such as 'City in Italy'.
//
// Each successful request uses 5 credits.
//
// An answer is kept up to 6 hours and given again to the same request; `age` (or the
// `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
// `max_age=0` to read the site now.
//
// Parameters:
//
//   - q (string): name of a city, region, country or attraction (any case, accents
//     optional)
//   - limit (integer): Rows in one page, 1 to 200 (default 50)
//   - offset (integer): Rows to skip before the page starts (default 0)
//   - fields (string): Row fields to keep in a list answer, comma separated (at most
//     50). A dot reaches into an object, or into each object of an array (venue.city).
//     A name no row has is a 400 that lists the fields a row has
//   - cursor (string): pagination.next_cursor of the previous page, sent with the same
//     other params: the next page of the same stored copy of the list, so a walk never
//     skips or repeats a row when the cache refreshes or the site reorders. A cursor
//     for other params is 400 invalid_cursor; a copy that is gone is 410
//     cursor_expired (start again without cursor)
//   - max_age (integer): Serve a stored answer only when it was read at most this many
//     seconds ago (0 to 86400); older, the site is read again. Without it a stored
//     answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
//     refresh=true. Any other value is 400 invalid_max_age
func (c *Client) Locations(ctx context.Context, params Params) (json.RawMessage, error) {
	return c.get(ctx, "/locations", params)
}

// Search: One page (24 rows) of GetYourGuide tour and activity search results by text and/or
// place, with filters and sort orders.
//
// total is the site's own count of results for the query; has_more says whether page+1
// holds more.
//
// Each successful request uses 5 credits.
//
// An answer is kept up to 6 hours and given again to the same request; `age` (or the
// `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
// `max_age=0` to read the site now.
//
// Parameters:
//
//   - q (string): free text as typed in the site's search box (an activity, attraction
//     or place). Give q, location or both; with neither, the example search for
//     'gondola' runs
//   - location (string): limit to one place: a place slug from /locations (venice-l35)
//     or its numeric id (35)
//   - date_from (string): only activities available on or after this date
//     (YYYY-MM-DD); alone, it searches that one day
//   - date_to (string): last day of the date range (YYYY-MM-DD); needs date_from
//   - min_price (string): lowest starting price, in EUR
//   - max_price (string): highest starting price, in EUR
//   - sort (string): popularity, price_asc, price_desc or rating_desc; with q the text
//     match is weighed in too. One of: popularity, price_asc, price_desc, rating_desc
//   - languages (string): guide/audio languages, comma separated ISO codes (en, de,
//     fr, es, it, ...): activities offered in any of them
//   - duration (string): durations, comma separated: 0-3h, 3-5h, 5-7h, full-day,
//     2-days, 3-days, 4-days, 5-days-plus
//   - min_rating (string): minimum average rating: 3.0, 3.5, 4.0 or 4.5
//   - start_time (string): start times, comma separated: morning (before 12 PM),
//     afternoon (12-5 PM), evening (after 5 PM)
//   - features (string): comma separated: private, small-group, skip-the-line,
//     wheelchair-accessible, hotel-pickup, originals
//   - categories (string): category ids, comma separated: the tc<n> in a category page
//     address (gondola-tours-tc264 -> tc-264 or 264). With several, the rows of each
//     category are merged and total is the sum of their counts
//   - departs_from (string): departure places, comma separated place slugs or ids from
//     /locations
//   - page (integer): page of the site's results, 24 per page (1 to 34; the site
//     serves no pages past about 34). Narrow the query with filters to reach more rows
//   - limit (integer): Rows in one page, 1 to 200 (default 50)
//   - offset (integer): Rows to skip before the page starts (default 0)
//   - fields (string): Row fields to keep in a list answer, comma separated (at most
//     50). A dot reaches into an object, or into each object of an array (venue.city).
//     A name no row has is a 400 that lists the fields a row has
//   - cursor (string): pagination.next_cursor of the previous page, sent with the same
//     other params: the next page of the same stored copy of the list, so a walk never
//     skips or repeats a row when the cache refreshes or the site reorders. A cursor
//     for other params is 400 invalid_cursor; a copy that is gone is 410
//     cursor_expired (start again without cursor)
//   - max_age (integer): Serve a stored answer only when it was read at most this many
//     seconds ago (0 to 86400); older, the site is read again. Without it a stored
//     answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
//     refresh=true. Any other value is 400 invalid_max_age
func (c *Client) Search(ctx context.Context, params Params) (json.RawMessage, error) {
	return c.get(ctx, "/search", params)
}

func (c *Client) get(ctx context.Context, path string, params Params, required ...string) (json.RawMessage, error) {
	for _, name := range required {
		if params[name] == nil {
			return nil, fmt.Errorf("missing required parameter: %s", name)
		}
	}
	query := url.Values{}
	for name, value := range params {
		if value == nil {
			continue
		}
		text := fmt.Sprint(value)
		if token := "{" + name + "}"; strings.Contains(path, token) {
			path = strings.ReplaceAll(path, token, url.PathEscape(text))
		} else {
			query.Set(name, text)
		}
	}
	target := c.BaseURL + path
	if len(query) > 0 {
		target += "?" + query.Encode()
	}
	req, err := http.NewRequestWithContext(ctx, http.MethodGet, target, nil)
	if err != nil {
		return nil, err
	}
	req.Header.Set("Authorization", "Bearer "+c.APIKey)
	req.Header.Set("Accept", "application/json")
	req.Header.Set("User-Agent", "getyourguide-unofficial-sdk/0.1.0 (go)")
	res, err := c.HTTPClient.Do(req)
	if err != nil {
		return nil, err
	}
	defer res.Body.Close()
	body, err := io.ReadAll(res.Body)
	if err != nil {
		return nil, err
	}
	if res.StatusCode >= 400 {
		failure := &Error{Status: res.StatusCode, Code: "http_error", Message: string(body)}
		var detail struct{ Error, Message string }
		if json.Unmarshal(body, &detail) == nil && detail.Error != "" {
			failure.Code, failure.Message = detail.Error, detail.Message
		}
		return nil, failure
	}
	return body, nil
}
