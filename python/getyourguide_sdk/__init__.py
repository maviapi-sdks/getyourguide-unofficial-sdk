"""Unofficial GetYourGuide API client for Python.

Tour & activity listings from GetYourGuide — prices, ratings, availability dates and destinations, plus per-activity detail and bulk sitemap discovery.

Not affiliated with GetYourGuide. Endpoint reference: https://maviapi.com/apis/getyourguide
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, Optional

__version__ = "0.1.0"
__all__ = ["GetyourguideClient", "ApiError", "DEMO_KEY"]

DEMO_KEY = "mvk_test_playground_5f3c1a8d"


class ApiError(Exception):
    """An error status answered by the API."""

    def __init__(self, status: int, code: str, message: str) -> None:
        super().__init__(f"{status} {code}: {message}")
        self.status = status
        self.code = code
        self.message = message


class GetyourguideClient:
    """GetYourGuide API client.

    With no api_key it uses the MAVIAPI_API_KEY environment variable, then the
    shared demo key.
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        base_url: Optional[str] = None,
        timeout: float = 120.0,
    ) -> None:
        self.api_key = api_key or os.environ.get("MAVIAPI_API_KEY") or DEMO_KEY
        root = base_url or os.environ.get("MAVIAPI_BASE_URL") or "https://api.maviapi.com"
        self.base_url = root.rstrip("/") + "/v1/sites/getyourguide"
        self.timeout = timeout

    def activities_all_by_location(self, *, location: str, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Every tour and activity GetYourGuide lists for a place, with price, rating, duration
        and next availability.

        total is the site's own count. Rows come in the site's popularity order, then the
        remaining activities by ascending price.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          location (string, required): GetYourGuide place slug in the {city}-l{id} form,
            e.g. venice-l35 (from /locations, /catalog or an activity URL)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/activities-all/{location}", {"location": location, "max_age": max_age})

    def activities_by_location(self, *, location: str, limit: Optional[int] = None, offset: Optional[int] = None, fields: Optional[str] = None, cursor: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        The first page (24 rows) of tour and activity listings for a GetYourGuide place, in
        popularity order.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          location (string, required): GetYourGuide place slug in the {city}-l{id} form,
            e.g. venice-l35 (from /locations, /catalog or an activity URL)
          limit (integer): Rows in one page, 1 to 200 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          fields (string): Row fields to keep in a list answer, comma separated (at most
            50). A dot reaches into an object, or into each object of an array (venue.city).
            A name no row has is a 400 that lists the fields a row has
          cursor (string): pagination.next_cursor of the previous page, sent with the same
            other params: the next page of the same stored copy of the list, so a walk never
            skips or repeats a row when the cache refreshes or the site reorders. A cursor
            for other params is 400 invalid_cursor; a copy that is gone is 410
            cursor_expired (start again without cursor)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/activities/{location}", {"location": location, "limit": limit, "offset": offset, "fields": fields, "cursor": cursor, "max_age": max_age})

    def activity_full_by_id(self, *, id: str, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Full detail for one GetYourGuide activity, including meeting point, places visited,
        duration and cancellation policy.

        Includes everything /activity returns, plus start and end points, pickup, guide
        languages, and the city and country.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          id (string, required): numeric activity id, the number after -t in an activity
            URL (e.g. 631866)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/activity-full/{id}", {"id": id, "max_age": max_age})

    def activity_by_id(self, *, id: str, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Full detail for one activity: title, description, images, starting price, average
        rating, review count and a sample of recent reviews (author, rating, title, text,
        date).

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          id (string, required): numeric activity id, the number after -t in an activity
            URL (e.g. 6851)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/activity/{id}", {"id": id, "max_age": max_age})

    def catalog(self, *, index: Optional[int] = None, limit: Optional[int] = None, offset: Optional[int] = None, fields: Optional[str] = None, cursor: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Activity URLs from one GetYourGuide activity sitemap file, each with its activity id
        and place slug.

        About 5000 URLs per file. URLs whose slugs hold characters other than lowercase
        letters, digits and hyphens are left out.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          index (integer): which activity sitemap file to read, 0-based (0 to about 60)
          limit (integer): Rows in one page, 1 to 1000 (default 100)
          offset (integer): Rows to skip before the page starts (default 0)
          fields (string): Row fields to keep in a list answer, comma separated (at most
            50). A dot reaches into an object, or into each object of an array (venue.city).
            A name no row has is a 400 that lists the fields a row has
          cursor (string): pagination.next_cursor of the previous page, sent with the same
            other params: the next page of the same stored copy of the list, so a walk never
            skips or repeats a row when the cache refreshes or the site reorders. A cursor
            for other params is 400 invalid_cursor; a copy that is gone is 410
            cursor_expired (start again without cursor)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/catalog", {"index": index, "limit": limit, "offset": offset, "fields": fields, "cursor": cursor, "max_age": max_age})

    def explore(self, *, location: Optional[str] = None, detail: Optional[str] = None, enrich: Optional[int] = None, limit: Optional[int] = None, offset: Optional[int] = None, fields: Optional[str] = None, cursor: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        A place's first page of tour and activity listings (24 rows), with the top listings
        optionally carrying full detail.

        Same rows and order as /activities. Detail (description, images, recent reviews) is
        in a detail object on the top enrich listings.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          location (string): GetYourGuide place slug, e.g. venice-l35 (from /locations)
          detail (string): "true" to add detail to the top listings; "false" for listings
            only. One of: true, false
          enrich (integer): how many top listings get detail when detail=true (1-5)
          limit (integer): Rows in one page, 1 to 200 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          fields (string): Row fields to keep in a list answer, comma separated (at most
            50). A dot reaches into an object, or into each object of an array (venue.city).
            A name no row has is a 400 that lists the fields a row has
          cursor (string): pagination.next_cursor of the previous page, sent with the same
            other params: the next page of the same stored copy of the list, so a walk never
            skips or repeats a row when the cache refreshes or the site reorders. A cursor
            for other params is 400 invalid_cursor; a copy that is gone is 410
            cursor_expired (start again without cursor)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/explore", {"location": location, "detail": detail, "enrich": enrich, "limit": limit, "offset": offset, "fields": fields, "cursor": cursor, "max_age": max_age})

    def explore_all(self, *, location: Optional[str] = None, detail: Optional[str] = None, enrich: Optional[int] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        Every tour and activity GetYourGuide lists for a place, with the top ones optionally
        carrying full detail.

        Same rows as /activities-all; total is the site's count. Detail (description,
        images, recent reviews) is in a detail object on the top enrich activities.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          location (string): GetYourGuide place slug, e.g. venice-l35 (from /locations)
          detail (string): "true" to add detail to the top activities; "false" for
            listings only. One of: true, false
          enrich (integer): how many top activities get detail when detail=true (1-5)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/explore-all", {"location": location, "detail": detail, "enrich": enrich, "max_age": max_age})

    def locations(self, *, q: Optional[str] = None, limit: Optional[int] = None, offset: Optional[int] = None, fields: Optional[str] = None, cursor: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        GetYourGuide places whose name matches the text, with the place slug the other
        endpoints take as location.

        Relevance order, at most the site's top 20 suggestions. Each place has an id, name,
        type and a descriptor such as 'City in Italy'.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          q (string): name of a city, region, country or attraction (any case, accents
            optional)
          limit (integer): Rows in one page, 1 to 200 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          fields (string): Row fields to keep in a list answer, comma separated (at most
            50). A dot reaches into an object, or into each object of an array (venue.city).
            A name no row has is a 400 that lists the fields a row has
          cursor (string): pagination.next_cursor of the previous page, sent with the same
            other params: the next page of the same stored copy of the list, so a walk never
            skips or repeats a row when the cache refreshes or the site reorders. A cursor
            for other params is 400 invalid_cursor; a copy that is gone is 410
            cursor_expired (start again without cursor)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/locations", {"q": q, "limit": limit, "offset": offset, "fields": fields, "cursor": cursor, "max_age": max_age})

    def search(self, *, q: Optional[str] = None, location: Optional[str] = None, date_from: Optional[str] = None, date_to: Optional[str] = None, min_price: Optional[str] = None, max_price: Optional[str] = None, sort: Optional[str] = None, languages: Optional[str] = None, duration: Optional[str] = None, min_rating: Optional[str] = None, start_time: Optional[str] = None, features: Optional[str] = None, categories: Optional[str] = None, departs_from: Optional[str] = None, page: Optional[int] = None, limit: Optional[int] = None, offset: Optional[int] = None, fields: Optional[str] = None, cursor: Optional[str] = None, max_age: Optional[int] = None) -> Dict[str, Any]:
        """
        One page (24 rows) of GetYourGuide tour and activity search results by text and/or
        place, with filters and sort orders.

        total is the site's own count of results for the query; has_more says whether page+1
        holds more.

        Each successful request uses 5 credits.

        An answer is kept up to 6 hours and given again to the same request; `age` (or the
        `Age` header) says how old it is. Send `max_age` in seconds for a younger one, or
        `max_age=0` to read the site now.

        Parameters:
          q (string): free text as typed in the site's search box (an activity, attraction
            or place). Give q, location or both; with neither, the example search for
            'gondola' runs
          location (string): limit to one place: a place slug from /locations (venice-l35)
            or its numeric id (35)
          date_from (string): only activities available on or after this date
            (YYYY-MM-DD); alone, it searches that one day
          date_to (string): last day of the date range (YYYY-MM-DD); needs date_from
          min_price (string): lowest starting price, in EUR
          max_price (string): highest starting price, in EUR
          sort (string): popularity, price_asc, price_desc or rating_desc; with q the text
            match is weighed in too. One of: popularity, price_asc, price_desc, rating_desc
          languages (string): guide/audio languages, comma separated ISO codes (en, de,
            fr, es, it, ...): activities offered in any of them
          duration (string): durations, comma separated: 0-3h, 3-5h, 5-7h, full-day,
            2-days, 3-days, 4-days, 5-days-plus
          min_rating (string): minimum average rating: 3.0, 3.5, 4.0 or 4.5
          start_time (string): start times, comma separated: morning (before 12 PM),
            afternoon (12-5 PM), evening (after 5 PM)
          features (string): comma separated: private, small-group, skip-the-line,
            wheelchair-accessible, hotel-pickup, originals
          categories (string): category ids, comma separated: the tc<n> in a category page
            address (gondola-tours-tc264 -> tc-264 or 264). With several, the rows of each
            category are merged and total is the sum of their counts
          departs_from (string): departure places, comma separated place slugs or ids from
            /locations
          page (integer): page of the site's results, 24 per page (1 to 34; the site
            serves no pages past about 34). Narrow the query with filters to reach more rows
          limit (integer): Rows in one page, 1 to 200 (default 50)
          offset (integer): Rows to skip before the page starts (default 0)
          fields (string): Row fields to keep in a list answer, comma separated (at most
            50). A dot reaches into an object, or into each object of an array (venue.city).
            A name no row has is a 400 that lists the fields a row has
          cursor (string): pagination.next_cursor of the previous page, sent with the same
            other params: the next page of the same stored copy of the list, so a walk never
            skips or repeats a row when the cache refreshes or the site reorders. A cursor
            for other params is 400 invalid_cursor; a copy that is gone is 410
            cursor_expired (start again without cursor)
          max_age (integer): Serve a stored answer only when it was read at most this many
            seconds ago (0 to 86400); older, the site is read again. Without it a stored
            answer is served up to the operation's x-maviapi-stored-for seconds old. 0 is
            refresh=true. Any other value is 400 invalid_max_age
        """
        return self._get("/search", {"q": q, "location": location, "date_from": date_from, "date_to": date_to, "min_price": min_price, "max_price": max_price, "sort": sort, "languages": languages, "duration": duration, "min_rating": min_rating, "start_time": start_time, "features": features, "categories": categories, "departs_from": departs_from, "page": page, "limit": limit, "offset": offset, "fields": fields, "cursor": cursor, "max_age": max_age})

    def _get(self, path: str, params: Dict[str, Any]) -> Dict[str, Any]:
        query = {}
        for name, value in params.items():
            if value is None:
                continue
            text = str(value).lower() if isinstance(value, bool) else str(value)
            token = "{" + name + "}"
            if token in path:
                path = path.replace(token, urllib.parse.quote(text, safe=""))
            else:
                query[name] = text
        url = self.base_url + path + ("?" + urllib.parse.urlencode(query) if query else "")
        request = urllib.request.Request(
            url,
            headers={
                "Authorization": "Bearer " + self.api_key,
                "Accept": "application/json",
                "User-Agent": "getyourguide-unofficial-sdk/0.1.0 (python)",
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                return json.loads(response.read())
        except urllib.error.HTTPError as error:
            body = error.read().decode("utf-8", "replace")
            try:
                detail = json.loads(body)
            except ValueError:
                detail = None
            if not isinstance(detail, dict):
                detail = {}
            raise ApiError(
                error.code,
                str(detail.get("error", "http_error")),
                str(detail.get("message", body[:200])),
            ) from None
