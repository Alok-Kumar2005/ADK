# State Management

### Key Properties of State Management
1. every session has one, starting empty
2. It's stored by the session service, alongside the session's events, so it's in memory or a database depending on which service you use.
3. The agent, its tools and your code can all read and write

### ADK has 4 state scopes
1. Session: "facts about this conversation" - a new chat starts empty.
2. User: "facts about this user" - they follow the user into every new chat. ( kind a long term memory for the user, but not for the app )
3. App: "facts about the whole app" one value shared across all users and sessions - stored in the app service, and is available to all agents and tools for this app.
4. Temp: "scratch paper for this turn" - tools can pass data within one request; it's gone after the reply

### Common use cases of state in ADK
1. Remembering facts about the user, like their name, email, preferences, etc. -- (User scope)
2. Tracking whats being built in this cnversation (session scope)
3. App wide settings and shared values (app scope)
4. sharing data between tools and agents (session scope)