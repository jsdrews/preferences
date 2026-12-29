# Go practices

How Go code is written and structured. Go is the [default language](../../stack/go.md).

<!-- kb:index -->
- [Go context and concurrency](./context-and-concurrency.md) - ctx is the first parameter of anything that blocks and is never stored; goroutines are rare, owned, awaited and cancellable; servers shut down gracefully; concurrent code runs under -race.
- [Go errors](./errors.md) - Wrap errors with context using %w and check them with errors.Is/As; export sentinel errors for conditions callers act on; no panic outside impossible states; handle or return an error, never both.
- [Go generics](./generics.md) - Use generics where they remove real duplication across types (collections, typed containers like tuilib's remote.Seekable[T]); not for a single type or to look abstract.
- [Go interfaces](./interfaces.md) - Concrete types first — accept interfaces, return structs; interfaces are small, defined and usually unexported by the consumer, and added only when a second implementation or a boundary needs one, never just for mocking.
- [Go project layout](./project-layout.md) - Go repos follow golang-standards/project-layout — cmd/ for binaries, internal/ for private code, pkg/ only for code meant to be imported, plus api/, web/, deployments/, scripts/, test/ and docs/ as needed.
- [Go testing libraries](./testing.md) - Stdlib testing only — table-driven t.Run subtests, golden files with -update — adding a library only for what stdlib can't do (rapid for properties, goleak for leaks); native go test -fuzz for fuzzing.
<!-- /kb:index -->
