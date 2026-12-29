# Observation

Ask what the instrument or source could actually establish.

- Trace a disputed requirement to its governing source and applicable version. An example demonstrates a choice. A dashboard or release note establishes what its author reports. Check the underlying measurement before claiming independent confirmation.
- For a missing event, trace the path from occurrence through emission, sampling, transport, retention and query filters. A negative result rules out an event only where the observation path reliably covers it.
- Preserve the population and time window. A count of successful requests tells you nothing about requests omitted after a timeout.

For example, an empty retry dashboard during a collector outage supports only a statement about the dashboard. Consult a complete attempt history keyed by request ID before concluding that retries stopped.
