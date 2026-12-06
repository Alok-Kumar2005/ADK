### Sessions
- we store the user chat in the database so that user can chat in future or retrive there chats as per requirements


### Events
- An event is a recorded of one thing that happened during a conversation. a session's conversation history is an orderedlist of events.

- what inside one event
Field        meaning
author          who produced it: "user" or the agent
content         the actual payload: text, a tool call, or a result
id              unique id of this event
timestamp       when it happened
invocation_id   which turns it belongs to 


### SessionService
- We now know a session hold a conversation, and its history ia a list of event. but two question remain
    -- Where are sessions stored? in memory, in a file, in a database, in the cloud?
    -- who created them, fetches them, adds new events to them and delete them
- the answer to both in the SessionService
    -- a SessionService is the component that stores sessions and manages them: 
        it creates, retrieves, updated and delete them

![Agent Image](sessionService.png)
![Agent Image](typesOfSessionService.png)


- There is also BaseSessionService, the parent class of all three
- we can subclass it to store sessions anywhere, such as redis or MongoDB



### Runners
-- it is the part of ADK that exectures a conversation turn. 
- You give it a user message and say which session it belog to. 
it does all the work needed to produce an answer, and records every step in that session.

![Agent Image](runner.png)


- A Session = one chat thread.
- Events = individual messages/actions inside that chat.
- SessionService = the storage manager that saves and retrieves chats.
- Runner = the worker that handles each new message and generates responses.