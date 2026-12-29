# First principles

Start with the work that must happen and what must remain true. Trace the proposed change through an operation or state transition to a user-visible result. Separate necessary constraints from choices inherited from the current implementation.

Pick an intermediate signal that should move if the explanation is right. Measure the outcome separately. A faster request alone cannot identify which operation got cheaper.

For example, coalescing concurrent reads should reduce backend fetches per key during overlapping requests. Compare against independent reads with the same overlap and verify each caller receives the correct version. If latency falls while fetch counts stay fixed, preserve the timing result and reconsider the explanation.

For speculative architecture, compare the smallest viable alternative against the extra component under the pressure it is supposed to relieve. Identify a result that would justify leaving the component out.
