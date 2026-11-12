---
tags:
  - sp
  - exam
aliases:
  - SWE 4537 Quiz 1 Study Guide
---
(づ｡◕‿‿◕｡)づ [[Index]] ・ [[SWE 4537 - Server Programming]] ・ MVC links to [[SWE 4501 - Design Patterns]] ・ sockets and ports link to [[CSE 4501 - Operating Systems]]

# SWE 4537: Server Programming: Study Guide
### Lecture 1 (The Client & Server) + Lecture 2 (Web Services, Web API, REST, MVC)

> **How to read this guide**
> - Every topic follows the same recipe: **Imagine this → Bookish definition → Easy definition → Real-world example → Types/subtypes → Gap alert**.
> - `[Slides L1: n]` / `[Slides L2: n]` = the slide number in the lecture PDF.
> - **Past papers:** none were uploaded, so nothing is tagged `[EXAM-CRITICAL]`. Instead I tagged `[QUIZ-LIKELY]` on topics that are easy to turn into scenario questions and `[GAP-PRONE]` on topics students most often mix up. That is my judgment, not from a real paper.
> - Lines marked **(extra, beyond slides)** are standard knowledge I added for understanding. Your slides do not say it, so verify against your instructor's wording before using it in an answer.

---

## 0. INDEX

| # | Topic | Lecture · Slides |
|---|---|---|
| **PART A: LECTURE 1** | | |
| 1.1 | The Client–Server model (big picture) | L1 · 3 |
| 1.2 | Web Client | L1 · 4 |
| 1.3 | Web Server (hardware, software, static vs dynamic) | L1 · 5–8 |
| 1.4 | Web Application (frontend vs backend) | L1 · 9 |
| 1.5 | IP address | L1 · 10 |
| 1.6 | Port number (well-known vs temporary) | L1 · 10 |
| 1.7 | Socket | L1 · 11 |
| 1.8 | URL and its parts | L1 · 11–12 |
| 1.9 | HTTP: features | L1 · 13 |
| 1.10 | HTTP message anatomy | L1 · 14 |
| 1.11 | HTTP request message | L1 · 15–17 |
| 1.12 | HTTP response message and status codes | L1 · 18–19 |
| **PART B: LECTURE 2** | | |
| 2.1 | Web Application vs Web Service | L2 · 3–4 |
| 2.2 | Paradigms: RPC | L2 · 5 |
| 2.3 | Paradigms: SOAP and WSDL | L2 · 5–8 |
| 2.4 | API | L2 · 9–11 |
| 2.5 | REST: the 6 constraints | L2 · 12 |
| 2.6 | REST vs RPC: resources (nouns) vs actions (verbs) | L2 · 13–15 |
| 2.7 | More HTTP methods: HEAD, PATCH, OPTIONS | L2 · 16 |
| 2.8 | Representation and content negotiation | L2 · 17 |
| 2.9 | Statelessness (REST's key constraint) | L2 · 18 |
| 2.10 | The "Big Messy File" problem | L2 · 19–21 |
| 2.11 | Architectural pattern: MVC (Model, Controller, View) | L2 · 22–27 |
| **PART C: PRACTICE** | | |
| C1 | Numeric and trace drill banks | end of guide |
| C2 | Q&A practice session (48 questions, mostly scenario-based) | end of guide |

### 0.1 The big picture (how every topic connects)

![Big-picture map of every topic in both lectures. Solid arrows are "contains/leads to"; dashed arrows are cross-lecture links.](BIG.png)

*Figure 0.1: Big-picture map (made for this guide from the slide topics).*

**Same map as text (fallback if your viewer hides images):**

```
HOW THE WEB WORKS
│
├── LECTURE 1: who talks, where, in what language
│   ├── 1. Client–Server model
│   │     ├── Web Client (browser / app)
│   │     ├── Web Server (hardware + software; static vs dynamic)
│   │     └── Web Application (frontend + backend)
│   ├── 2. Digital Address
│   │     ├── IP address (WHICH MACHINE)
│   │     ├── Port (WHICH APP on that machine)
│   │     ├── Socket = IP : port
│   │     └── URL = scheme://host:port/path?query#fragment
│   └── 3. HTTP (the language)
│         ├── Features: stateless, request–response, methods, caching
│         ├── Request message  = request-line + headers + blank line + body
│         ├── Response message = status-line  + headers + blank line + body
│         └── Status codes 1xx 2xx 3xx 4xx 5xx
│
└── LECTURE 2: what runs on the server, how to organise it
    ├── 4. Web Service (for machines) vs Web App (for humans)
    │     ├── RPC  → "call a function" (brittle)
    │     ├── SOAP → XML, WSDL contract (powerful but heavy)
    │     └── REST → architectural style (simple, scalable)
    ├── API = the public contract of a service ("waiter" / "menu")
    ├── 5. REST: 6 constraints, resources = nouns, verbs = HTTP methods,
    │         representation = JSON, STATELESS
    ├── 6. Problem: all code in one "Big Messy File"
    └── 7. Solution: MVC (Separation of Concerns)
          ├── Model      → data + SQL + business rules
          ├── Controller → receives HTTP, calls Model, builds response
          └── View       → the JSON (for APIs) / HTML (for websites)
```

### 0.2 One-sentence story that ties everything together

> You type a **URL** in a **web client**; it finds the **IP + port** of a **web server**, forms an **HTTP request** (method + path + headers + maybe body), and sends it. The server's **web service/app code** (organised as **MVC**, exposed as a **REST API**) runs the **Controller**, which asks the **Model** to query the **database**, then returns an **HTTP response** (status code + headers + JSON/HTML body). Because HTTP/REST are **stateless**, every request must carry everything the server needs (e.g., a token).

### 0.3 Request lifecycle at a glance (step trace)

```
1. User types URL ────────────────────────────► Web Client (browser)
2. Client reads host + port from URL
3. Client builds HTTP REQUEST  (GET /todos HTTP/1.1 + headers)
4. Request travels over the Internet ─────────► Web Server (listening on port 80/443)
5. Web server hands the request to the app code (Controller)
6. Controller ──► Model ──► Database   (query)
7. Database ──► Model ──► Controller   (raw data back)
8. Controller formats data (JSON) = the "View"
9. Server sends HTTP RESPONSE  (200 OK + headers + body)
10. Client renders / parses it ───────────────► User sees result
```

---

# PART A: LECTURE 1: The Client & Server

---

## 1.1 The Client–Server Model  `[Slides L1: 3]` `[QUIZ-LIKELY]`

**Imagine this:** You're at a restaurant. You (the **client**) never cook. You send an order to the kitchen (the **server**). The kitchen has several stations (grill, salad, dessert), but you only talk to one counter. You get back a plate. Neither side does the other's job.

**Bookish definition:** The client–server model is a distributed computing architecture in which a *client* initiates requests for services or resources and a *server* receives those requests, processes them, and returns responses, typically over a network.

**Easy definition:** One side asks (client), the other side answers (server).

**Real-world example:** Opening `https://www.google.com` in Chrome. Chrome asks, Google's machines answer.

![The Client Server diagram: client side connects through the Internet to the server side, where the web server instructs the application server, which executes the request on the database.](L1-03-03.jpg)

*Figure 1.1 (Slide L1: 3): Client side → Internet → Server side (Web Server → Application Server → Database).*

**What the diagram shows (trace):**
1. The client sends a request across the **Internet** to the **Web Server**.
2. The **Web Server** instructs the **Application Server** to process the request.
3. The **Application Server** executes the request on the **Database**.
4. The answer travels back the same way to the client.

**Types / parts (server side has layers):**

| Part               | Bookish                                                                          | Easy                         | Example            |
| ------------------ | -------------------------------------------------------------------------------- | ---------------------------- | ------------------ |
| Web Server         | Front-facing component that receives HTTP requests and delivers or forwards them | The receptionist at the door | Nginx              |
| Application Server | Executes the application's backend logic on behalf of the web server             | The chef                     | Python/FastAPI app |
| Database           | Persistent store of the application's data                                       | The pantry                   | MySQL              |

> ⚠ **Gap alert:** In small projects, one program often does both the web-server and application-server job. The *diagram* separates them to show *roles*, not necessarily separate machines.

---

## 1.2 Web Client  `[Slides L1: 4]` `[QUIZ-LIKELY]`

**Imagine this:** A web client is your *remote control* for the internet. You press buttons; it sends signals; it shows you what comes back.

**Bookish definition:** A web client is software running on a user's device (computer, phone, tablet) that is used to access the web by issuing HTTP requests to servers and interpreting the responses.

**Easy definition:** The app on *your* device that talks to the web.

**What it does (4 steps from the slide):**
1. Takes the **URL** you typed (e.g., `https://www.google.com`).
2. Sends an **HTTP request** to the correct server asking for that page.
3. **Receives the response**: code such as HTML, CSS, JavaScript, or data files such as JSON.
4. **Interprets and renders** it into the visual page you see and interact with.

**Real-world examples:** Chrome, Edge, and "any application software that connects to the internet" (slide wording), such as a weather mobile app calling an online service.

**Types / subtypes:**

| Subtype | Bookish | Easy | Example |
|---|---|---|---|
| Browser client | General-purpose client that renders HTML/CSS/JS | Ready-made window to the web | Chrome, Edge |
| Application client | Dedicated software that uses the internet to talk to a server | An app with its own screens | Instagram mobile app |

> ⚠ **Gap alert:** "Client" does **not** mean "a human." It means the *software that sends the request*. A script calling an API is also a client.

---

## 1.3 Web Server  `[Slides L1: 5–8]` `[QUIZ-LIKELY]` `[GAP-PRONE]`

**Imagine this:** The word "server" is used for *two things*, like the word "bank": the physical building and the system of rules running inside. Same with "web server": the box *and* the program.

![Photo of server racks, representing the hardware sense of "web server".](L1-05-05.jpg)

*Figure 1.2 (Slide L1: 5): Server racks, the **hardware** meaning of web server.*

**Bookish definition:** A web server is a system that stores, processes, and delivers web content to clients. The term denotes either the hardware that hosts site data and applications, or the software that understands URLs and HTTP.

**Easy definition:** The computer (and the program on it) that keeps websites and hands them to anyone who asks.

**Real-world example:** An Nginx program running on a rented cloud machine serves `www.example.com`.

**Meaning 1 vs Meaning 2:**

| Type | Bookish | Easy | Example |
|---|---|---|---|
| **Hardware** | Physical computer (or virtual machine) storing all the website's data and web applications | The machine | A rack server, or a cloud VM |
| **Software** | Application running on that hardware; its main job is to understand URLs and HTTP | The program | Apache, Nginx, Microsoft IIS |

**What it does (3 duties):**
1. **Receives requests**: always "on" and **listening**.
2. **Processes requests**: depends on what was asked:
   - *Static file* → just find that file.
   - *Dynamic request* → run the web application's **backend code**.
3. **Sends a response**: packages the file/data into an **HTTP response with a status code**.

**Static vs Dynamic web server:**

| Type | Bookish | Easy | Example |
|---|---|---|---|
| **Static** | Sends stored files as-is to the client | Hands over a printed brochure, same for everyone | A college "About us" page |
| **Dynamic** | Works with other components (application server, database) to generate content on the fly, possibly personalised | Cooks the meal fresh for each customer | "Welcome, Rahim, your grades are…" |

**Examples named in the slides:** Apache HTTP Server, Nginx (pronounced "Engine-X"), Microsoft IIS (Internet Information Services).

> ⚠ **Gap alert 1:** If asked "what is a web server?" and you only say "a computer," you lose half the answer. Mention **hardware AND software**.
> ⚠ **Gap alert 2:** Chrome is a **client**, not a web server.

---

## 1.4 Web Application (Web App)  `[Slides L1: 9]` `[QUIZ-LIKELY]` `[GAP-PRONE]`

**Imagine this:** A web app is a *two-part toy*: one half stays in your hand (the buttons and screen), the other half lives in the factory (the rules and storage). You press a button, and the factory half does the real work.

**Bookish definition:** A web application is a dynamic, interactive program accessed from a browser that executes partly on the client side and partly on the server side. Many users access the same deployed application, but each may have different sessions, permissions, and data.

**Easy definition:** A website that *does things* (not just displays pages), split between your browser and a server.

**Real-world examples (from slide):** Gmail, Outlook 365, Google Workspace (Docs, Sheets), Microsoft Office Online, Facebook, X (Twitter), Instagram.

**Parts:**

| Part | Bookish | Easy | Example |
|---|---|---|---|
| **Client-side (Frontend)** | Runs in the browser; responsible for the user interface | What you see and click | The Gmail inbox screen |
| **Server-side (Backend)** | Runs on the web server; contains the "business logic" | The hidden rules and data handling | Checking your password, fetching your emails |

> ⚠ **Gap alert:** Same app, **many users**, but each has different **sessions, permissions, data** (your Gmail ≠ my Gmail).

---

## 1.5 IP Address  `[Slides L1: 10]` `[QUIZ-LIKELY]`

**Imagine this:** An IP address is the **street address of a building**. It tells the postman *which building*, not which flat inside.

**Bookish definition:** An Internet Protocol (IP) address is a unique numerical label assigned to every device on a network. Its single purpose is identification within a network.

**Easy definition:** The device's number on the network.

**Real-world example (slide):** `172.217.14.228` (a Google server address).

> ⚠ **Gap alert:** IP = which **device**. It does *not* say which **program** on the device. That is the port's job.

---

## 1.6 Port Number  `[Slides L1: 10]` `[QUIZ-LIKELY]` `[GAP-PRONE]`

**Imagine this:** If the IP address is the building, the **port is the flat number**. One building (machine) can have many flats (programs). The postman needs both.

**Bookish definition:** A port number is a 16-bit number (0 to 65535) used to identify a specific application or service on a machine.

**Easy definition:** A door number that tells the computer *which program* should receive the message.

**Types:**

| Type | Bookish | Easy | Example |
|---|---|---|---|
| **Server (well-known) ports** | Standardised, predictable ports on which a server listens for incoming requests | Fixed, famous door numbers everyone knows | **80** = HTTP, **443** = HTTPS |
| **Client (temporary) ports** | Private ports a client opens for itself for the duration of communication; generally high-valued | A random temporary door your side opens so replies know where to return | **51255** (in socket `192.168.1.10:51255`) |

![IP and Port slide: IP address definition, port number definition, server (well-known) ports vs client (temporary) ports.](L1-10-10.jpg)

*Figure 1.2b (Slide L1: 10): IP address and Port number, with server ports (80 HTTP, 443 HTTPS) vs client ports.*

**Math fact (from "16-bit"):** number of ports = 2¹⁶ = 65 536, ranging 0 … 65 535. See the **Port-arithmetic drills** in Part C.

> ⚠ **Gap alert:** The *server* side port is **predictable** (80/443). The *client* side port is **temporary and high**. Don't mix them up.

---

## 1.7 Socket  `[Slides L1: 11]` `[GAP-PRONE]`

**Imagine this:** IP + port = *"Building 12, Flat 5"*. A **socket** is the **actual letterbox at that address** that your program uses to send and receive mail.

**Bookish definition:** An IP address and a port identify a network endpoint. A socket is the software endpoint used for network communication.

**Easy definition:** The "plug" a program uses to talk over the network, identified by IP:port.

**Real-world example (slide):** `192.168.1.10 : 51255`.

![The Full Address (Part I) slide: Socket and URL definitions.](L1-11-11.jpg)

*Figure 1.3 (Slide L1: 11): "The Full Address (Part I)": Socket (IP + port, e.g. 192.168.1.10 : 51255) and URL.*

> ⚠ **Gap alert:** IP alone = a device. IP + port = an endpoint. **Socket = the software endpoint at that IP:port.** In a real conversation *both* sides have a socket: the client's (e.g., `192.168.1.10:51255`) and the server's (e.g., `172.217.14.228:443`).

---

## 1.8 URL (Uniform Resource Locator)  `[Slides L1: 11–12]` `[QUIZ-LIKELY]`

**Imagine this:** A URL is a **complete postal instruction on one line**: *which postal system, which building, which flat, which room, which shelf*.

**Bookish definition:** A Uniform Resource Locator is the human-readable address that ties together the protocol, host, port, and resource location. It is the single instruction a client uses to find the right server and resource.

**Easy definition:** The web address you type.

**Real-world examples (slide):**
- `https://www.example.com:8080/products?id=123`
- `https://en.wikipedia.org/wiki/Web%20server#Hardware`

**Anatomy (type → part → meaning):**

| Part | In example | Bookish | Easy |
|---|---|---|---|
| `https://` | scheme/protocol | The protocol/language for the client–server conversation | *How* to talk |
| `www.example.com` | hostname / domain | Human-friendly name for the server | *Who* to talk to (readable name) |
| `:8080` | port number | Port on which the server listens | *Which door* (if omitted, defaults apply: 80/443) |
| `/products` | URL path | Specifies the resource the client wants | *What* you want |
| `?id=123` | query parameter | Extra key=value data passed to the resource | A *filter / detail* |
| `%20` | URL encoding | Encoded representation of a special character (here, a space) | A safe way to write "space" in a URL |
| `#Hardware` | fragment locator | Optional final part | A *bookmark inside the page* |

![URL deconstruction slide with colour-coded parts.](L1-12-12.jpg)

*Figure 1.4 (Slide L1: 12): URL deconstruction. Purple = first example; orange = second example.*

**Trace example:** `https://www.example.com:8080/products?id=123`
1. Use **HTTPS** to talk.
2. Find the server named **www.example.com**.
3. Knock on door (**port**) **8080**.
4. Ask for the **/products** resource.
5. With the extra info **id=123**.

> ⚠ **Gap alert (extra, beyond slides):** The default port when none is written is 80 for `http` and 443 for `https`, matching the well-known ports on slide 10. The fragment `#...` is normally handled by the browser (it scrolls to that section) and not used by the server to pick a resource.

---

## 1.9 HTTP (Hypertext Transfer Protocol): Features  `[Slides L1: 13]` `[QUIZ-LIKELY]` `[GAP-PRONE]`

**Imagine this:** HTTP is the **language and etiquette** between customer and shop: how to ask politely, how to reply, how to say "not found."

**Bookish definition:** HTTP is the set of rules (protocol) that web clients and web servers use to communicate with each other.

**Easy definition:** The agreed language of the web.

**Four basic features (each is a "type"):**

| Feature | Bookish | Easy | Example |
|---|---|---|---|
| **Stateless** | Each request is treated as new; client and server forget each other after a request completes unless cookies, tokens, or sessions are used | Goldfish memory: every visit starts from zero | You log in, then open another page; without a cookie/token, the server doesn't know you |
| **Request–Response model** | A client sends a request and the server returns a response; the underlying connection may be reused for multiple exchanges | Ask → answer | Browser asks for `/home`, server returns the page |
| **HTTP Methods** | Defined verbs for different actions such as GET, POST, PUT and more | Action words | GET = read; POST = send data |
| **Caching support** | Storing copies of responses and reusing them later to improve performance | Keeping a photocopy so you don't ask again | Browser reloads a logo from its saved copy |

![HTTP Protocol slide listing the four basic features: stateless, request-response model, HTTP methods, caching support.](L1-13-13.jpg)

*Figure 1.4b (Slide L1: 13): HTTP definition and its four basic features.*

> ⚠ **Gap alert (most common mistake):** "Stateless" does **not** mean "the website can't remember me." Sites *do* remember you, but only by adding **cookies, tokens, or sessions** on top of HTTP. HTTP itself forgets.

---

## 1.10 The HTTP Message  `[Slides L1: 14]` `[QUIZ-LIKELY]`

**Imagine this:** An HTTP message is a **letter**: the first line says what the letter is about, then a block of labels (headers), then a blank line, then the letter's contents (body).

**Bookish definition:** An HTTP message is either a *request* sent from client to server or a *response* sent from server to client. Both share the same four-part structure.

**Easy definition:** The "packet of words" HTTP sends.

![The HTTP Message slide: request and response side by side with start line, headers, empty line and body.](L1-14-14.jpg)

*Figure 1.5 (Slide L1: 14): Request (left) vs Response (right), each with Start Line, Headers, Empty Line, Body.*

| Part | In the request (POST /users) | In the response (201 Created) |
|---|---|---|
| **Start line** | `POST /users HTTP/1.1` | `HTTP/1.1 201 Created` |
| **Headers** | `User-Agent`, `Host`, `Accept-Language`, `Connection`, `Content-Type` | `Server`, `Date`, `Content-Length`, `Content-Type`, `Connection` |
| **Empty line** | separates headers from body | same |
| **Body** | JSON with firstName, lastName, email | JSON with a message and the new user's id |

---

## 1.11 HTTP Request Message  `[Slides L1: 15–17]` `[QUIZ-LIKELY]`

**Imagine this:** Ordering at a counter: *"I want (method) the item at this shelf (URI) in this menu version (HTTP version). Also: I'm from this town, I speak English (headers). Here's my form (body)."*

![HTTP Request Message structure.](L1-15-15.jpg)

*Figure 1.6 (Slide L1: 15): Request message with Request Line, Headers, Empty Line, Body.*

**Bookish definition:** An HTTP request message has four components: (1) a request-line `<Method> <Request-URI> <HTTP-Version>`, (2) zero or more header fields each followed by CRLF, (3) an empty line (nothing before the CRLF) marking the end of the headers, and (4) an optional message body.

**Easy definition:** *What I want + extra info about me + (sometimes) the data I'm sending.*

### 1.11.1 Request methods (types)  `[Slides L1: 16]`

![HTTP Request Message Part II slide: GET, POST, PUT, DELETE definitions.](L1-16-16.jpg)

*Figure 1.6b (Slide L1: 16): The four request methods covered in Lecture 1.*

| Method | Bookish | Easy | Example |
|---|---|---|---|
| **GET** | Retrieves information from the given server using a given URI | "Show me" | `GET /products?id=123` |
| **POST** | Sends data to the server (e.g., customer information, file upload) using HTML forms | "Here, take this data" | Submitting a signup form |
| **PUT** | Replaces all current representations of the target resource with the uploaded content | "Replace it with this" | Replace profile #5 completely |
| **DELETE** | Removes all current representations of the target resource given by URI | "Remove it" | Delete post #9 |

> See Lecture 2 (§2.7) for **HEAD, PATCH, OPTIONS**.

### 1.11.2 Request headers and body  `[Slides L1: 17]`

| Part | Bookish | Easy | Example |
|---|---|---|---|
| **Request headers** | Allow the client to pass additional information about the request and about the client itself | Extra labels on the envelope | `User-Agent: curl/7.16.3`, `Accept-Language: en-us` |
| **Message body** | The content sent to the server. Empty for GET; contains data for POST/PUT | The letter's contents | JSON `{ "firstName": "Tutorials" ... }` |

> ⚠ **Gap alert:** "CRLF" = carriage-return + line-feed = the "end of line" marker. The **empty line** after the headers is what tells the server "headers are over, the body begins."

---

## 1.12 HTTP Response Message and Status Codes  `[Slides L1: 18–19]` `[QUIZ-LIKELY]` `[GAP-PRONE]`

**Imagine this:** The shop's reply: first a **verdict stamp** ("Done!" / "We don't have it" / "Our kitchen is on fire"), then notes about the shop, then the goods.

![HTTP Response Message structure.](L1-18-18.jpg)

*Figure 1.7 (Slide L1: 18): Response message with Status Line, Headers, Empty Line, Body.*

**Bookish definition:** An HTTP response has four components: (1) a status-line `<HTTP-Version> <Status-Code> <Reason-Phrase>`, (2) zero or more header fields each followed by CRLF, (3) an empty line marking the end of the headers, and (4) an optional message body.

**Easy definition:** *Verdict + info about the reply + (usually) the content.*

**Real-world example:** `HTTP/1.1 201 Created` followed by JSON describing the newly created user.

### 1.12.1 Status code classes (types)  `[Slides L1: 19]`

![Status Code and Response Header slide.](L1-19-19.jpg)

*Figure 1.8 (Slide L1: 19): The five status-code classes and the response header definition.*

A status code is a **3-digit integer**; the **first digit** defines the class; the last two digits have no categorisation role.

| Class | Name | Bookish | Easy | Example |
|---|---|---|---|---|
| **1xx** | Informational | The request was received and the process is continuing | "Got it, working on it" | 100 Continue |
| **2xx** | Success | The action was successfully received, understood and accepted | "Done!" | 200 OK, 201 Created |
| **3xx** | Redirection | Further action must be taken to complete the request | "Go ask over there" | 301 Moved Permanently |
| **4xx** | Client Error | The request contains incorrect syntax or cannot be fulfilled | "*You* asked wrong" | 404 Not Found |
| **5xx** | Server Error | The server failed to fulfil an apparently valid request | "*We* messed up" | 500 Internal Server Error |

*(Specific numbers like 100, 301, 404, 500 are standard examples I added; the slides give only the classes, plus 200 OK and 201 Created from figures.)*

### 1.12.2 Response headers  `[Slides L1: 19]`

**Bookish:** Response headers allow the server to pass additional information about the response that cannot be placed in the status line; these fields give information about the server.
**Easy:** Notes the server attaches to its reply.
**Example (from slide 14):** `Server: Apache/2.2.14 (Win32)`, `Content-Type: application/json`, `Content-Length: 88`.

> ⚠ **Gap alert:** Quick memory trick: **4 = "you" did it wrong, 5 = "server" did it wrong.** If the request was valid and the server crashed, it is 5xx, not 4xx.

---


# PART B: LECTURE 2: Web Services, Web API, REST, MVC

**Bridge from Lecture 1 (slides L2: 2–3):** A browser (client) sends an HTTP request to a server at an IP and port; the server processes it and replies with an HTTP response (e.g., `200 OK` + HTML). Lecture 2 asks: *what is the actual program on the server that listens for requests, decides what to do, and creates the response?* **Answer: a Web Service** (in its broadest sense).

---

## 2.1 Web Application vs Web Service  `[Slides L2: 4]` `[QUIZ-LIKELY]` `[GAP-PRONE]`

**Imagine this:** A car factory. The **fully assembled car** is for a human to drive. The **engine** sold to other factories is for other machines to use. Same company, different customer.

![Key Distinction: App vs Service slide.](L2-04-04.jpg)

*Figure 2.1 (Slide L2: 4): Web Application (for humans, fully assembled car, sends HTML/CSS/JS) vs Web Service (for machines, the engine, sends JSON/XML).*

| Type | Bookish | Easy | Example |
|---|---|---|---|
| **Web Application (for humans)** | A program whose primary user is a human and whose output is a User Interface; responds with HTML, CSS and JavaScript for a browser to render | The finished car | Facebook in your browser |
| **Web Service (for machines)** | A program whose primary user is another program and whose output is raw data; responds with JSON (or XML) for another program to parse and use | The engine | A weather server returning `{"temp": 31}` to a phone app |

> ⚠ **Gap alert:** The **user of a web service is a program**, so there is no pretty page, just **data** (JSON/XML). Recall Lecture 1: a web *application* has frontend + backend; the backend is often exposed as a web service.

---

## 2.2 Paradigm 1: RPC (Remote Procedure Call)  `[Slides L2: 5, 11, 13]` `[QUIZ-LIKELY]`

**Imagine this:** Shouting into the kitchen: *"getMeSteak()!"* If the chef's function is actually called `fetchSteak(temp)`, nothing happens.

![Paradigms of Web Services slide: RPC and SOAP.](L2-05-05.jpg)

*Figure 2.2 (Slide L2: 5): RPC (simple but brittle) and SOAP (powerful but heavyweight).*

**Bookish definition:** RPC is a paradigm in which client code invokes a function located on a remote server as though it were a local function call.

**Easy definition:** "Just call a function on another server."

**Real-world example:** Client code calls `getUsers()` or `calculateTotal(orderID)`.

**Weaknesses (from slide):** It is **brittle**: what if the server renames the function? And how do you **discover** which functions exist?

> ⚠ **Gap alert:** RPC endpoints are **verbs/actions** (`/getAllTodos`, `/createNewTodo`). Every new need → **new function → new endpoint** (`/getAllTodosByDate`).

---

## 2.3 Paradigm 2: SOAP and WSDL  `[Slides L2: 5–8, 11]` `[QUIZ-LIKELY]` `[GAP-PRONE]`

**Imagine this:** The waiter hands you a **legal document in Latin** (the WSDL, written in XML). You must fill a specific form *exactly* to order (the SOAP message). Precise, safe, but slow and painful.

### 2.3.1 SOAP (Simple Object Access Protocol)

**Bookish definition:** SOAP is a formal protocol (a strict set of rules) for web services that uses complex XML for all messages and a rigid contract (WSDL) defining all functions.

**Easy definition:** The strict, XML-based "order form" format.

**Pros:** very powerful (built-in security, transactions). **Cons:** very **heavyweight** and complex.

### 2.3.2 WSDL (Web Services Description Language)

**Bookish definition:** WSDL is an XML-based file that acts as a formal "contract" or "user manual" for a web service; it tells a client application *exactly* how to structure a request and what to expect in response.

**Easy definition:** The service's **menu/manual** (SOAP is the **order**).

| | Bookish | Easy |
|---|---|---|
| **WSDL** | The description of the service | The **menu** |
| **SOAP** | The message format | The **order** you place |

You read the WSDL to learn how to build the SOAP message.

### 2.3.3 The 5 key components of a WSDL file  `[Slides L2: 7]`

| Element      | Question it answers               | Easy                               | Example from slide 8                            |
| ------------ | --------------------------------- | ---------------------------------- | ----------------------------------------------- |
| `<types>`    | What are the data types?          | The vocabulary                     | `UserID` is `xs:int`, `UserName` is `xs:string` |
| `<message>`  | What do the payloads look like?   | The shape of each request/response | `getUserRequest`, `getUserResponse`             |
| `<portType>` | What are the abstract operations? | The list of functions              | `getUser`                                       |
| `<binding>`  | What protocol do we use?          | The language to speak              | SOAP                                            |
| `<service>`  | Where is the service's URL?       | The address                        | `http://api.example.com/UserService`            |

![Simplified WSDL Example showing the five WSDL parts as XML.](L2-08-08.jpg)

*Figure 2.3 (Slide L2: 8): Simplified WSDL example, five commented sections: types, messages, portType, binding, service.*

> ⚠ **Gap alert:** Easy memory chain: **Types → Messages → Operations (portType) → Binding (protocol) → Service (address)**: *what data → what packets → what actions → how to send → where to send.*

---

## 2.4 API (Application Programming Interface)  `[Slides L2: 9–11]` `[QUIZ-LIKELY]` `[GAP-PRONE]`

**Imagine this:** The **restaurant**. You are the *client*. The **kitchen** (data + chefs/logic) is the *web service*. You can't walk into the kitchen. You talk to the **waiter**, and the waiter works from the **menu**. The waiter + menu = the **API**.

**Bookish definition:** An API is the public-facing part of the server: the contract that defines *how* other programs can talk to your service.

**Easy definition:** The rules and doorway other programs must use to talk to your service.

**Three ways the slides describe it:** the "waiter" for the kitchen; the "menu" that lists the rules; the technical specification manual.

![Connecting the Analogy to Theory slide: how RPC, SOAP and REST map onto the restaurant waiter.](L2-11-11.jpg)

*Figure 2.4 (Slide L2: 11): Restaurant analogy. RPC = shout a function name; SOAP = fill a Latin legal form; REST = simple menu with verbs and nouns ("I'll GET the steak").*

| Paradigm | Analogy | Problem |
|---|---|---|
| **RPC** | Shouting `getMeSteak()` into the kitchen | The chef's function might be `fetchSteak(temp)` → mismatch |
| **SOAP** | Legal document (WSDL) in Latin (XML); fill the exact form | Precise but extremely slow and hard to work with |
| **REST** | A simple, well-organised **menu** (API endpoints); use simple words (**Verbs**) to pick items (**Nouns**) | (the preferred approach) |

> ⚠ **Gap alert:** The slides call the **API** the "waiter" (slide 9–10) *and* the **Controller** the "waiter" (slide 25). They are *not* the same thing. See §2.11 and Q&A #34.

---

## 2.5 REST (Representational State Transfer)  `[Slides L2: 12]` `[QUIZ-LIKELY]` `[GAP-PRONE]`

**Imagine this:** REST is a **set of house rules for building a restaurant menu**: follow the rules, and any customer can read the menu and the restaurant can grow to 1000 branches without chaos.

**Bookish definition:** REST is an *architectural style*, a philosophy defined by a set of constraints that, if followed, lead to a scalable, evolvable system.

**Easy definition:** A set of design rules for web APIs that keeps them simple and scalable.

**Real-world example:** An API where `GET /todos/123` returns todo #123 as JSON.

![What is REST? slide: definition and the 6 guiding constraints.](L2-12-12.jpg)

*Figure 2.5 (Slide L2: 12): REST definition and the 6 guiding constraints.*

### The 6 guiding constraints (types)

| #   | Constraint                    | Bookish                                                                           | Easy                                       | Example                       |
| --- | ----------------------------- | --------------------------------------------------------------------------------- | ------------------------------------------ | ----------------------------- |
| 1   | **Client-Server**             | Enforces Separation of Concerns                                                   | Client = UI, Server = data/logic, separate | Mobile app + backend          |
| 2   | **Stateless**                 | Server stores no client session state between requests (*the most important one*) | Every request carries everything needed    | Token in every request        |
| 3   | **Cacheable**                 | Responses can be cached by the client                                             | Reuse earlier answers                      | Saved list of todos           |
| 4   | **Uniform Interface**         | A standard way (resources + HTTP verbs) to interact (*the key to REST*)           | Same simple pattern everywhere             | `GET /todos`, `POST /todos`   |
| 5   | **Layered System**            | Proxies/gateways can exist in the middle                                          | Middlemen allowed, client doesn't know     | A gateway in front of servers |
| 6   | **Code on Demand (Optional)** | Server can send code to the client                                                | Server hands you a mini program            | Server sends JavaScript       |

> ⚠ **Gap alert:** Only **one** of six is optional: **Code on Demand**. Don't claim REST is a protocol: it is an **architectural style**. SOAP is the protocol.

---

## 2.6 REST vs RPC: Resources (Nouns) vs Actions (Verbs)  `[Slides L2: 13–15]` `[QUIZ-LIKELY]` `[GAP-PRONE]`

**Imagine this:** RPC is a restaurant where each dish has its own phone number (`call-for-steak`, `call-for-steak-medium`, `call-for-steak-by-date`). REST is one phone number per *thing* (the **steak**), and you say *what to do* with it: GET it, DELETE it, PUT a new one.

![REST vs RPC: A Shift in Thinking slide.](L2-13-13.jpg)

*Figure 2.6 (Slide L2: 13): RPC = Actions (Verbs) vs REST = Resources (Nouns); filtering through parameters.*

| Style | Bookish | Easy | Example |
|---|---|---|---|
| **RPC style** | Endpoints are functions named after actions | Verb-based URLs | `/getAllTodos`, `/createNewTodo`, `/getAllTodosByDate` (brittle: new need → new endpoint) |
| **REST style** | Endpoints are resources (nouns); actions are expressed by HTTP verbs; filtering uses parameters | Noun-based URLs + HTTP verbs | `/todos` and `/todos?date=2025-11-13` |

### 2.6.1 The collection `/todos`  `[Slide L2: 14]`

![The RESTful Menu Part 1: the collection /todos with GET and POST.](L2-14-14.jpg)

*Figure 2.7 (Slide L2: 14): `GET /todos` (read, filters in the URL) and `POST /todos` (create, data in the body).*

| Request | Action | Meaning | Note |
|---|---|---|---|
| `GET /todos` | Read | "Get me a list of all todos." | Filters go **in the URL** (e.g., `/todos?user=1`) |
| `POST /todos` | Create | "Create a new todo." | Data in the **body**, not visible in the URL; good for sensitive data |

### 2.6.2 A specific item `/todos/123`  `[Slide L2: 15]`

![The RESTful Menu Part 2: a specific item /todos/123 with GET, PUT, DELETE.](L2-15-15.jpg)

*Figure 2.8 (Slide L2: 15): GET (read), PUT (update/replace), DELETE (delete) on a single todo.*

| Request | Action | Meaning |
|---|---|---|
| `GET /todos/123` | Read | "Get details for todo #123." |
| `PUT /todos/123` | Update | "Replace todo #123." |
| `DELETE /todos/123` | Delete | "Delete todo #123." |

> ⚠ **Gap alert 1:** The same URL `/todos/123` does **three different things** depending on the **HTTP verb**. That is the "uniform interface" at work.
> ⚠ **Gap alert 2 (extra, beyond slides):** "Not visible in the URL" ≠ "encrypted." A POST body is still readable by anyone who can see the traffic unless HTTPS is used.

---

## 2.7 More HTTP Methods: HEAD, PATCH, OPTIONS  `[Slides L2: 16]` `[QUIZ-LIKELY]` `[GAP-PRONE]`

**Imagine this:** *HEAD* = "Is the shop open? How big is the parcel?" (without bringing the parcel). *PATCH* = "Just change the label on my parcel." *OPTIONS* = "What can I ask you for at this counter?"

![More HTTP Methods slide: HEAD, PATCH, OPTIONS.](L2-16-16.jpg)

*Figure 2.9 (Slide L2: 16): HEAD, PATCH and OPTIONS.*

| Method | Bookish | Easy | Example |
|---|---|---|---|
| **HEAD** | Identical to GET but does **not** return the message body | GET without the content | Check a resource exists or read its metadata (e.g., `Content-Length`) without downloading the file |
| **PATCH** | Applies a **partial** replacement to a resource | Change just one field | Update **only** a todo's title |
| **OPTIONS** | Asks the server to list the supported HTTP methods for a URL | "What am I allowed to do here?" | Find the allowed methods for `/todos/123` |

**Complete method cheat-sheet (Lecture 1 + 2):**

| Method | Purpose | Body? | Slide |
|---|---|---|---|
| GET | Read | No (empty) | L1:16 |
| POST | Create / send data | Yes | L1:16 |
| PUT | Replace entirely | Yes | L1:16 |
| PATCH | Partial update | Yes (only changed field(s)) | L2:16 |
| DELETE | Remove | No | L1:16 |
| HEAD | GET without body (metadata) | No | L2:16 |
| OPTIONS | List supported methods | No | L2:16 |

> ⚠ **Gap alert:** **PUT** replaces *everything*; **PATCH** changes *one field*. If a quiz says "update only the title," the answer is **PATCH**.

---

## 2.8 REST: The "Representation" Part and Content Negotiation  `[Slides L2: 17]` `[QUIZ-LIKELY]`

**Imagine this:** You ask a restaurant for the **steak**. It doesn't hand over the actual cow; it gives you a **plate**: a *representation*. A kid gets a small plate (mobile JSON); a dinner guest gets the full presentation (website HTML).

**Bookish definition:** In REST, the server does not send the actual database object; it sends a *representation* of that resource. Choosing the representation by client request is called **content negotiation**.

**Easy definition:** The "copy" of the data in a format the client can use (JSON, HTML…). Client says what it wants; server says what it sent.

**Real-world example:**
- `GET /todos/123` → **JSON** (for a mobile app)
- `GET /todos/123` → **HTML** (for a website)

![REST: The Representation Part slide: JSON vs HTML and the Accept / Content-Type headers.](L2-17-17.jpg)

*Figure 2.10 (Slide L2: 17): Representations and content negotiation.*

| Header | Who sends it | Meaning |
|---|---|---|
| `Accept: application/json` | **Client** | "I want JSON." |
| `Content-Type: application/json` | **Server** | "I'm sending you JSON." |

**For this course, we will *always* use JSON.**

> ⚠ **Gap alert:** `Accept` = **request** header (client's wish). `Content-Type` = describes **what is actually in the body** (here, the server's reply).

---

## 2.9 REST's Most Important Constraint: Statelessness  `[Slides L2: 18]` `[QUIZ-LIKELY]` `[GAP-PRONE]`

**Imagine this:** A busy café with **1000 waiters** and *no regulars' notebook*. Every time you order you hold up your **membership card** (token). *Any* waiter can serve you because everything needed is on the card. If waiters had to *remember* you, you'd be stuck waiting for "your" waiter.

**Bookish definition:** Stateless means the server does not store any client "session" state between requests; every request must contain all the information needed for the server to process it.

**Easy definition:** The server has no memory of you between requests, so you re-introduce yourself every time (with a token).

![REST's Most Important Constraint: Statelessness slide with the bad (stateful) vs good (stateless) login flow.](L2-18-18.jpg)

*Figure 2.11 (Slide L2: 18): Stateful (bad) vs stateless (good) login flow and why: scalability.*

| Style                | Flow                                                                                                               | Verdict                       |
| -------------------- | ------------------------------------------------------------------------------------------------------------------ | ----------------------------- |
| **Stateful (Bad)**   | 1. `POST /login`  2. `GET /my-todos` (server just "remembers" who you are)                                         | Server must keep your session |
| **Stateless (Good)** | 1. `POST /login` → server returns an **access_token**  2. `GET /todos` with header `Authorization: Bearer <token>` | Each request proves itself    |

**Why?** **Scalability.** Any server in a 1000-server cluster can handle any request because no server needs to remember "who you are."

> ⚠ **Gap alert (links to Lecture 1):** HTTP is stateless by default (L1:13); REST **requires** you to keep it that way. "Cookies, tokens or sessions" are how state is added *by the client sending it each time*.

---

## 2.10 The Problem: "The Big Messy File"  `[Slides L2: 19–21]` `[QUIZ-LIKELY]`

**Imagine this:** One kitchen drawer where forks, batteries, tax papers, and birthday candles are all thrown together. Fine on day 1; a nightmare when you own 5,000 items.

**Bookish definition:** A "big messy file" (monolithic handler file) is the anti-pattern where database access, business logic, and API code are all mixed in a single file, violating the principle of **Separation of Concerns**.

**Easy definition:** Putting *everything* in `main.py`.

**The naive approach (slide 19):** "We'll use a framework like FastAPI and put everything in `main.py`."

![The Messy File Example: main.py with route handlers that each connect to the DB, write SQL, format JSON and return.](L2-20-20.jpg)

*Figure 2.12 (Slide L2: 20): Every route handler mixes the DB connection, SQL, JSON formatting and returning a status.*

**What goes wrong (slide 21):** when we add `/users`, `/posts`, `/comments` and their GET/POST/PUT/DELETE methods:
- `main.py` becomes **5,000 lines**.
- DB code, business logic and API code are **mixed together**.
- It's **impossible to test, debug or maintain**.

> ⚠ **Gap alert:** Name the violated principle: **Separation of Concerns**.

---

## 2.11 The Solution: Architectural Patterns, MVC  `[Slides L2: 22–27]` `[QUIZ-LIKELY]` `[GAP-PRONE]`

**Imagine this:** A restaurant with **three roles**: the **pantry manager** (stores and prepares ingredients: *Model*), the **waiter** (takes orders, fetches from the pantry, serves: *Controller*), and the **plate presentation** (how the food looks to the diner: *View*). Change the pantry supplier? Waiters and plating don't care.

**Bookish definition (Architectural Pattern):** A template for organising code; a reusable solution to a common problem.
**Bookish definition (MVC):** Model-View-Controller is an architectural pattern that separates code into three distinct responsibilities (data, presentation, control) according to the principle of Separation of Concerns. We use a *variation* of it for our API.

**Easy definition:** Split the code into three jobs: **data**, **brain**, **output**.

![The MVC Pattern (Our API Flow): Client to Controller to Model to Database with numbered steps 1 to 6.](L2-23-23.jpg)

*Figure 2.13 (Slide L2: 23): MVC API flow: ① HTTP Request → ② Call Function → ③ Query → ④ Raw Data → ⑤ Return Data → ⑥ HTTP Response.*

### The three components (types)

| Part | Bookish | Easy | Example |
|---|---|---|---|
| **M: Model** ("Data" layer) | Handles all data and business logic; its only job is to talk to the database; contains all SQL; enforces rules; **doesn't know the API exists**, it just returns data | The data keeper | `SELECT * FROM todos`; rule "password must be 8 characters" |
| **C: Controller** ("Brain" / "Waiter" / "Traffic cop") | Handles the HTTP request, calls the Model, receives raw data, formats it into a response | The coordinator | `GET /todos` → calls `model.get_all_todos()` |
| **V: View** ("Presentation" layer) | Formats the data for the "user". In a traditional website it is the HTML template; **for our API the View is simply the JSON** the Controller sends back | The presentation | A JSON list of todos |

![MVC The Components (M): Model slide.](L2-24-24.jpg)

*Figure 2.14 (Slide L2: 24): Model = data + SQL + business rules; does not know the API exists.*

![MVC The Components (C): Controller slide.](L2-25-25.jpg)

*Figure 2.15 (Slide L2: 25): Controller = brain/traffic cop: handles request, calls Model, formats response.*

![MVC The Components (V): View slide.](L2-26-26.jpg)

*Figure 2.16 (Slide L2: 26): View = HTML in a traditional website; JSON in our API.*

### Our clean flow (step trace)  `[Slide L2: 27]`

![Our New Clean Flow (MVC) slide with the 5-step list and why this is better.](L2-27-27.jpg)

*Figure 2.17 (Slide L2: 27): Clean MVC flow and "why is this better?"*

1. Request `GET /todos` hits the **Controller**.
2. **Controller** calls the **Model** (`model.get_all_todos()`).
3. **Model** queries the **Database** and returns raw data.
4. **Controller** formats the data into **JSON** (the "View").
5. **Controller** sends the `200 OK` response.

**Why is this better?**
- Change the **database** → only touch the **Model**.
- Change the **URL** → only touch the **Controller**.

**Mapping the 5-step list to the 6 arrows of Figure 2.13:** Step 1 = arrow ①; step 2 = ②; step 3 = ③ + ④ (query and raw data); step 4 happens inside the Controller after ⑤ (data returned); step 5 = ⑥.

> ⚠ **Gap alert 1 (Controller vs API):** *API* = the **public contract** (the menu of endpoints and rules). *Controller* = the **code inside the server** that receives requests defined by that contract. Both "stand between outside and kitchen," hence the "waiter" nickname, but one is a *concept/contract*, the other is a *code layer*.
> ⚠ **Gap alert 2:** The Model **never** builds HTTP responses; the Controller **never** writes SQL. If a quiz puts SQL in the Controller, it is a violation.
> ⚠ **Gap alert 3 (Slide L2: 28):** Lecture 2 closes with: HTTP = the **rules**, REST = the **design**, MVC = the **organisation**.

---


# PART C: PRACTICE

---

## C1. Numeric and Trace Drill Banks

> **Honest note on formulas:** Neither lecture contains a computational formula. The only quantitative relationship is the **port range**: a port is **16 bits → 2¹⁶ = 65 536 values → 0 … 65 535** (slide L1: 10). Bank A drills that relation (6 problems, different styles). Because your quiz is scenario-based, I also added **trace drills** (Banks B–F) that train the same skills a scenario question tests: parsing a URL, classifying a status code, converting RPC to REST, reading a raw HTTP message, and assigning work to MVC layers.

---

### BANK A: Port-number arithmetic

**Key relation:**  `number of ports = 2^bits`,  `highest port = 2^bits − 1`.  For 16 bits: 2¹⁶ = 65 536 ports, highest = 65 535.

**A1 (straightforward plug-in): How many distinct port numbers exist?**
1. A port is 16 bits, so bits = 16.
2. Each bit has 2 possible values → total = 2¹⁶.
3. 2¹⁶ = 2¹⁰ × 2⁶ = 1024 × 64.
4. 1024 × 64 = 65 536.

**Final answer: 65 536 port numbers (0 to 65 535).**

**A2 (conceptual): Is port 70000 valid? Is 65535 valid? Is 65536?**
1. Highest valid port = 2¹⁶ − 1 = 65 535.
2. 70000 > 65535 → cannot be written in 16 bits → **invalid**.
3. 65535 = highest valid value → **valid**.
4. 65536 = 2¹⁶ is one more than the highest → **invalid**.

**Final answer: 70000 invalid; 65535 valid; 65536 invalid.**

**A3 (word problem): A server machine runs a web server on 80, a secure site on 443, an admin panel on 8080 and a test app on 3000. How many port numbers are still unused?**
1. Total ports (0 … 65535) = 65 536.
2. Ports in use = 4 (80, 443, 8080, 3000).
3. Unused = 65 536 − 4 = 65 532.

**Final answer: 65 532 unused ports.** *(Counting every value 0–65535, as the slide defines the range.)*

**A4 (find the unknown): A made-up protocol has an n-bit port field whose maximum value is 255. Find n.**
1. Highest port = 2ⁿ − 1 = 255.
2. So 2ⁿ = 256.
3. 256 = 2⁸ → n = 8.

**Final answer: n = 8 bits.**

**A5 (comparison / classification): Classify each as a well-known server port or a temporary client port: 443, 51255, 80, 49822.**
1. Server ports are standardised and predictable: **80 (HTTP)** and **443 (HTTPS)**.
2. Client ports are temporary and generally high-valued: **51255** and **49822**.
3. Check the slide's own socket example `192.168.1.10 : 51255`: 51255 is the client's side → temporary.

**Final answer: Server (well-known): 443, 80. Client (temporary): 51255, 49822.**

**A6 (scenario): Your laptop `192.168.1.10` opens three simultaneous connections to Google `172.217.14.228` over HTTPS. Write one possible set of sockets.**
1. HTTPS → server port = **443** (well-known), so the server socket is `172.217.14.228:443` for all three.
2. The client opens its own temporary high ports for itself. Pick three different ones: 51255, 51256, 51257.
3. Client sockets: `192.168.1.10:51255`, `192.168.1.10:51256`, `192.168.1.10:51257`.
4. The three conversations differ by the client port. *(extra, beyond slides: that is how the machine keeps simultaneous conversations apart.)*

**Final answer: Server socket `172.217.14.228:443`; client sockets `192.168.1.10:51255`, `:51256`, `:51257` (any 3 distinct high ports).**

---

### BANK B: URL parsing and building

**B1 (plug-in): Split `https://www.example.com:8080/products?id=123`.**
1. Up to `://` → scheme/protocol: `https`.
2. Next → hostname: `www.example.com`.
3. After `:` → port: `8080`.
4. After the first `/` → path: `/products`.
5. After `?` → query parameter: `id=123`.

**Final answer: protocol https; host www.example.com; port 8080; path /products; query id=123.**

**B2 (conceptual): Analyse `https://en.wikipedia.org/wiki/Web%20server#Hardware`.**
1. Protocol: `https`. Host: `en.wikipedia.org`.
2. No `:port` is written → none specified (default 443 for HTTPS, *extra, beyond slides*).
3. Path: `/wiki/Web%20server`.
4. `%20` is URL encoding of a space → the path reads "Web server".
5. `#Hardware` = fragment locator (optional final part).

**Final answer: https | en.wikipedia.org | (no port) | /wiki/Web%20server (= "Web server") | fragment Hardware.**

**B3 (build): Build a URL: HTTPS, host `shop.local`, port 3000, path `/orders`, filter `user=7`.**
1. Start with scheme: `https://`.
2. Add host: `https://shop.local`.
3. Add port: `https://shop.local:3000`.
4. Add path: `https://shop.local:3000/orders`.
5. Add query: `?user=7`.

**Final answer: `https://shop.local:3000/orders?user=7`.**

**B4 (find the unknown): `http://api.site.com:__/items`. The server uses the well-known HTTP port. Fill in the blank.**
1. Well-known HTTP port (slide L1: 10) = 80.

**Final answer: 80 (so `http://api.site.com:80/items`).**

**B5 (comparison): How do `http://a.com/x` and `https://a.com/x` differ?**
1. Host and path are identical.
2. The protocol differs: `http` vs `https`.
3. They normally use different well-known ports: 80 vs 443.

**Final answer: Different protocol (and default port): 80 vs 443. Same host and path.**

**B6 (spot the error): `https//www.example.com`. What is wrong?**
1. After the scheme, the pattern requires `://`.
2. Here the colon is missing: `https//`.
3. Correct: `https://www.example.com`.

**Final answer: missing the colon after `https`.**

---

### BANK C: Status-code classification

**C1 (plug-in): Name the class of 200, 404, 500, 301, 201, 100.**
1. Look only at the first digit.
2. 200 → 2xx Success. 404 → 4xx Client Error. 500 → 5xx Server Error.
3. 301 → 3xx Redirection. 201 → 2xx Success. 100 → 1xx Informational.

**Final answer: 200 Success; 404 Client Error; 500 Server Error; 301 Redirection; 201 Success; 100 Informational.**

**C2 (scenario): A user mistypes `/prodcts`. Which class should the response be?**
1. The request asked for something that cannot be fulfilled → client's fault.
2. Class for client faults = 4xx.

**Final answer: 4xx Client Error (e.g., 404).**

**C3 (scenario): A perfectly valid `GET /todos` fails because the database crashed. Which class?**
1. Request was valid (nothing wrong with the syntax or target).
2. The server failed to fulfil an apparently valid request → 5xx.

**Final answer: 5xx Server Error.**

**C4 (scenario): The old URL was retired; server tells the client to fetch the new URL instead. Which class?**
1. "Further action must be taken to complete the request" → redirection.

**Final answer: 3xx Redirection.**

**C5 (find the unknown): Status line `HTTP/1.1 ___ Created` for a successful POST. Fill in the number and class.**
1. The slide's response example shows `HTTP/1.1 201 Created`.
2. First digit 2 → class 2xx Success.

**Final answer: 201, class 2xx Success.**

**C6 (comparison): Compare 404 and 503 (both are "errors"). Whose fault is each?**
1. 404 begins with 4 → client error: the requested resource isn't there / request cannot be fulfilled.
2. 503 begins with 5 → server error: the server itself couldn't serve. *(503 "Service Unavailable" is a standard code, extra, beyond slides.)*

**Final answer: 404 = client-side (4xx); 503 = server-side (5xx).**

---

### BANK D: RPC → REST conversion

**Rule:** noun for the URL, HTTP verb for the action, parameters for filtering, body for data.

**D1 (plug-in): `/getAllTodos`.**
1. Action = read; resource = todos.
2. Verb = GET; URL = `/todos`.

**Final answer: `GET /todos`.**

**D2 (plug-in): `/createNewTodo`.**
1. Action = create; resource = todos.
2. Verb = POST; data goes in the **body**.

**Final answer: `POST /todos` (todo data in body).**

**D3 (specific item): `/getTodoById?id=123`.**
1. A specific item belongs in the path: `/todos/123`.
2. Action = read → GET.

**Final answer: `GET /todos/123`.**

**D4 (specific item): `/deleteTodo?id=123`.**
1. Item in the path: `/todos/123`. Action = remove → DELETE.

**Final answer: `DELETE /todos/123`.**

**D5 (filtering): `/getAllTodosByDate?date=2025-11-13`.**
1. Still the collection of todos → `/todos`.
2. Filter via query parameter → `?date=2025-11-13`.
3. Verb = GET.

**Final answer: `GET /todos?date=2025-11-13`.**

**D6 (comparison): "Replace todo 123 entirely" vs "change only the title of todo 123." Choose the verbs.**
1. Entire replacement → PUT → `PUT /todos/123` (full todo in body).
2. Partial change of one field → PATCH → `PATCH /todos/123` (only the title in body).

**Final answer: replace entirely = PUT; change only the title = PATCH.**

---

### BANK E: Reading and writing raw HTTP messages

**E1 (parse a request):**
```
POST /users HTTP/1.1
Host: www.tutorialspoint.com
Content-Type: application/json

{"firstName":"Tutorials"}
```
1. Request-line = first line: `POST /users HTTP/1.1` → method = POST, URI = /users, version = HTTP/1.1.
2. Headers = `Host`, `Content-Type`.
3. Empty line separates headers from body.
4. Body = the JSON.

**Final answer: Request-line `POST /users HTTP/1.1`; headers Host + Content-Type; empty line; body `{"firstName":"Tutorials"}`.**

**E2 (parse a response):**
```
HTTP/1.1 201 Created
Content-Type: application/json
Content-Length: 88

{"message": "User successfully created"}
```
1. Status-line: version HTTP/1.1, status code 201, reason phrase "Created".
2. Class = 2xx → success.
3. Headers: Content-Type, Content-Length. Then empty line, then body.

**Final answer: Status line `HTTP/1.1 201 Created` (success), 2 headers, empty line, JSON body.**

**E3 (write a request): Write the request to read todo 123 as JSON.**
1. Method = GET, URI = `/todos/123`, version = HTTP/1.1.
2. Add header telling the server we want JSON: `Accept: application/json`.
3. GET has an empty body → nothing after the blank line.

```
GET /todos/123 HTTP/1.1
Accept: application/json

```
**Final answer: as above (empty body).**

**E4 (trace the stateless flow): Show the two requests for a stateless login.**
1. Request 1: `POST /login` (credentials in body). Server replies `200 OK` + `access_token`.
2. Request 2: `GET /todos` with header `Authorization: Bearer <token>`.
3. The server identifies the user *only* from the token in request 2.

**Final answer: `POST /login` → token → `GET /todos` + `Authorization: Bearer <token>`.**

---

### BANK F: MVC layer assignment and traces

**F1 (classify): Put each task in Model (M), Controller (C) or View (V): (a) write `SELECT * FROM todos`; (b) read JSON from the request body; (c) reject a password shorter than 8 characters; (d) return `201 Created`; (e) turn the list into JSON; (f) map `GET /todos` to a function.**
1. SQL/database talk → **Model**. (a) = M.
2. Handling the HTTP request → **Controller**. (b) = C.
3. Enforcing rules / business logic → **Model** (slide: "It enforces rules"). (c) = M.
4. Sending the HTTP response/status → **Controller**. (d) = C.
5. The JSON presented to the machine "user" → **View** (produced by the Controller). (e) = V.
6. Routing the request to the right function → **Controller**. (f) = C.

**Final answer: a=M, b=C, c=M, d=C, e=V (formatted by the Controller), f=C.**

**F2 (trace): Trace `POST /todos` (create a todo) through MVC.**
1. Client → **Controller**: HTTP request `POST /todos` with JSON body.
2. **Controller** reads the body and **calls the Model** (e.g., `create_todo(...)`).
3. **Model** validates business rules and runs the SQL `INSERT` on the **Database**.
4. **Database** → Model: confirmation/new record. **Model** → Controller: returns the data.
5. **Controller** formats JSON (the View) and sets status `201 Created`.
6. **Controller** → Client: HTTP response.

**Final answer: Client → Controller → Model → DB → Model → Controller (JSON + 201) → Client.**

**F3 (find the layer to change): (i) The company moves from MySQL to PostgreSQL. (ii) The endpoint `/todos` is renamed `/tasks`.**
1. (i) Database detail → only the **Model**.
2. (ii) URL → only the **Controller** (slide L2: 27).

**Final answer: (i) Model; (ii) Controller.**

---


## C2. Q&A Practice Session (48 questions)

> **Format:** `[Scenario]` = situation-based, `[MCQ]` = pick one, `[Short]` = 3-4 line answer. Cover the answer, answer yourself, then compare. Questions marked 🔧 target the **concept gaps** students usually have if they only skimmed the slides.

---

### SECTION 1: Client, Server, Web App (Lecture 1)

**Q1. [Scenario] 🔧** A smart fridge has an app that fetches today's weather from an online service and shows it on its screen. It is not a browser. Is the fridge app a web client?

**Answer:** **Yes.** A web client is *software on a device* that accesses the web by sending HTTP requests and interpreting the responses. The slide's examples include browsers *and* "application software that connects to internet." The fridge app sends a request, receives a response (probably JSON), and renders it on its screen.

---

**Q2. [MCQ] 🔧** An IT team "buys a web server": a rack machine arrives, and an engineer installs Nginx on it. Which statement is correct?
A) Only the machine is the web server. B) Only Nginx is the web server. C) The machine is the hardware web server and Nginx is the software web server. D) Neither is a web server until a database is installed.

**Answer: C.** "Web server" means two things: **hardware** (the physical computer or VM storing the site's data and applications) and **software** (the application running on it, whose main job is to understand URLs and HTTP).

---

**Q3. [Scenario]** Site X serves the same "About us" PDF to everyone. Site Y greets you with "Welcome, Rahim, your grades are…". Classify each web server and explain what Y needs.

**Answer:** X = **static** web server: finds the stored file and sends it as is. Y = **dynamic** web server: works with other components (an **application server** and a **database**) to create content on the fly, personalised for the user.

---

**Q4. [Short]** A web server is described as "always on and listening." State the three things it does from request to reply.

**Answer:** (1) **Receives** requests from clients. (2) **Processes** them: for a static file it finds that file; for a dynamic request it runs the web application's backend code. (3) **Sends a response**, packaged as an HTTP response with a **status code**.

---

**Q5. [MCQ]** Which of these is **not** web-server software? A) Apache HTTP Server B) Nginx C) Microsoft IIS D) Google Chrome

**Answer: D.** Chrome is a **web client** (browser). The other three are the web servers named in the lecture.

---

**Q6. [Scenario] 🔧** You click **Send** in Gmail. Which part of the web app runs in your browser, which runs on the server, and where does the "business logic" live?

**Answer:** The **frontend** (UI: buttons, inbox screen) runs in your browser. The **backend** runs on the web server and contains the **business logic** (e.g., validating the message and storing it).

---

**Q7. [Scenario]** Using the Client Server diagram (slide L1:3), order the components touched when a client requests "my order history," and say who runs the database query.

**Answer:** Client → Internet → **Web Server** (receives it and instructs the application) → **Application Server** → **Database**, then the result returns the same way. The **Application Server** executes the request on the database.

---

**Q8. [Short] 🔧** What is the difference between a web server and a web application?

**Answer:** A **web server** is the system (hardware and software) that stores, processes and delivers web content and understands URLs/HTTP (e.g., Nginx). A **web application** is a dynamic, interactive program used through a browser, with a **frontend** in the browser and a **backend** on the server (e.g., Gmail). The web app's backend runs on, or behind, a web server.

---

**Q9. [Scenario]** You and a friend open Gmail at the same moment. It is the same deployed application, yet you each see your own inbox. Why?

**Answer:** A web application is one deployed program used by many users, but each user has **different sessions, permissions and data**. The backend uses these to give each person their own view.

---

### SECTION 2: Digital Address (Lecture 1)

**Q10. [Scenario] 🔧** A server at `10.0.0.5` runs a website and another service at the same time. A packet arrives for `10.0.0.5`. How is it delivered to the right program?

**Answer:** The **IP address** identifies *which machine*; the **port number** identifies *which application or service* on it. The web server listens on a well-known port (80 for HTTP, 443 for HTTPS), so traffic for that port goes to the web server.

---

**Q11. [MCQ]** Which **cannot** be a port number? A) 0 B) 443 C) 65535 D) 65536

**Answer: D.** A port is a 16-bit number from 0 to 65535 (2¹⁶ − 1). 65536 needs 17 bits.

---

**Q12. [Scenario] 🔧** Your laptop `192.168.1.10` opens an HTTPS page. Which port does each side use, and how do they differ in nature?

**Answer:** The server side uses **443**, a **well-known (server) port**: standardised and predictable. Your side uses a **temporary (client) port**, a private, generally high number the client opens for itself (e.g., 51255). The two endpoints are `192.168.1.10:51255` and `<server-IP>:443`.

---

**Q13. [Short] 🔧** Explain IP address, port and socket with one analogy.

**Answer:** Building = **IP** (unique numerical label identifying a device on a network). Flat number = **port** (16-bit number identifying a specific application on that machine). The **socket** is the software endpoint at that address, written `IP : port`, e.g., `192.168.1.10 : 51255`.

---

**Q14. [Scenario]** Break down `https://shop.example.com:8443/items?cat=shoes#reviews`.

**Answer:** Protocol `https` (the language for the conversation); hostname `shop.example.com` (human-friendly name for the server); port `8443`; path `/items` (the resource wanted); query parameter `cat=shoes`; fragment locator `#reviews` (optional final part).

---

**Q15. [MCQ]** In `https://en.wikipedia.org/wiki/Web%20server#Hardware`, what is `%20`? A) a port B) a URL-encoded character (a space) C) a query parameter D) a fragment

**Answer: B.** `%20` is URL encoding; here it stands for a space, so the path reads "Web server".

---

### SECTION 3: HTTP (Lecture 1)

**Q16. [Scenario] 🔧** You log in to a shop, add an item to your cart, and the next page still knows who you are. Yet HTTP is "stateless." How is this possible?

**Answer:** HTTP itself treats every request as new and both sides forget each other once a request completes. Sites add **cookies, tokens or sessions** on top, which carry identifying information with later requests. State is *added to* HTTP, not built into it.

---

**Q17. [MCQ]** Which is **not** a basic feature of HTTP as taught? A) Stateless B) Request–response model C) The server remembers every client between requests D) Caching support

**Answer: C.** HTTP is stateless; the server does not automatically remember clients.

---

**Q18. [Scenario]** A website loads almost instantly on your second visit. Which HTTP feature helps, and how?

**Answer:** **Caching support**: HTTP lets copies of responses be stored and reused later, improving performance.

---

**Q19. [Short] 🔧** List the four components of an HTTP request and say what the empty line does.

**Answer:** (1) **Request-line** `<Method> <Request-URI> <HTTP-Version>`; (2) **headers** (zero or more, each followed by CRLF); (3) an **empty line**; (4) an optional **message body**. The empty line marks the **end of the header fields**. A response has the same shape, but starts with a **status-line**.

---

**Q20. [Scenario]** Write the request-line asking for user 42 using HTTP/1.1. What goes in the body?

**Answer:** `GET /users/42 HTTP/1.1`. The body is **empty**, because GET retrieves information.

---

**Q21. [Scenario]** A form uploads a profile photo and the user's details. Which method is used and where does the data travel?

**Answer:** **POST**, which sends data to the server (e.g., customer information, file upload) via HTML forms. The data travels in the **message body**, since GET's body is empty.

---

**Q22. [MCQ]** After you create an account, the server replies `201 Created`. Which class is this? A) 1xx B) 2xx C) 3xx D) 4xx

**Answer: B.** 2xx = Success: the action was successfully received, understood and accepted.

---

**Q23. [Scenario] 🔧** Incident 1: a user requests a page that does not exist. Incident 2: a valid request makes the developer's code throw an exception. Which status class for each?

**Answer:** Incident 1 → **4xx (client error)**: the request cannot be fulfilled. Incident 2 → **5xx (server error)**: the server failed to fulfil an apparently valid request. Memory trick: *4 = you, 5 = server.*

---

**Q24. [Short]** What do response headers carry? Give two examples.

**Answer:** Additional information about the response that cannot be placed in the status-line, including information about the server. Examples from the slide: `Server: Apache/2.2.14`, `Content-Type: application/json`, `Content-Length: 88`, `Date`.

---

### SECTION 4: Web Services, REST, MVC (Lecture 2)

**Q25. [Scenario] 🔧** A weather company has a phone app and a website. The phone app calls a server endpoint that returns `{"temp": 31}`; the website shows a styled page. Classify each server-side output.

**Answer:** The endpoint feeding the phone app is a **web service**: its user is another **program** and its output is raw data (**JSON/XML**), like the car engine. The website is a **web application**: its user is a **human** and its output is a UI (**HTML, CSS, JavaScript**), like the fully assembled car.

---

**Q26. [Scenario]** The server team renames `getUsers()` to `fetchUsers()` and every client crashes. Which paradigm, which weakness, and how does REST avoid it?

**Answer:** **RPC** ("just call a function on another server"), which is **brittle**: renaming breaks callers, and there's no easy way to discover functions. REST uses stable **resources (nouns)** such as `/users` plus standard HTTP verbs, and extra needs are handled with parameters, not new endpoints.

---

**Q27. [Short]** Give SOAP's message format, contract, strengths and weaknesses.

**Answer:** Formal protocol using complex **XML**; rigid contract = **WSDL**. Strengths: very powerful (built-in security, transactions). Weaknesses: very **heavyweight** and complex; extremely slow and hard to work with (restaurant analogy).

---

**Q28. [MCQ]** Which WSDL element tells a client **where** the service is, and which says **which protocol** is used? A) types / message B) portType / binding C) service / binding D) binding / service

**Answer: C.** `<service>` = the service's URL; `<binding>` = the protocol (e.g., SOAP). (`<types>` = data types, `<message>` = payload shapes, `<portType>` = abstract operations.)

---

**Q29. [Scenario] 🔧** A colleague gives you `UserService.wsdl`. What is it, and how do you use it with SOAP to call `getUser`?

**Answer:** WSDL is the XML **contract/"user manual"**, the *menu*. SOAP is the **message format**, the *order*. You read the WSDL to learn the data types, message shapes, the `getUser` operation, the protocol and the service URL, then build a SOAP message accordingly.

---

**Q30. [Scenario]** A client wants to fetch records straight from the database "to save time." Using the restaurant analogy, explain why this is not allowed.

**Answer:** Client = you; server (data + logic) = the **kitchen**, i.e. the web service; **API** = the waiter and menu. Clients aren't allowed into the kitchen; they must go through the **API**, the public-facing contract of the service.

---

**Q31. [Scenario] 🔧** Convert to REST: `/getAllTodos`, `/createNewTodo`, `/getAllTodosByDate?date=2025-11-13`, `/deleteTodo?id=5`, `/getTodo?id=5`.

**Answer:** `GET /todos`; `POST /todos` (data in body); `GET /todos?date=2025-11-13`; `DELETE /todos/5`; `GET /todos/5`. Nouns in the URL, verbs in the HTTP method, filters as query parameters.

---

**Q32. [MCQ]** Which method checks whether a large file exists and reads its size, without downloading it? A) GET B) HEAD C) OPTIONS D) PATCH

**Answer: B.** HEAD is identical to GET but returns no message body; use it to check existence or read metadata such as `Content-Length`.

---

**Q33. [Scenario] 🔧** A mobile app only changes a todo's title but sends a `PUT` containing just `{"title": "..."}`. The other fields may be lost. Why, and what should it use?

**Answer:** **PUT replaces** all current representations of the resource with the uploaded content, so unsent fields are not preserved. Use **PATCH**, which applies a **partial replacement** (only the title).

---

**Q34. [Short] 🔧** The slides call the API a "waiter" and also call the Controller a "waiter." How do these fit together?

**Answer:** The **API** is the **public contract** (menu + rules) that defines how outside programs talk to the service. The **Controller** is the **code layer** inside the server that actually handles the HTTP request defined by that contract, calls the Model and builds the response. Both mediate between the outside world and the "kitchen," hence the same nickname, but one is a concept/contract and the other is code.

---

**Q35. [Scenario] 🔧** In a 1000-server cluster, Server A handles your login and a load balancer sends your next request to Server B. Why does a stateless design work and a stateful one fail?

**Answer:** Stateful: only A "remembers" you, so B rejects or confuses the request. Stateless: you send an `access_token` in `Authorization: Bearer <token>` with *every* request, so **any** server can handle it. That is why statelessness = **scalability**.

---

**Q36. [MCQ]** Which REST constraint is optional, and which does the lecture call "the most important one"? A) Layered System / Cacheable B) Code on Demand / Stateless C) Uniform Interface / Client-Server D) Stateless / Code on Demand

**Answer: B.** **Code on Demand** (server can send code, e.g., JavaScript) is the optional one; **Stateless** is "the most important one." (Uniform Interface is called "the key to REST.")

---

**Q37. [Short]** What is content negotiation and which headers are involved?

**Answer:** The client and server agree on the **representation** of a resource. The client sends `Accept: application/json`; the server replies with `Content-Type: application/json`. In this course, JSON is always used.

---

**Q38. [Scenario]** `GET /todos/123` returns JSON to a mobile app and HTML to a website. Is the server sending the actual database object?

**Answer:** **No.** REST servers send a **representation** of the resource, not the database object itself. The format (JSON for the app, HTML for the website) is chosen via **content negotiation**.

---

**Q39. [Scenario] 🔧** A new developer puts `/users`, `/posts`, `/comments` handlers, all SQL, and all JSON formatting in `main.py`. List three problems, the principle violated, and the fix.

**Answer:** Problems: the file grows (e.g., to 5,000 lines); DB code, business logic and API code are **mixed together**; it is **impossible to test, debug or maintain**. Principle violated: **Separation of Concerns**. Fix: an architectural pattern, **MVC**, separating Model, Controller and View.

---

**Q40. [Scenario] 🔧** In an MVC API, which layer do you change for: (a) MySQL → PostgreSQL; (b) rename `/todos` to `/tasks`; (c) a new rule "title ≤ 100 characters"; (d) adding a field to the JSON output?

**Answer:** (a) **Model** (database). (b) **Controller** (URL/routing). (c) **Model** (it enforces rules / business logic). (d) **Controller** (it formats the data into JSON, the "View"), plus the Model if it must supply the extra field.

---

**Q41. [MCQ] 🔧** A developer writes a SQL `SELECT` inside a Controller function. Which is the best statement?
A) Fine; the Controller is the "brain," so it can do anything. B) It violates Separation of Concerns: SQL belongs in the Model. C) It is required for MVC. D) It is the View's job.

**Answer: B.** The Model's only job is to talk to the database and it contains all SQL; the Controller handles HTTP and calls the Model.

---

**Q42. [Scenario]** Trace `GET /todos` through MVC using the six arrows of the flow diagram.

**Answer:** ① Client → Controller: HTTP request. ② Controller → Model: call function (`get_all_todos()`). ③ Model → Database: query. ④ Database → Model: raw data. ⑤ Model → Controller: return data. ⑥ Controller → Client: HTTP response (`200 OK` + JSON). The Controller formats the data into JSON (the View) between ⑤ and ⑥.

---

**Q43. [Scenario] 🔧 (integrated)** A to-do web app is open at `https://todo.example.com/`. A logged-in user adds "Buy milk." Walk through every concept from both lectures.

**Answer:**
1. The **web client** (browser) holds the **frontend**; the URL gives protocol **https** (port **443**) and host `todo.example.com`.
2. It sends `POST /todos HTTP/1.1` with headers (`Content-Type: application/json`, `Authorization: Bearer <token>`) and a **JSON body**. The token is needed because HTTP/REST are **stateless**.
3. The **web server** (listening on 443) passes the request to the app's **Controller**.
4. The Controller calls the **Model**, which applies rules and runs the SQL `INSERT` on the **database**.
5. Data returns Model → Controller; the Controller formats JSON (the **View**).
6. The server sends `201 Created` (2xx) with headers (e.g., `Content-Type: application/json`) and a JSON body.
7. The frontend renders the new todo.

---

**Q44. [Scenario]** A teammate says: "Put the password in a POST body, since it isn't in the URL, HTTPS isn't needed." Evaluate.

**Answer:** Per the slides, POST data sits in the **body**, not visible in the URL, which is good for sensitive data. But *(extra, beyond slides)* "not in the URL" is not the same as "encrypted"; without HTTPS the body can still be read in transit. So the claim is **incorrect**.

---

**Q45. [Scenario]** Before trying `DELETE /todos/123`, a client wants to know whether the server allows it. Which method?

**Answer:** **OPTIONS**: asks the server to list the supported HTTP methods for a URL (describes the communication options for the target resource).

---

**Q46. [Scenario] 🔧** Audit a teammate's API: it exposes `GET /deleteTodo?id=5`; keeps your login in server memory; has everything in one file; and returns `200 OK` with the text "not found" for a missing todo. List the violations and fixes.

**Answer:**
1. **Verb in URL + GET to delete** → RPC style. Use **`DELETE /todos/5`** (nouns in URL, verbs in HTTP method).
2. **Login in server memory** → stateful. Use a **token** sent in `Authorization: Bearer <token>` (stateless, scalable).
3. **Everything in one file** → violates **Separation of Concerns**. Use **MVC**.
4. **`200 OK` for a missing item** → the status code should signal the outcome: a **4xx client error** (e.g., 404).

---

**Q47. [Scenario] (true/false with reason)** "REST is a protocol like SOAP."

**Answer: False.** REST is an **architectural style**: a philosophy defined by constraints that lead to a scalable, evolvable system. **SOAP** is the formal *protocol* (strict rules, XML).

---

**Q48. [Scenario]** You must build a lightweight todo service that mobile and web clients will use. Choose among RPC, SOAP and REST and justify.

**Answer:** **REST.** It uses simple, well-organised endpoints (nouns like `/todos`) with HTTP verbs, returns light **JSON**, is **stateless/scalable**, and is easy to evolve. RPC is **brittle** (new needs → new function names and discovery problems). SOAP is precise but **heavyweight, XML-based, slow and hard to work with**.

---

## Final self-check (one-line recall)

- **Client** asks, **Server** answers. **Web server** = hardware **and** software.
- **IP** = which machine. **Port** = which app (16-bit, 0–65535; **80/443** well-known; client ports temporary, high). **Socket** = IP:port.
- **URL** = `protocol://host:port/path?query#fragment` (`%20` = encoded space).
- **HTTP** = stateless · request–response · methods · caching.
- **Request** = request-line + headers + empty line + body. **Response** = status-line + headers + empty line + body.
- **Status** 1xx info · 2xx success · 3xx redirect · **4xx you** · **5xx server**.
- **Web app** → humans (HTML/CSS/JS). **Web service** → machines (JSON/XML).
- **RPC** brittle · **SOAP** XML + WSDL heavy · **REST** simple nouns + verbs.
- **GET** read · **POST** create · **PUT** replace · **PATCH** partial · **DELETE** remove · **HEAD** metadata only · **OPTIONS** allowed methods.
- **REST constraints (6):** client-server, **stateless**, cacheable, uniform interface, layered, code on demand (optional).
- **MVC:** Model = data + SQL + rules · Controller = HTTP in/out, calls Model · View = JSON.

*End of study guide.*
