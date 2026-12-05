// Unofficial GetYourGuide API client for JavaScript and TypeScript.
// Not affiliated with GetYourGuide. Endpoint reference: https://maviapi.com/apis/getyourguide

export const DEMO_KEY = "mvk_test_playground_5f3c1a8d";

/** An error status answered by the API. */
export class ApiError extends Error {
  constructor(status, code, message) {
    super(`${status} ${code}: ${message}`);
    this.name = "ApiError";
    this.status = status;
    this.code = code;
  }
}

export class GetyourguideClient {
  /**
   * With no apiKey it uses the MAVIAPI_API_KEY environment variable, then the
   * shared demo key.
   */
  constructor({ apiKey, baseUrl, timeout = 120_000, fetch: fetcher } = {}) {
    const env = globalThis.process?.env ?? {};
    this.apiKey = apiKey || env.MAVIAPI_API_KEY || DEMO_KEY;
    let root = baseUrl || env.MAVIAPI_BASE_URL || "https://api.maviapi.com";
    while (root.endsWith("/")) root = root.slice(0, -1);
    this.baseUrl = root + "/v1/sites/getyourguide";
    this.timeout = timeout;
    this.fetch = fetcher ?? ((...args) => globalThis.fetch(...args));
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
   */
  activitiesAllByLocation(params) {
    return this.request("/activities-all/{location}", params, ["location"]);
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
   */
  activitiesByLocation(params) {
    return this.request("/activities/{location}", params, ["location"]);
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
   */
  activityFullById(params) {
    return this.request("/activity-full/{id}", params, ["id"]);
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
   */
  activityById(params) {
    return this.request("/activity/{id}", params, ["id"]);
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
   */
  catalog(params = {}) {
    return this.request("/catalog", params, []);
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
   */
  explore(params = {}) {
    return this.request("/explore", params, []);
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
   */
  exploreAll(params = {}) {
    return this.request("/explore-all", params, []);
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
   */
  locations(params = {}) {
    return this.request("/locations", params, []);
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
   */
  search(params = {}) {
    return this.request("/search", params, []);
  }

  /** GET one endpoint path. Parameters named in the path go there, the rest in the query. */
  async request(path, params = {}, required = []) {
    for (const name of required) {
      if (params[name] == null) throw new TypeError(`Missing required parameter: ${name}`);
    }
    const query = new URLSearchParams();
    for (const [name, value] of Object.entries(params)) {
      if (value == null) continue;
      const token = `{${name}}`;
      if (path.includes(token)) path = path.replace(token, encodeURIComponent(String(value)));
      else query.set(name, String(value));
    }
    const search = query.toString();
    const response = await this.fetch(this.baseUrl + path + (search ? `?${search}` : ""), {
      headers: {
        Authorization: `Bearer ${this.apiKey}`,
        Accept: "application/json",
        "User-Agent": "getyourguide-unofficial-sdk/0.1.0 (javascript)",
      },
      signal: AbortSignal.timeout(this.timeout),
    });
    const text = await response.text();
    let body = null;
    try {
      body = JSON.parse(text);
    } catch {}
    if (!response.ok) {
      throw new ApiError(response.status, body?.error ?? "http_error", body?.message ?? text.slice(0, 200));
    }
    return body;
  }
}
