# API design

A standard for HTTP APIs, written [spec-first](../spec-first-apis.md).

<!-- kb:index -->
- [API authentication](./authentication.md) - APIs take OAuth 2 access tokens as Bearer (never ID tokens); browser apps keep no tokens in JavaScript (a backend-for-frontend with an HttpOnly session cookie); services use client credentials or workload identity; authorise by scope at the boundary; only rate-limited public reads are anonymous.
- [API casing follows the implementation language](./casing.md) - An API's casing follows its implementation language — Python APIs are snake_case throughout, all other APIs camelCase throughout (JSON fields, query parameters, path parameters); Python code is always snake_case.
- [API data formats](./data-formats.md) - Timestamps are RFC 3339 UTC instants (date-time) and plain dates are date; IDs are opaque strings — UUIDs for generated entities, slugs for natural keys; enums are lower-case strings; durations are ISO 8601 or integers with the unit in the name.
- [API errors are RFC 9457 Problem Details](./errors.md) - Errors are returned as RFC 9457 Problem Details (application/problem+json); 400 malformed and 422 unservable are refusals not to retry, 404 missing, 409 conflict, 5xx/429/timeouts the only retryable errors; never 200 with an error body.
- [API filtering and sorting](./filtering-and-sorting.md) - Equality filters are field=value with comma-separated values ORed and fields ANDed; comparisons use the same operators in each language's style — start_time__gte (Python) or startTime[gte] (others); free text is one text parameter; sort=field,-other, with unsupported sorts refused with 422.
- [API limits and runtime validation](./limits-and-validation.md) - Requests are validated against the OpenAPI spec by middleware because generated code doesn't enforce its bounds; every input is bounded; callers are rate-limited with 429 and Retry-After; limits are documented in the spec.
- [API pagination](./pagination.md) - Seekable collections page with limit/offset and return a total; anchored collections page with an opaque cursor (after/before) and no total; lists always return an object envelope; no page numbers or Link-header paging.
- [API resources and URLs](./resources-and-urls.md) - Plural nouns for collections with IDs for items, nested one level; non-CRUD actions are POST verb sub-resources; one path prefix; operationIds are verbNoun; a semver spec version with no URL version until a breaking change.
- [API writes](./writes.md) - POST creates (201 + Location) with Idempotency-Key for safe retries; PATCH is JSON Merge Patch; long work returns 202 with an operation resource; DELETE is idempotent 204; batch endpoints exist for writing many entities in one request.
- [Batch writes](./batch-writes.md) - Write many entities in one POST /<collection>/batch request; items succeed or fail independently, already-applied items are skipped so retries are safe, and the response reports every item's outcome in order.
<!-- /kb:index -->
