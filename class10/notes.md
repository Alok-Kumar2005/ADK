## Streaming

1. SSE Streaming: Server-Sent Events (SSE) is a standard describing how servers can initiate data transmission towards browser clients once an initial client connection has been established. It is commonly used to send real-time updates to the client from the server.
2. Bidirectional Streaming: Bidirectional streaming allows both the client and server to send a sequence of messages using a single connection. This is useful for real-time applications where both parties need to communicate continuously.


- In ADK, streaming output is in events
- and after all events are sent, the final output is sent as a final event
- means a last event that contains all content of events in that one.


#### Streaming with callbacks
- there is one 1 issue in callbacks and streaming
- In after_model_callback, if you want to stream the output, you need to return a generator function that yields the output in chunks.