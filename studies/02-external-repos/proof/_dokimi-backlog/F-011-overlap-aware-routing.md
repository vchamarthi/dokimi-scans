# F-011 Report overlapping skills as a boundary problem, not only as misses (feature)

**Seen:** uxl-sycl-build-debug picked for 6/12 of its own queries; the "wrong" picks were library skills whose descriptions also cover link and runtime errors.
**Design:** when two skills take each other's queries above a threshold, print a "boundary" finding naming the shared terms from both descriptions (lexical diff) and suggest either a description boundary sentence or `acceptable` alternatives (the per-query alternatives already added upstream, #915).
**Test:** two fixture skills with shared terms; assert the boundary finding and the shared-term list.
