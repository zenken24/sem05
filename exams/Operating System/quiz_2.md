# Operating Systems — Complete Study Guide

### CSE 4501 · Ch 3 (Processes) + Ch 9 (Main Memory) + Prerequisites

> How to use this guide: read each part in order. Every topic follows the same pattern: **Problem → Concept → Components → Mechanism (step by step) → Connections → Traps → Exam answer**. Your lecture slides' "Class Questions" are solved inside each topic. The Ch 9 sample-question list is solved in Part 3, and the final Question Bank closes the document.

---

## Table of Contents

- **Part 0 — Prerequisites**
    - 0.1 CPU, registers, PC, RAM, fetch–execute
    - 0.2 Memory hierarchy
    - 0.3 User mode vs kernel mode
    - 0.4 Interrupt vs trap vs system call
- **Part 1 — Chapter 3: Processes**
    - 1.1 Program vs process vs thread
    - 1.2 Process memory layout
    - 1.3 Process states
    - 1.4 Process Control Block (PCB)
    - 1.5 Scheduling queues & schedulers
    - 1.6 Context switch (full story)
    - 1.7 Process creation: fork / exec / wait
    - 1.8 Process termination, zombie & orphan
    - 1.9 Mobile multitasking & Chrome multiprocess
    - 1.10 IPC: shared memory vs message passing
    - 1.11 Producer–consumer & bounded buffer
    - 1.12 Message passing details (direct/indirect, blocking, buffering)
    - 1.13 POSIX shared memory, Mach, Windows ALPC
    - 1.14 Pipes
    - 1.15 Sockets & RPC
    - 1.16 Race condition (bridge to Ch 6)
- **Part 2 — Chapter 9: Main Memory**
    - 2.1 Background & base/limit protection
    - 2.2 Address binding
    - 2.3 Logical vs physical address, MMU
    - 2.4 Dynamic loading vs dynamic linking
    - 2.5 Contiguous allocation & first/best/worst fit
    - 2.6 Fragmentation & compaction
    - 2.7 Paging & address translation
    - 2.8 Page table implementation, TLB, EAT
    - 2.9 Memory protection in paging, shared pages
    - 2.10 Structure of the page table (hierarchical, hashed, inverted)
    - 2.11 Swapping
    - 2.12 Intel IA-32 / x86-64 and ARM
- **Part 3 — Solved Ch 9 Sample Questions (1–37)**
- **Part 4 — Final Revision Sheet**
- **Comprehensive Critical Thinking Question Bank (With Answers)**

---

# PART 0 — PREREQUISITES

## 0.1 CPU, Registers, Program Counter, RAM

**Problem.** A program is a file on disk, a passive list of instructions. Something has to read those instructions and carry them out one at a time. That something is the **CPU**.

**Analogy — a chef 🍳**

|Kitchen|Computer|
|---|---|
|Recipe book on the shelf|Program on disk|
|Chef|CPU|
|Countertop|RAM (main memory)|
|Chef's hands|Registers|
|Finger on the current recipe line|Program Counter (PC)|

The chef can only cook from what is on the counter. In the same way, **the CPU can directly access only registers and main memory** (slide 9.4). A program must therefore be loaded into RAM before it can run.

**Components**

|Component|Holds|Speed|
|---|---|---|
|Registers|Values being worked on right now|≤ 1 clock|
|PC (a register)|Address of the **next** instruction|—|
|Cache|Copies of recently used RAM data|Fast|
|RAM|Code and data of running programs|Many cycles → CPU **stall**|
|Disk|Files at rest|Very slow; not directly accessible to the CPU|

**Fetch–execute cycle**

```
loop forever:
  1. FETCH   instruction at address PC from memory
  2. ADVANCE PC = PC + instruction size
  3. EXECUTE (may read/write registers or memory)
```

Example: `x = x + 1` becomes `LOAD R1,x` → `ADD R1,1` → `STORE R1,x`. That is **3 separate instructions**, which is the root of race conditions (§1.16).

**Key idea:** at any instant, a running program's "where am I and what am I holding" state is **the PC + the registers**. Saving these is what lets the OS pause a program and resume it later (context switch, §1.6).

**RAM is dumb.** It sees only `address + read` or `address + data + write`. It cannot tell which program sent a request, so **hardware must check addresses** (base/limit, MMU — §2.1).

## 0.2 Memory Hierarchy

```
Registers  →  Cache  →  Main memory (RAM)  →  Secondary storage (SSD/HDD)
fastest, smallest, costliest  ───────────►  slowest, largest, cheapest
```

- Each level holds a copy of the most-used part of the level below it.
- It works because of **locality**: programs reuse recent data (temporal locality) and data nearby (spatial locality).
- In Ch 9, the **TLB** is a cache for page-table entries, and **swapping** uses disk as an extension of RAM.

## 0.3 User Mode vs Kernel Mode

**Problem:** if any program could reprogram the hardware (for example, change base/limit registers or disable the timer), one buggy program could crash or spy on every other program.

**Solution:** the CPU has a **mode bit**.

||User mode (bit = 1)|Kernel mode (bit = 0)|
|---|---|---|
|Who runs|Application code|OS code|
|Privileged instructions|❌ trying one → trap|✅ allowed|
|Examples of privileged instructions|—|load base/limit, set timer, I/O instructions, change PTBR|

The only ways to get from user mode into kernel mode are an **interrupt, a trap, or a system call**, and each one jumps to OS code chosen by the OS, never by the user.

## 0.4 Interrupt vs Trap (Exception) vs System Call

||Interrupt|Trap / Exception|System call|
|---|---|---|---|
|Source|Hardware device (timer, disk, keyboard)|The running instruction itself (error)|The running program, on purpose|
|Timing|Asynchronous (any moment)|Synchronous (caused by that instruction)|Synchronous|
|Example|Disk says "I/O done"; timer expires|Divide by zero, illegal address|`fork()`, `read()`, `exit()`|
|Purpose|Tell the OS something happened|Report an error|Request an OS service|

A system call is implemented as a **deliberate trap**. An **API** (e.g. `printf`) is a library function. It may call a system call (`write`) internally, but it is not itself a system call.

**Common path for all three:**

```
event → CPU saves PC (+ some registers) → switches to kernel mode
      → jumps via interrupt vector to handler → handler runs
      → OS may run the scheduler → return to user mode (same or another process)
```

---

# PART 1 — CHAPTER 3: PROCESSES

## 1.1 Program vs Process vs Thread

**Problem.** One CPU, many things to do. The OS needs a unit it can track, pause, resume, and protect. That unit is the **process**.

| Property  | Program                  | Process                                  | Thread                                                       |
| --------- | ------------------------ | ---------------------------------------- | ------------------------------------------------------------ |
| Nature    | **Passive** file on disk | **Active** program in execution          | One path of execution *inside* a process                     |
| Has a PC? | No                       | Yes (one, for a single-threaded process) | Yes, each thread has its own                                 |
| Memory    | None while on disk       | Its own address space                    | Shares the process's code/data/heap; own stack and registers |
| Example   | `chrome.exe`             | Each running Chrome instance             | A tab's rendering thread and network thread                  |

- A program **becomes** a process when its executable is **loaded into memory** (slide 3.5).
- **One program can be several processes**: 3 users run `vim` → 3 processes, 1 program.
- Within a single-threaded process, instructions execute **sequentially**, with no parallelism inside one thread.
- **Threads (slide 3.13):** if a process gets multiple PCs, it has multiple threads, so the PCB must store per-thread details. Details come in Ch 4.

**Analogy:** the program is the recipe. A process is one cook actually making the dish, with their own pots and their own place in the recipe. Threads are several helpers in the _same_ kitchen sharing the ingredients, each at their own line of the recipe.

## 1.2 Process Memory Layout

```
 high address  ┌──────────────┐
               │    STACK     │  function params, return addresses, local vars
               │      ↓       │  grows DOWN on each call
               │              │
               │      ↑       │
               │    HEAP      │  malloc/new memory, grows UP at run time
               ├──────────────┤
               │    DATA      │  global/static variables (initialized + uninitialized/BSS)
               ├──────────────┤
               │    TEXT      │  program code (read-only)
 low address   └──────────────┘
```

In addition to these memory sections, a process has its **current activity**: the PC and the register values.

**Slide 3.8 Class Question — solved**

```c
int count = 7;            // global
int main(void) {
  int n = 5;              // local
  int *p = malloc(40);    // p is local; the 40 bytes are dynamic
}
```

| Item                          | Section   | Why                                           |
| ----------------------------- | --------- | --------------------------------------------- |
| a. `count`                    | **Data**  | Global variable that exists for the whole run |
| b. `n`                        | **Stack** | Local to `main`                               |
| c. `p` (the pointer itself)   | **Stack** | Local variable that holds an address          |
| d. the 40 bytes `p` points to | **Heap**  | Allocated by `malloc` at run time             |
| e. code of `main()`           | **Text**  | Instructions                                  |

The sections that can grow at run time are the **stack and the heap**, and they grow toward each other. ⚠️ Trap: "p is in the heap" is wrong. **p** is on the stack; **what p points to** is in the heap.

## 1.3 Process States

**Problem:** with many processes and one CPU, the OS must know what each process is doing right now.

|State|Meaning|
|---|---|
|**New**|Being created (PCB being built, memory being set up)|
|**Ready**|Can run and is only waiting for a CPU|
|**Running**|Its instructions are executing on a CPU core|
|**Waiting (blocked)**|Can't run until an event happens (I/O completes, a signal arrives)|
|**Terminated**|Finished; being cleaned up|

```
            admitted              scheduler dispatch
   NEW ───────────────► READY ─────────────────────► RUNNING ──exit──► TERMINATED
                         ▲  ▲                          │  │
                         │  └──── interrupt (timer) ───┘  │
                         │                                │ I/O or event wait
                         └── I/O or event completion ── WAITING ◄─┘
```

What each arrow means:

- **Ready → Running:** the CPU scheduler picks this process; the dispatcher loads its context.
- **Running → Ready:** **preemption**, usually a timer interrupt (time slice used up) or a higher-priority process becoming ready.
- **Running → Waiting:** the process itself asks for something slow (e.g. `read()` from disk).
- **Waiting → Ready:** the device interrupts to say "done"; the OS moves the process to the ready queue. It does **not** go straight to running.

**Slide 3.11 Class Question — solved**

|Transition|Possible?|Reason|
|---|---|---|
|a. ready → running|✅|Scheduler dispatch|
|b. waiting → running|❌|When the event finishes, the process must first go to **ready** and wait for the scheduler|
|c. running → ready|✅|Timer interrupt / preemption|
|d. ready → waiting|❌|A process can only start waiting by _executing_ a request (e.g. I/O), which requires running|
|e. running → waiting|✅|I/O request, `wait()` call|

Running → ready is caused by an **interrupt**, typically the timer at the end of a time slice, or preemption by a higher-priority process.

## 1.4 Process Control Block (PCB)

**Problem:** to pause a process and resume it later, the OS must remember **everything** about it somewhere. That place is the PCB (also called the task control block).

**Analogy:** a hospital patient file. Any doctor (CPU) can pick up the file and know exactly where treatment stopped.

|PCB field|What it stores|Used by|
|---|---|---|
|Process state|new/ready/running/waiting/terminated|Scheduler|
|Program counter|Address of the next instruction|Context switch|
|CPU registers|All process-specific register values|Context switch|
|CPU-scheduling info|Priority, pointers into scheduling queues|Scheduler|
|Memory-management info|base/limit values **or** page-table pointer (PTBR value)|MMU setup on dispatch (Ch 9)|
|Accounting info|CPU time used, time elapsed, time limits|OS accounting|
|I/O status info|Open files, allocated devices|I/O system|

**Linux** stores this as `task_struct`: `pid`, `state`, `time_slice`, `parent`, `children`, `files`, `mm` (address space). The PCBs are linked in lists or queues.

🔗 **Connection to Ch 9:** the memory-management field is how the OS reloads the **relocation/limit registers** or the **page-table base register** each time it switches processes. Without it, process B would run with process A's memory map.

## 1.5 Scheduling Queues & the Scheduler

- **Goal:** keep the CPU busy (maximize CPU use) and switch quickly so every process makes progress.
- **Ready queue:** processes in main memory that are ready to run (a linked list of PCBs).
- **Wait queues:** processes waiting for a specific event (one queue per device or event).
- Processes **migrate** between queues during their lifetime.

```
          ┌───────────── ready queue ─────────────┐
 new ───► │ PCB → PCB → PCB                         │ ──dispatch──► CPU ──► exit
          └─────────────────────────────────────────┘                │
              ▲    ▲        ▲          ▲                             │
              │    │        │          └── time slice expired ◄──────┤
              │    │        └── child terminates ◄── wait for child ◄┤
              │    └── interrupt occurs ◄─────── wait for interrupt ◄┤
              └── I/O done ◄── I/O wait queue ◄─── I/O request ◄─────┘
```

- **CPU scheduler (short-term):** picks which ready process runs next. It runs very often (every few ms), so it must be fast.
- **Swapping / medium-term scheduling:** temporarily removes processes from memory (§2.11).
- _(Exam distinction)_ "Process scheduling" is the broad activity of moving processes among queues; "CPU scheduling" is specifically choosing a process from the ready queue for the CPU.

## 1.6 Context Switch — the full story

**Why:** one core can run only one process at a time. Multitasking is an illusion created by **switching very quickly**. Each switch must save the old process's state exactly, otherwise it would resume in the wrong place with the wrong values.

**What triggers it:** a timer interrupt (time slice used up), a blocking system call (I/O, `wait()`), a higher-priority process becoming ready, or process exit.

**Step by step (process P0 → P1):**

1. P0 is running in user mode. The PC and registers hold P0's values.
2. **Trigger:** the timer interrupt fires (or P0 makes a blocking syscall).
3. Hardware switches to **kernel mode**, saves the PC, and jumps to the interrupt handler.
4. The OS **saves P0's context into PCB0**: PC, all registers, state = ready (or waiting).
5. The OS puts PCB0 in the ready queue (or a wait queue).
6. The **CPU scheduler** picks P1 from the ready queue.
7. The **dispatcher** **loads P1's context from PCB1**: registers, memory-management info (base/limit or PTBR), and the TLB is flushed unless entries carry ASIDs (§2.8).
8. It switches to **user mode** and jumps to P1's saved PC. P1 continues exactly where it stopped.
9. Later, P0 is chosen again and its PCB0 is reloaded, so it resumes as if nothing happened.

```
 P0 running │ interrupt/syscall
            ├──► save state into PCB0 ─┐
            │                          │ (P0 and P1 both idle: pure overhead)
            │    reload state from PCB1┘
            │                               P1 running ...
            │                               interrupt/syscall
            │    save state into PCB1 ◄─────┤
            │    reload state from PCB0     │
 P0 running ◄┘
```

**Overhead:** context-switch time is **pure overhead**. No user work is done while switching. It is longer when the OS and PCB are more complex, and it depends on hardware. Some CPUs have **multiple register sets**, so a switch only changes a pointer and is almost free. Hidden costs include a cold cache and a flushed TLB.

**Slide 3.20 Class Question — solved** (switch = 5 μs)

- a. Time slice 10 ms = 10,000 μs → fraction lost = 5 / (10,000 + 5) ≈ **0.05%**. Negligible.
- b. Time slice 10 μs → 5 / (10 + 5) = **33%** of CPU time is wasted on switching. **Lesson:** a time slice that is too short destroys throughput.
- c. **Multiple register sets** per CPU: switching becomes "change the active set pointer".

## 1.7 Process Creation — fork(), exec(), wait()

**Why:** every process (except the first) is created by another process, forming a **process tree**. In Linux, `systemd`/`init` (pid 1) is the root. Each process is identified by a **pid**.

Design options:

- **Resource sharing:** the parent and child share all, some, or none of the resources.
- **Execution:** the parent runs concurrently with the child, **or** waits until the child terminates.
- **Address space:** the child is a **duplicate** of the parent, **or** has a new program loaded into it.

**UNIX calls**

|Call|What it does|
|---|---|
|`fork()`|Creates a child that is a **copy** of the parent (same code, a _copy_ of data, heap, stack, and open files). It returns **0 in the child** and the **child's pid in the parent** (−1 on failure).|
|`exec()`|**Replaces** the calling process's memory with a new program. The pid stays the same. It does not return if it succeeds.|
|`wait()`|The parent blocks until a child exits, then receives the child's pid and exit status.|
|`exit()`|The process ends and returns a status to the parent.|

**Typical shell story (`$ ls`):**

1. The shell calls `fork()` → two identical processes now exist.
2. Child (`fork` returned 0) calls `exec("ls")` → its memory is replaced by `ls`.
3. Parent (`fork` returned the child's pid) calls `wait()` → it moves to the waiting state.
4. `ls` runs, prints, and calls `exit(0)`.
5. The OS wakes the parent (waiting → ready) and `wait()` returns. The shell prints the prompt again.

**Windows:** `CreateProcess()` does fork and exec in one call, with many parameters. There is no copying step.

**Slides 3.27–3.28 Class Questions — solved**

```c
int x = 10;
int main(void){
  if (fork() == 0) { x = x + 5; printf("child %d\n", x); return 0; }
  wait(NULL);
  printf("parent %d\n", x);
}
```

Output, always in this order:

```
child 15
parent 10
```

- **Order:** the parent calls `wait(NULL)` and cannot print until the child exits.
- **Why doesn't the parent print 15?** After `fork`, the child has its own **copy** of `x`. Changing the child's copy doesn't affect the parent's. (Separate address spaces; implemented with copy-on-write.)
- **What if `return 0;` is removed?** The child prints `child 15`, then falls through to `wait(NULL)`. It has no children, so `wait` returns −1 immediately, and the child prints `parent 15`. The parent then prints `parent 10`. Output: `child 15`, `parent 15`, `parent 10` (3 lines).
- **`fork(); fork(); printf("hi\n");`** → the first fork makes 2 processes and the second fork doubles that to 4 → **4 lines**. In general, n forks → 2ⁿ processes.

## 1.8 Process Termination, Zombie, Orphan

- `exit()`: the process finishes. Its status goes to the parent (through `wait()`), and the OS frees its resources.
- `kill()` (or `TerminateProcess` on Windows): a parent can end a child because it exceeded its resources, its task is no longer needed, or the parent is exiting and the OS doesn't allow orphans.
- **Cascading termination:** some OSes kill all descendants when a parent dies. The OS initiates this.

| Property     | Zombie                                                                      | Orphan                                                                       |
| ------------ | --------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| Situation    | The child has **exited**, but the parent hasn't called `wait()` yet         | The **parent exited** while the child is still running (parent never waited) |
| What remains | Only the PCB/process-table entry (PID + exit status)                        | A fully running process                                                      |
| Who fixes it | The parent's `wait()`; if the parent dies, init adopts and reaps it         | **init/systemd** adopts it and later calls `wait()` on it                    |
| Danger       | Many zombies → the process table fills up → no new processes can be created | Usually harmless                                                             |

**Slide 3.32 Class Question — solved**

- a. The child exits and the parent never waits → **zombie**.
- b. The parent exits while the child runs → **orphan**. **init/systemd** adopts and cleans it up.
- c. The child exits and then the parent calls `wait()` → **neither** for long (briefly a zombie until `wait` reaps it).

## 1.9 Mobile Multitasking & Chrome Multiprocess

- **iOS (early):** one **foreground** app, controlled through the UI. Background apps are in memory with tight limits (a short single task, notifications, long-running tasks such as audio).
    
- **Android:** foreground and background apps with fewer limits. A background app uses a **service**, which has no UI and a small memory footprint, and can keep running even if the app is suspended.
    
- **Android importance hierarchy** (killed from the bottom first): foreground → visible → service → background → empty.
    
- **Chrome:** three process types:
    
    - **Browser** process: UI, disk, and network I/O.
    - **Renderer** process: one per site; handles HTML and JavaScript. It runs in a **sandbox** (restricted disk and network I/O), so an exploit is contained.
    - **Plug-in** process: one per plug-in type.
    
    Why it's built this way: a crash in one site kills only its own renderer, not the whole browser. This shows **process isolation as a reliability and security feature**.
    

## 1.10 Interprocess Communication (IPC)

**Problem:** processes are isolated by design (separate address spaces), but **cooperating** processes need to share data. Reasons: information sharing, computation speedup, modularity.

**Two models**

```
 (a) SHARED MEMORY                     (b) MESSAGE PASSING
 ┌─────────┐                           ┌─────────┐
 │ Proc A  │──┐                        │ Proc A  │── send(m) ──┐
 ├─────────┤  │ both map the           ├─────────┤             │
 │ SHARED  │◄─┘ same region            │ Proc B  │◄─receive(m)─┤
 ├─────────┤◄─┐                        ├─────────┤             │
 │ Proc B  │──┘                        │ KERNEL  │◄── queue ───┘
 ├─────────┤                           └─────────┘
 │ KERNEL  │ (only used for setup)
 └─────────┘
```

| Property           | Shared Memory                                                | Message Passing                         |
| ------------------ | ------------------------------------------------------------ | --------------------------------------- |
| Kernel involvement | **Only at setup**; reads/writes are ordinary memory accesses | **Every** send/receive is a system call |
| Speed              | Fast; best for large or frequent data                        | Slower                                  |
| Synchronization    | **The programmer's job** (risk of race conditions)           | Built in through blocking send/receive  |
| Across machines    | No (same machine only)                                       | Yes (network)                           |
| Best for           | Large, frequent data on one machine                          | Small messages, distributed systems     |
**Slide 3.37 Class Question — solved**

- a. Large video frames, many per second, on one machine → **shared memory**.
- b. Chat app on two different phones → **message passing** (no shared RAM across machines).
- c. Occasionally telling another process to stop → **message passing** (small and rare).
- The model that needs the kernel for every exchange is **message passing**.

## 1.11 Producer–Consumer Problem & Bounded Buffer

- The **producer** makes items and the **consumer** uses them (e.g. compiler → assembler, server → client).
- **Unbounded buffer:** the producer never waits; the consumer waits when the buffer is empty.
- **Bounded buffer:** the producer waits when the buffer is full; the consumer waits when it is empty.

**Shared-memory solution (circular buffer)**

```c
#define BUFFER_SIZE 10
item buffer[BUFFER_SIZE];
int in = 0;   // next free slot   (written ONLY by producer)
int out = 0;  // first full slot  (written ONLY by consumer)

// Producer
while (true) {
  while (((in + 1) % BUFFER_SIZE) == out) ;   // full → busy wait
  buffer[in] = next_produced;
  in = (in + 1) % BUFFER_SIZE;
}
// Consumer
while (true) {
  while (in == out) ;                          // empty → busy wait
  next_consumed = buffer[out];
  out = (out + 1) % BUFFER_SIZE;
}
```

- Empty: `in == out`. Full: `(in+1) % SIZE == out`.
- **Only BUFFER_SIZE − 1 slots can be used.** If all slots were filled, `in` would wrap around to equal `out`, which looks exactly like "empty". One slot is sacrificed so the two conditions can be told apart.

**Slide 3.43 Class Question — solved** (SIZE = 4, in = out = 0)

|Step|in|out|Items|
|---|---|---|---|
|Start|0|0|0|
|Produce|1|0|1|
|Produce|2|0|2|
|Produce|3|0|3|
|Producer checks: (3+1)%4 = 0 == out → **waits**||||

- a. It adds **3 items**; in = 3, out = 0.
- b. The consumer removes 2 → out = 2, in = 3 (1 item left).
- c. Only 3 slots, because a 4th item would make in = out = 0, which means "empty". Full and empty must be distinguishable.

## 1.12 Message Passing in Detail

Operations: `send(message)` and `receive(message)`, with fixed or variable message size. The processes first **establish a link** and then exchange messages.

Implementation questions: How is a link established? Can it connect more than 2 processes? How many links per pair? What is its capacity? Fixed or variable message size? One-way or two-way?

Physical link: shared memory, hardware bus, network. Logical link: **direct or indirect, synchronous or asynchronous, automatic or explicit buffering.**

| Property           | Direct                                              | Indirect (Mailbox / Port)                           |
| ------------------ | --------------------------------------------------- | --------------------------------------------------- |
| Naming             | `send(P, msg)`, `receive(Q, msg)`: name the process | `send(A, msg)`, `receive(A, msg)`: name the mailbox |
| Link setup         | Automatic                                           | Only if the processes share a mailbox               |
| Processes per link | Exactly 2                                           | Many                                                |
| Links per pair     | Exactly 1                                           | Several possible                                    |
| Direction          | Usually bidirectional                               | Uni- or bidirectional                               |
| Operations         | —                                                   | Create mailbox, send/receive, delete mailbox        |

**Mailbox sharing problem:** P1 sends to A, and both P2 and P3 call receive. Who gets the message? Possible solutions: (1) allow at most 2 processes per link; (2) allow only one process at a time to execute receive; (3) the system picks the receiver arbitrarily and **tells the sender** who it was.

**Blocking (synchronous) vs non-blocking (asynchronous)**

||Blocking|Non-blocking|
|---|---|---|
|send|Sender waits until the message is received|Sender sends and continues|
|receive|Receiver waits until a message arrives|Receiver gets a message **or null**|

- Blocking send + blocking receive = **rendezvous**.

Producer–consumer becomes trivial with blocking calls: the producer calls `send(item)` in a loop, and the consumer calls `receive(item)` in a loop.

**Buffering (the link's message queue)**

|Capacity|Sender behaviour|
|---|---|
|**Zero**|Always waits for the receiver (rendezvous)|
|**Bounded (n)**|Waits only if the queue is full|
|**Unbounded**|Never waits|

**Slide 3.54 Class Question — solved:** a. zero; b. bounded (n = 10); c. unbounded. Both send and receive blocking = **rendezvous**.

## 1.13 IPC Examples

**POSIX shared memory**

1. `shm_fd = shm_open(name, O_CREAT | O_RDWR, 0666);` creates or opens the object.
2. `ftruncate(shm_fd, 4096);` sets its size.
3. `ptr = mmap(0, 4096, PROT_WRITE, MAP_SHARED, shm_fd, 0);` maps it into the address space.
4. Read and write through `ptr` like normal memory. The consumer does the same `shm_open` + `mmap`, reads, then calls `shm_unlink(name)`.

🔗 Ch 9 link: `mmap` makes page-table entries in **both** processes point to the **same physical frames** (shared pages, §2.9).

**Mach (macOS kernel origin):** everything is a message, **even system calls**. Each task gets two ports at creation: **Kernel** and **Notify**. Messages go through `mach_msg()`, and ports are created with `mach_port_allocate()`. If a mailbox is full, the sender can wait indefinitely, wait at most n ms, return immediately, or temporarily cache the message.

**Windows ALPC (Advanced Local Procedure Call):** for processes on the same machine only, using ports:

1. The client opens a handle to the subsystem's **connection port**.
2. The client sends a connection request.
3. The server creates **two private communication ports** and gives the client a handle to one of them.
4. Client and server use these ports for messages, callbacks, and replies.

## 1.14 Pipes

A pipe is a conduit between two processes. Design questions: one-way or two-way? Half or full duplex? Is a parent–child relationship required? Can it work over a network?

||Ordinary pipe|Named pipe (FIFO)|
|---|---|---|
|Direction|**Unidirectional** (write end → read end)|**Bidirectional**|
|Relationship|**Requires parent–child** (the child inherits the fds through fork)|None needed|
|Lifetime|Exists only while the processes using it exist|Exists in the file system after the processes end|
|Users|2|Several|
|Windows name|Anonymous pipe|Named pipe|

`pipe(fd)` → `fd[0]` is the read end and `fd[1]` is the write end. Each side closes the end it doesn't use.

**Slide 3.61 Class Question — solved:** a. `ls | less` → **ordinary pipe**. b. Unrelated programs using a name in the file system → **named pipe**. c. Laptop ↔ server in another country → **socket**. d. Two local processes rapidly updating a large array → **shared memory**.

## 1.15 Client–Server: Sockets & RPC

**Socket** = an endpoint for communication = **IP address : port**. Example: `161.25.19.8:1625` is port 1625 on host 161.25.19.8.

- A connection is a **pair** of sockets.
- Ports below 1024 are **well known** (HTTP 80, SSH 22, FTP 21). A client gets an arbitrary port above 1024.
- `127.0.0.1` is the **loopback** address (this machine).
- Java socket types: **TCP** (connection-oriented, `Socket`/`ServerSocket`), **UDP** (connectionless, `DatagramSocket`), and **MulticastSocket** (one sender to many receivers).

**Slide 3.65 Class Question — solved:** the existing connection is `146.86.5.20:1625 ↔ 161.25.19.8:80`. A new tab gets a **new** client port, e.g. `146.86.5.20:1626 ↔ 161.25.19.8:80`. It can't reuse 1625 because **every connection must be a unique socket pair**. Two identical pairs couldn't be told apart, so incoming packets wouldn't know which tab they belong to.

**RPC (Remote Procedure Call):** makes a call to a function on another machine look like a local call.

```
client app → client STUB → (marshal params, send message) → network
           → server port → server STUB (unmarshal) → actual procedure
           → result flows back the same way
```

1. The client calls `f(x)`, which actually calls the **client stub**.
2. The stub locates the server (through the **matchmaker/rendezvous** daemon at a fixed port) and **marshals** the parameters into a message.
3. The message is sent to the server's port.
4. The **server stub** unmarshals the parameters and calls the real `f`.
5. The result is marshalled and sent back; the client stub returns it to the caller.

- **XDR (External Data Representation)** handles big-endian vs little-endian differences between machines.
- **Semantics:** network messages can be lost or duplicated, so **at most once** (the server keeps timestamps/IDs and ignores duplicates) and **exactly once** (at most once + an **ACK**; the client resends until it gets the ACK).
- Windows stubs are compiled from **MIDL** specifications.

**Slide 3.71 Class Question — solved** (`withdraw(1000)` resent after no reply):

- a. If the first message _did_ arrive and only the reply was lost, the server withdraws **twice** → ৳2000 gone.
- b. **At most once:** each message carries a unique ID/timestamp. The server remembers IDs it has already handled and ignores the duplicate.
- c. **Exactly once:** adds an **ACK**. The client keeps resending until it receives the ACK, so the request is guaranteed to run once (not zero times) and never twice.

## 1.16 Race Condition (bridge to Ch 6)

**Attempt to use all N buffers:** add a shared `counter`. The producer does `counter++` and the consumer does `counter--`. `counter++` is really:

```
register1 = counter
register1 = register1 + 1
counter   = register1
```

**Interleaving with counter = 5 (slide 3.81):**

|Step|Who|Action|Result|
|---|---|---|---|
|S0|Producer|reg1 = counter|reg1 = 5|
|S1|Producer|reg1 = reg1 + 1|reg1 = 6|
|—|_context switch_|||
|S2|Consumer|reg2 = counter|reg2 = 5|
|S3|Consumer|reg2 = reg2 − 1|reg2 = 4|
|S4|Producer|counter = reg1|counter = 6|
|S5|Consumer|counter = reg2|counter = **4** ❌ (should be 5)|

**Race condition:** the outcome depends on the **order** in which concurrent accesses to shared data happen. 🔗 This is why context switching (§1.6) matters here: the switch can happen _between_ machine instructions, and saving or restoring registers doesn't protect a variable in shared memory.

**Slide 3.82 — Why was there no race in the first (N−1) solution?** `in` is written **only** by the producer and `out` **only** by the consumer. No variable is written by both processes. Each one only _reads_ the other's variable, so no update can be lost.

---

# PART 2 — CHAPTER 9: MAIN MEMORY

## 2.1 Background & Hardware Protection (Base + Limit)

**Problem.** Many processes share one RAM, and RAM obeys any address it receives. Without checks, process A could overwrite process B's data or the OS itself. Example: a buggy pointer in a game overwrites the kernel → the whole system crashes, or malware reads your banking app's memory.

**Solution:** each process gets a legal range `[base, base + limit)`.

- **Base register:** the smallest legal physical address.
- **Limit register:** the size of the range.

**Mechanism (on EVERY user-mode memory access):**

```
CPU address ──► address ≥ base ? ──no──► TRAP to OS (addressing error)
                     │yes
                     ▼
            address < base+limit ? ──no──► TRAP
                     │yes
                     ▼
                  MEMORY
```

1. The CPU generates an address in user mode.
2. Hardware compares it with base and base + limit. This is done **by hardware**, because a software check on every access would be far too slow.
3. If it is legal → memory. If not → trap → the OS typically kills the process (segmentation fault).
4. **Loading base/limit is a privileged instruction**, allowed only in kernel mode. On each context switch, the OS loads them from the PCB.
5. The kernel itself runs in kernel mode with unrestricted access.

**Slide 9.7 Class Question — solved** (base = 300040, limit = 120900 → legal range 300040 … 420939)

|Address|Result|Reason|
|---|---|---|
|a. 300040|✅ allowed|Equals base (inclusive)|
|b. 420939|✅ allowed|The last legal byte (base + limit − 1)|
|c. 420940|❌ trap|Equals base + limit, which is excluded|
|d. 256000|❌ trap|Below base|
|e. 380000|✅ allowed|Inside the range|

The load instructions must be privileged because if user code could set them, a process could simply set base = 0 and limit = all memory and **bypass protection completely**.

## 2.2 Address Binding

**Problem:** the compiler doesn't know where in RAM the program will end up. Somebody has to turn names like `count` into real addresses.

Address forms over a program's life:

```
source code ──compiler──► object module ──linker──► load module ──loader──► in-memory image
 symbolic (count)          relocatable               (+ libraries)            absolute (74014)
                           ("14 bytes from start")
```

**Three binding times**

|When|How|Example|Flexibility|
|---|---|---|---|
|**Compile time**|Location known in advance → **absolute code**|Microwave firmware always at 0x8000; MS-DOS `.COM` files|Must recompile if the start address changes|
|**Load time**|Compiler produces **relocatable code**; the loader fixes addresses|Program placed wherever memory is free when loaded|Re-**load** to move it; it can't move while running|
|**Execution time**|Binding happens on **every access** at run time|Modern OSes with paging|The process can be **moved while running**; needs **hardware (MMU, relocation register)**|

**Slide 9.11 Class Question — solved:** a. **compile time**; b. **load time**; c. **execution time**. Only (c) needs special hardware: the **MMU / relocation (base) + limit registers**.

## 2.3 Logical vs Physical Address & the MMU

||Logical (virtual) address|Physical address|
|---|---|---|
|Generated by|The **CPU** (the program)|The MMU output, seen by the **memory unit**|
|Range|0 … max for each process|Real RAM locations|
|Visible to the program?|Yes|**Never**|

- **Same** under compile- and load-time binding; **different** under execution-time binding.
- **Logical address space** = all logical addresses a program generates. **Physical address space** = the matching physical addresses.

**MMU (Memory-Management Unit):** a hardware device that maps logical → physical at run time. Simplest MMU: a **relocation register** (the base register, renamed).

```
CPU ── logical 346 ──► [ + relocation 14000 ] ── physical 14346 ──► MEMORY
```

With a limit check added (contiguous allocation):

```
logical addr ──► < limit ? ──no──► TRAP
                   │yes
                   ▼
               + relocation ──► physical addr ──► memory
```

(Note: the **limit check comes first, on the logical address**, and the relocation is added afterwards. This is the order in slide 9.21.)

**Why logical addressing is useful:** **isolation** (a process can't even _name_ another process's memory), **portability/relocatability** (the same program works wherever it is loaded), and it makes compaction, paging, and swapping possible.

## 2.4 Dynamic Loading vs Dynamic Linking

||Dynamic loading|Dynamic linking (shared libraries)|
|---|---|---|
|What is delayed|**Loading** a routine into memory until it is first called|**Linking** to a library until run time|
|Goal|Don't waste memory on code that is rarely used|One copy of a library shared by many processes; easy updates|
|OS support|**Not required**; done through program design (the OS may provide helper libraries)|**Required**: the OS must map the library into multiple address spaces|
|Mechanism|Check whether the routine is loaded → if not, the relocatable loader loads it|A **stub** in the program finds the library routine in memory (loading it if needed) and **replaces itself** with the routine's address|
|Example|Photo editor loads its RAW importer only when a RAW file is opened|`libc.so` / `.dll` shared by 40 processes|

**Static linking:** library code is copied into **every** binary. That means bigger files, duplicate copies in RAM, and a library fix requires **relinking** every program. Its advantages: no missing-library problems ("DLL hell") and no lookup cost at call time.

**Stub story (dynamic linking):**

1. The program calls `printf`. The first call goes to a small **stub**.
2. The stub asks the OS: is `printf` from libc already in this process's address space?
3. If not, the OS maps the library's pages in (they may already be in RAM from another process; those are **shared pages**).
4. The stub **overwrites itself** with the real address of `printf` and jumps there.
5. Later calls go directly to `printf`.

- Updating the library on disk → every program uses the new version the next time it runs. **Versioning** keeps old programs on compatible versions.

**Slide 9.18 Class Question — solved:** a. dynamic **loading**; b. dynamic **linking**; c. dynamic **linking**. **Dynamic linking** needs OS help, because only the OS can make one physical copy visible in multiple protected address spaces.

## 2.5 Contiguous Memory Allocation

Memory is split into an **OS partition** (usually low memory, with the interrupt vector) and **user processes** (high memory). Each process occupies **one contiguous block**.

- Relocation + limit registers protect processes from each other and from the OS. Because the MMU maps addresses dynamically, the **kernel can even change size** (e.g. load a device driver only while it is needed).

**Variable partitioning**

- Partitions are sized exactly to each process's needs.
- **Hole** = a block of free memory. Holes are scattered throughout memory.
- An arriving process gets memory from a hole that is big enough. The leftover becomes a smaller hole.
- When a process exits, its partition becomes a hole, and **adjacent holes merge**.
- The OS keeps track of **allocated partitions** and **free holes**.
- The degree of multiprogramming is limited by the number of partitions.

(**Fixed partitioning**, by contrast, uses pre-set sizes, wastes the unused space _inside_ each partition (internal fragmentation), and limits the number of processes to the number of partitions.)

**Dynamic storage-allocation problem:** how to satisfy a request of size n from the list of holes.

|Strategy|Rule|Search cost|Leftover|
|---|---|---|---|
|**First fit**|The first hole that is big enough|Stops early → **fastest**|Varies|
|**Best fit**|The smallest hole that is big enough|Whole list (unless sorted)|**Smallest** leftover (tiny, often useless slivers)|
|**Worst fit**|The largest hole|Whole list|**Largest** leftover (likely still usable)|
|First fit and best fit are better than worst fit for both speed and storage use.||   |   |

**Slide 9.24 Class Question — solved** Holes (KB, in memory order): **150, 450, 250, 350, 550**. Requests: **240, 400, 130, 480**.

_First fit_

|Request|Goes to|Holes after|
|---|---|---|
|240|450 → 210|150, 210, 250, 350, 550|
|400|550 → 150|150, 210, 250, 350, 150|
|130|150 (first) → 20|20, 210, 250, 350, 150|
|480|❌ largest hole is 350|**fails**|

_Best fit_

|Request|Goes to|Holes after|
|---|---|---|
|240|250 → 10|150, 450, 10, 350, 550|
|400|450 → 50|150, 50, 10, 350, 550|
|130|150 → 20|20, 50, 10, 350, 550|
|480|550 → 70|20, 50, 10, 350, 70 ✅|

_Worst fit_

|Request|Goes to|Holes after|
|---|---|---|
|240|550 → 310|150, 450, 250, 350, 310|
|400|450 → 50|150, 50, 250, 350, 310|
|130|350 → 220|150, 50, 250, 220, 310|
|480|❌ largest hole is 310|**fails**|

✅ **Only best fit satisfies all four requests.** It kept the big 550 hole intact for the large 480 request. First fit and worst fit "spent" the big holes on small requests.

## 2.6 Fragmentation

||Internal fragmentation|External fragmentation|
|---|---|---|
|Where the waste is|**Inside** an allocated block|**Between** allocated blocks|
|Cause|Allocation unit is larger than the request (fixed blocks, pages, rounding up)|Variable-size holes scattered around memory|
|Example|Ask for 9 KB with 4 KB units → get 12 KB → **3 KB wasted**|980 KB free in total, but split up, so a 480 KB request can't fit|
|Fix|Smaller allocation units|**Compaction**, or paging (noncontiguous allocation)|
|Occurs in|Paging, fixed partitions|Variable partitions, segmentation|

**50-percent rule:** with first fit, for N allocated blocks about **0.5 N** blocks are lost to fragmentation. That means **one-third** of memory may be unusable.

**Compaction:** shuffle memory contents so all free space forms one big block.

- Only possible if relocation is **dynamic (execution-time binding)**, because processes get moved and their addresses must still work. Moving one only requires updating its relocation register.
- Expensive: it copies large amounts of memory and the CPU does no useful work meanwhile. I/O in progress also complicates it.
- The **backing store** (disk) has the same fragmentation problem.

**Slide 9.27 Class Question — solved:** a. **internal** (3 KB unused inside the block). b. **external**. c. **internal** (the process gets 2 bytes it didn't ask for, because tracking a 2-byte hole costs more than it is worth). Compaction can only fix **(b)**, and it requires **execution-time (dynamic) relocation**.

## 2.7 Paging

**Problem:** contiguous allocation causes external fragmentation and needs compaction. Idea: **let a process's memory be scattered**, so any free piece of RAM can be used.

**Analogy:** a book (process) cut into equal pages and stored in whatever free slots a bookshelf has. A table of contents (the **page table**) tells you which slot holds page 7.

**Definitions**

- **Frame:** a fixed-size block of **physical** memory (a power of 2, from 512 bytes to 16 MB).
- **Page:** a block of **logical** memory of the **same size** as a frame.
- **Page table:** one per process; **page number → frame number**.
- The OS keeps a **free-frame list**. A program of N pages needs N free frames, which can be **anywhere**.
- The backing store is split into pages as well.
- ✅ **No external fragmentation.** ❌ **Internal fragmentation still exists** (in the last page).

**Splitting the address:** for a logical address space of 2ᵐ and page size 2ⁿ:

```
 | page number p | page offset d |
 |   m − n bits  |    n bits     |
```

- **p** is an index into the page table → gives the frame number f.
- **d** is the distance inside the page. It is copied unchanged, because pages and frames are the same size.

**Translation steps**

1. The CPU generates logical address L.
2. p = L div page_size (the top bits), d = L mod page_size (the bottom bits).
3. Hardware reads the page-table entry `table[p]` → frame f (checking the valid bit and protection bits).
4. Physical address = **f × page_size + d** (i.e. the bits f concatenated with d).
5. That address is sent to memory.

```
CPU ─► [ p | d ] ─► page table[p] = f ─► [ f | d ] ─► physical memory
```

**Why page sizes are powers of 2:** splitting into p and d becomes **just cutting the bit string**. No division hardware is needed and the translation is instant. With a non-power-of-2 size, every memory access would need a slow division and modulo.

**Textbook example (slide 9.32):** n = 2 (4-byte pages), m = 4 (16-byte logical space), 32-byte physical memory (8 frames). Page table: 0→5, 1→6, 2→1, 3→2. Logical 0 → page 0, offset 0 → 5×4 + 0 = **20**. Logical 3 → 20 + 3 = **23**. Logical 4 → page 1, offset 0 → 6×4 = **24**. Logical 13 → page 3, offset 1 → 2×4 + 1 = **9**.

**Slide 9.33 Class Question — solved** (1 KB pages, 16-bit addresses; table 0→3, 1→7, 2→5, 3→1)

- Offset = log₂(1024) = **10 bits**; page number = 16 − 10 = **6 bits** (64 pages).
- **2100:** p = ⌊2100/1024⌋ = 2, d = 2100 − 2048 = 52 → frame 5 → 5×1024 + 52 = **5172**.
- **3500:** p = 3, d = 3500 − 3072 = 428 → frame 1 → 1024 + 428 = **1452**.

**Internal fragmentation calculation (slide 9.34)**

- Page = 2,048 B, process = 72,766 B → 72,766 = 35 × 2,048 + 1,086 → **36 pages** needed.
- Waste = 2,048 − 1,086 = **962 bytes**.
- Worst case: 1 frame − 1 byte. Average: ½ frame.
- **Trade-off:** small pages mean less internal fragmentation but **more page-table entries** (more memory and more overhead). Page sizes have grown over time; Solaris supports 8 KB **and** 4 MB pages.

**Free frames:** when a process arrives, the OS takes N frames from the free-frame list, puts their numbers into the new page table, and removes them from the list. The OS also keeps a **frame table** (which frames are free, and who owns each allocated one).

🔗 **Important:** the user process sees **one contiguous space**, 0 … max. Only the OS and hardware know that it is scattered. A process **cannot reach a frame that isn't in its page table**, which is automatic protection.

## 2.8 Page-Table Implementation, TLB, Effective Access Time

**Where does the page table live?** It is too big for registers, so it sits in **main memory**.

- **PTBR (page-table base register):** points to the current process's page table. A context switch only needs to change this one register (its value comes from the PCB).
- **PTLR (page-table length register):** the size of the table (to catch invalid pages).

**Problem:** every access now takes **two** memory accesses: one for the page-table entry and one for the actual data. **Memory runs at half speed.** ❌

**Solution: the TLB (translation look-aside buffer)**, a small, very fast **associative memory**: a cache of recent page→frame translations, **searched in parallel**.

**Translation with the TLB**

```
CPU ─► [p | d]
        │
        ├─► TLB lookup (parallel search for p)
        │     HIT  ─► frame f ───────────────┐
        │     MISS ─► page table in memory ─► f, then insert (p,f) into TLB
        ▼                                     │
                     physical [f | d] ◄───────┘ ─► memory
```

1. The CPU issues (p, d).
2. The TLB compares p against **all entries simultaneously**.
3. **Hit:** get f immediately → 1 memory access in total.
4. **Miss:** read the page table in memory (PTBR + p) → f. **Load (p, f) into the TLB** (if the TLB is full, a **replacement policy** such as LRU, random, or round-robin picks a victim; **wired-down** entries, such as kernel ones, are never removed). Then access memory → 2 accesses in total.

- TLB size: **64 to 1,024 entries**.
- **ASIDs (address-space identifiers):** each entry is tagged with a process ID. Without ASIDs, the TLB must be **flushed on every context switch**, otherwise the new process would use the old process's translations. A flushed TLB means a burst of misses after every switch, which is a hidden cost of context switching.

**Effective Access Time (EAT)** Let α = hit ratio and m = memory access time (TLB lookup time ignored): **EAT = α·m + (1 − α)·2m** _Why it works:_ it is a weighted average. A fraction α of the accesses costs one memory access, and the rest cost two.

- Slide example: m = 10 ns, α = 0.80 → 0.8×10 + 0.2×20 = **12 ns** (a 20% slowdown). α = 0.99 → **10.1 ns** (a 1% slowdown).
- If the TLB lookup takes ε: EAT = α(ε + m) + (1−α)(ε + 2m).

**Slide 9.41 Class Question — solved** (m = 50 ns)

- a. α = 0.9 → 0.9×50 + 0.1×100 = 45 + 10 = **55 ns** (a 10% slowdown).
- b. Slowdown < 5% → EAT < 52.5 ns → 50α + 100(1−α) < 52.5 → 100 − 50α < 52.5 → α > **0.95**. The hit ratio must be above 95%.

Common mistakes: forgetting that a miss costs **2m** (not m), and using the hit percentage as a number of nanoseconds.

## 2.9 Protection in Paging & Shared Pages

**Protection bits** in each page-table entry: read-only / read-write / execute-only. For example, writing to a code page → trap. **Valid–invalid bit:**

- **v**: the page is part of the process's logical address space (a legal page).
- **i**: it is not → access → **trap** to the kernel.
- Alternatively, the **PTLR** limits the table length.

**Slide 9.44 Class Question — solved** (14-bit addresses 0–16383, 2 KB pages → 8 pages; the program uses 0–10468)

- Pages used: 10468 / 2048 = 5.11 → pages **0–5** valid, **6–7** invalid.
- a. **10000** → page 4 (8192–10239) → valid → ✅ succeeds.
- b. **11500** → page 5 (10240–12287) → valid → ✅ **succeeds**, even though it is past 10468!
- c. **13000** → page 6 → invalid → ❌ **trap**.
- **The hardware doesn't catch every bad access.** Protection works at **page granularity**. Addresses 10469–12287 are inside the last valid page, which is the internal-fragmentation area. That is why systems also use a PTLR or fine-grained checks.

**Shared pages**

- **Shared code:** one copy of read-only **reentrant** (pure) code (code that never modifies itself) is shared among processes. Example: 40 users run a text editor with 150 KB of code and 50 KB of data each → without sharing, 40 × 200 = 8,000 KB; with sharing, 150 + 40×50 = **2,150 KB**.
- The page tables of all those processes map the code pages to the **same frames**. Each process has its **own data pages** (private frames).
- This is similar to threads sharing one address space.
- If read-write sharing is allowed, it can be used for IPC (POSIX shared memory, §1.13).
- **Protection:** shared code pages are marked **read-only**, so no process can modify them. Private data lives in separate frames that are not in other processes' page tables.
- **Copy-on-write (COW):** after `fork()`, parent and child **share** all pages marked read-only. When one of them writes, a trap occurs and the OS copies **only that page**. This is how the child in §1.7 gets "its own copy" of `x` cheaply.

||Shared pages|Private pages|
|---|---|---|
|Contents|Reentrant code, libraries|Data, stack, heap|
|Copies in RAM|One|One per process|
|Protection|Read-only (or explicit RW for IPC)|Read-write for the owner only|
|Example|libc code, editor code|Each user's document buffer|

## 2.10 Structure of the Page Table

**Problem:** a 32-bit address space with 4 KB pages has 2³²/2¹² = **2²⁰ ≈ 1 million entries** × 4 B = **4 MB per process**, which would have to be contiguous. With 100 processes, that is 400 MB just for page tables, and most entries are unused. Solutions: **hierarchical**, **hashed**, and **inverted** page tables.

### Hierarchical (multi-level) paging

"Page the page table": only the pieces of the page table that are actually needed get allocated. **Two-level, 32-bit, 4 KB pages:**

```
 | p1 (10) | p2 (10) | d (12) |
   outer     inner     offset
```

1. **PTBR → outer page table**; entry `outer[p1]` → the frame of an inner page table.
2. `inner[p2]` → frame f.
3. Physical = f | d.

- This is called a **forward-mapped** page table.
- Each inner table = 2¹⁰ entries × 4 B = **4 KB = exactly one page**.
- Outer table entries for unused regions are just marked invalid, so **no inner table is allocated for them**.

**Slide 9.51 Class Question — solved**

- a. Single-level table: 2²⁰ × 4 B = **4 MB**.
- b. The lowest 4 MB = 1024 pages = **1 inner table**. One stack page at the top = **1 more inner table**. Plus **1 outer table**. Total = 3 × 4 KB = **12 KB** (compared with 4 MB).
- c. On a TLB miss: outer table + inner table + the data itself = **3 memory accesses**.

**64-bit problem:** 4 KB pages → 2⁵² entries. Two levels → the outer table has 2⁴² entries = 2⁴⁴ bytes. Even with three levels, the 2nd outer table is 2³⁴ bytes, so that would mean **4+ memory accesses per miss**. Too many levels are slow → hashed/inverted tables.

### Hashed page tables

For address spaces **> 32 bits**.

```
virtual page p ─► hash(p) ─► bucket ─► chain: [p', f', next] → [p, f, next] → ...
```

1. Hash the virtual page number → bucket index.
2. Walk the chain. Each element contains **(1) virtual page number, (2) frame number, (3) next pointer**.
3. Compare page numbers. On a match → use the frame f. No match → page fault/invalid.

- **Clustered page tables:** each element maps **several pages (e.g. 16)**. Good for **sparse** address spaces.

### Inverted page table

Turn the problem around: **one entry per physical frame**, not per virtual page. **One table for the whole system.**

- Entry i = **(pid, page number)** of whatever is stored in frame i.
- Logical address = **⟨pid, p, d⟩**. Search the table for an entry matching (pid, p). If it is found at index **i**, then the physical address = **i | d**.
- ✅ Table size depends only on the **size of RAM**, not on the number of processes or the virtual address size.
- ❌ Lookup means **searching** the table → slow. Fixes: a **hash table** (narrows the search to a few entries) plus the **TLB**.
- ❌ **Shared memory is hard:** each frame has room for only one (pid, page) owner, so only **one** virtual address can map to a shared frame at a time.

**Slide 9.58 Class Question — solved** (8 GB RAM, 4 KB pages, 8-byte entries)

- a. Entries = 2³³ / 2¹² = **2²¹ = 2,097,152**. Size = 2²¹ × 8 = 2²⁴ = **16 MB**.
- b. **No change** for 200 processes vs 20, because the size depends only on physical memory.
- c. It makes **lookup slower** (search/hash instead of direct indexing) and **sharing harder** (one mapping per frame).

**Comparison**

||Single-level|Hierarchical|Hashed|Inverted|
|---|---|---|---|---|
|Tables|One per process|One tree per process|One per process (or system)|**One for the system**|
|Size grows with|Virtual address space|Memory actually used|Pages in use|**Physical RAM**|
|Lookup|1 access|1 per level|Hash + chain walk|Search (hash + TLB)|
|Best for|Small address spaces|32-bit|> 32-bit, sparse|Large virtual space, **many processes**|
|Sharing|Easy|Easy|Easy|**Hard**|

**Oracle SPARC Solaris** (a real 64-bit example): **two hash tables** (one for the kernel, one for all user processes). Each entry covers a **contiguous region** (base + span), not just one page. Lookup order: **TLB** → on a miss the hardware walks the **TSB (translation storage buffer)**, a cache of TTEs (translation table entries) → on a miss the **kernel** searches the hash table, puts the TTE into the TSB, and the MMU completes the translation.

## 2.11 Swapping

**Problem:** the processes in the system together need more memory than is physically available.

**Standard swapping:** move an **entire process** to the **backing store** (a fast disk large enough for all memory images, with direct access), and bring it back later.

- The total memory of all processes can **exceed physical RAM**.
- **Roll out, roll in:** a variant for priority scheduling. A low-priority process is swapped out so a high-priority one can run.
- Most of the swap time is **transfer time**, which is proportional to the amount of memory swapped.
- The ready queue can contain processes whose memory images are on disk.

**Does a process have to return to the same physical addresses?** That depends on binding: yes with compile/load-time binding; no with execution-time binding. **Pending I/O:** you can't swap out a process whose memory is the target of an active I/O operation (the data would land in the wrong process). Fixes: never swap processes with pending I/O, **or** do I/O only into kernel buffers (**double buffering**, which adds overhead).

**Context-switch cost with swapping (slide 9.64):** a 100 MB process at 50 MB/s → swap out **2 s** + swap in another 100 MB process **2 s** = **4 s** per switch. 😱 This can be reduced by swapping only what is really used (`request_memory()` / `release_memory()`).

**Modern systems:** standard swapping is not used. **Swapping with paging** is used instead: **individual pages** are paged out and paged in. On UNIX, Linux, and Windows, swapping is normally **off** and starts only when free memory drops below a threshold.

||Standard swapping|Swapping with paging|
|---|---|---|
|Unit moved|Whole process|Individual pages|
|Transfer cost|Huge|Small|
|Process can run partially in RAM?|No|Yes|
|Used today?|Rarely|Yes (Linux, Windows)|

**Mobile systems don't swap**, because:

- Flash storage is **small**.
- Flash has a **limited number of write cycles** (swapping would wear it out).
- **Throughput** between flash and the CPU is poor.
- Battery cost.

What they do instead:

- **iOS:** asks apps to **voluntarily give up memory**. Read-only data (code) is thrown away and reloaded from flash later. Apps that don't comply are **terminated**.
- **Android:** **terminates apps**, but first **saves the app state to flash** so it can restart quickly.
- Both support paging.

**Slide 9.68 Class Question — solved:** 60 tabs on an 8 GB laptop with the disk constantly busy → memory demand > RAM, so the OS is **paging/swapping heavily** (thrashing). It spends its time moving pages, not running programs. Real fixes: **(1) add more RAM; (2) reduce the load** (close tabs or apps). A phone doesn't behave this way because it **doesn't swap**; it **kills background apps** instead.

## 2.12 Real Architectures

**Intel IA-32:** supports **segmentation** and **segmentation with paging**.

- Each segment up to 4 GB; up to **16 K segments per process**: **8 K private (LDT, local descriptor table)** + **8 K shared (GDT, global descriptor table)**.
- Translation: **CPU logical address (selector, offset) → segmentation unit → linear address → paging unit → physical address**. The paging unit is the equivalent of an MMU.
- Pages are **4 KB** (two-level: page directory 10 bits | page table 10 bits | offset 12 bits) or **4 MB** (page directory points straight to the page, 22-bit offset).
- **PAE (Page Address Extension):** lets 32-bit apps reach more than 4 GB. **3-level** paging (the top 2 bits select a **page directory pointer table**), **64-bit entries**, **36-bit** physical addresses → **64 GB** of RAM.

**Intel x86-64:** 64 bits in theory (> 16 exabytes). In practice **48-bit** virtual addresses, **4-level** paging, page sizes **4 KB, 2 MB, 1 GB**. With PAE: 48-bit virtual and **52-bit** physical addresses.

**ARM (mobile):** energy-efficient. Pages of **4 KB / 16 KB**; **sections** of **1 MB / 16 MB**. **One-level** paging for sections, **two-level** for pages. **Two TLB levels:** **two micro-TLBs** (data and instruction) plus **one main TLB**. Lookup order: micro-TLB → main TLB → on a miss, the CPU **walks the page table in hardware**.

---

# PART 3 — SOLVED CH 9 SAMPLE QUESTIONS

**1. Logical vs physical address.** Logical = generated by the CPU, the program's view (0…max). Physical = the address actually sent to RAM. They differ under execution-time binding, where the MMU converts one to the other on every access. Example: logical 346 + relocation 14000 = physical 14346.

**2. Base and limit registers.** Base = the smallest legal physical address; limit = the size of the range. Hardware checks base ≤ addr < base + limit on every user-mode access and traps otherwise. Only the kernel can load them (privileged), on every context switch, from the PCB.

**3. Dynamic loading + one advantage.** A routine is loaded only when it is first called. Advantage: better memory use, since rarely used code (e.g. error handlers) never takes up RAM.

**4. Static vs dynamic linking.** Static: library code is copied into each executable at link time (10 programs = 10 copies of `printf`). Dynamic: a stub links to the one shared copy of `libc.so` at run time. The trade-offs are in Q25.

**5. Internal fragmentation, example.** Space wasted _inside_ an allocated block. With 4 KB pages, a 9 KB process gets 3 pages (12 KB), and 3 KB is wasted.

**6. Why page sizes are powers of 2.** The page number and offset are then just the high and low bits of the address. Translation is bit-slicing with no division, so it is fast and simple in hardware.

**7. Role of hardware support.** Translation and checking happen on _every_ memory access, billions per second, which is far too frequent for software. Hardware (MMU, base/limit registers, TLB, page-table registers, mode bit) makes translation fast and protection unbypassable.

**8. TLB definition.** A small, fast, associative (parallel-search) hardware cache of recent page-number → frame-number translations, which avoids the extra page-table memory access.

**9. Memory protection.** Making sure that each process can access only its own memory (and with the right rights: read/write/execute), and that user processes can't touch the OS.

**10. Shared pages.** Frames mapped into several processes' page tables, usually for read-only reentrant code. They save memory (one copy instead of N) and can also be used for IPC.

**11. Standard swapping.** Moving an entire process between main memory and the backing store, so the total process memory can exceed RAM.

**12. Why mobile avoids swapping.** Limited flash space, limited write cycles, poor flash-to-CPU throughput, and battery. Instead, apps release memory or get killed (with their state saved).

**13. How the TLB improves translation.** On a hit, the translation takes almost no time, so the cost is 1 memory access instead of 2. With hit ratios around 99%, EAT ≈ m (e.g. 10.1 ns vs 20 ns).

**14. Shared vs private pages.** See the table in §2.9: editor code (shared, read-only) vs each user's document buffer (private, read-write).

**15. Hashed page table.** See §2.10. Hash the virtual page number → bucket → chain of (VPN, frame, next) → compare to find a match.

**16. Inverted vs traditional.** Traditional: one table per process with one entry per virtual page, indexed directly. Inverted: one system-wide table with one entry per physical frame containing (pid, page), searched (hashed). Smaller, but slower lookup and hard sharing.

**17. Standard swapping vs swapping with paging.** See the table in §2.11.

**18. Why protection is essential in multiprogramming.** Many processes share RAM at the same time. Example: process A has a buggy pointer `*p = 0` with p pointing into B's array. Without protection, B silently gets corrupted data, or the OS is overwritten and the system crashes. Malicious processes could also read passwords from other processes' memory.

**19. Compiled for 1000, loaded at 5000.** This is **load-time binding** (relocatable code adjusted by the loader), or execution-time binding if the MMU adds the offset on every access. It is more flexible than compile-time binding because the same binary runs at any free address with no recompiling. Compile-time code only works at 1000.

**20. Compare first/best/worst fit.** See §2.5. Best fit usually wastes the least _right away_ (the tightest fit) and keeps big holes for big requests. However, it leaves tiny unusable slivers and searches the whole list. First fit is the fastest with similar utilization. Worst fit is generally the poorest.

**21. Internal vs external, example.** Internal: a 9 KB request rounded up to 12 KB. External: holes of 100 + 100 + 100 KB free (300 KB total), but a 250 KB process can't be placed.

**22. Shared libraries' benefits.** Memory: one copy of libc serves all processes. Updates: replacing `libssl.so` patches every program at its next run. Examples: Linux `.so`, Windows `.dll`, macOS `.dylib`.

**23. Free blocks exist but a large process can't fit.** **External fragmentation.** Solutions: compaction (needs execution-time binding), or paging/noncontiguous allocation.

**24. 500 KB memory; processes 212, 117, 88, 226.** If memory is one free 500 KB hole, all three strategies behave identically (there is only one hole to choose): 212 → 288 left; 117 → 171 left; 88 → 83 left; 226 → ❌ doesn't fit (83 < 226). Free memory left = 83 KB for all three. _(If your teacher gives partitions instead, use the method of §2.5; see Q26.)_

**25. Stubs + static vs dynamic trade-offs.** Stub story: see §2.4.

||Static|Dynamic|
|---|---|---|
|Memory|Duplicate copies in each process|One shared copy|
|Disk size|Large binaries|Small binaries|
|Performance|Slightly faster calls, no load-time lookup|First call pays the stub/lookup cost|
|Updates|Must relink every program|Update the library once|
|Risk|Self-contained|Missing or incompatible version ("DLL hell") → versioning|

**26. Blocks 100, 500, 200, 300, 600; process 212.**

- First fit → **500** (leftover 288).
- Best fit → **300** (leftover 88).
- Worst fit → **600** (leftover 388). With variable partitions, each leftover becomes a new hole. Small leftovers (88) tend to cause **external** fragmentation. **Internal** fragmentation happens only if the leftover is given to the process too (fixed partitions / no splitting), e.g. 300 − 212 = 88 KB wasted inside the block.

**27. 64 pages × 1024 words, 32 frames.** a. Logical = log₂64 + log₂1024 = 6 + 10 = **16 bits**. b. Physical = log₂32 + 10 = 5 + 10 = **15 bits**.

**28. 1 KB pages (page = ⌊addr/1024⌋, offset = addr mod 1024):**

|Address|Page|Offset|Check|
|---|---|---|---|
|a. 3085|**3**|**13**|3×1024 = 3072|
|b. 42095|**41**|**111**|41×1024 = 41984|
|c. 215201|**210**|**161**|210×1024 = 215040|
|d. 650000|**634**|**784**|634×1024 = 649216|
|e. 2000001|**1953**|**129**|1953×1024 = 1999872|

**29. 32-bit logical address, 4 KB pages, 512 MB RAM.** Entries = 2³²/2¹² = **2²⁰ = 1,048,576**. (The 512 MB of RAM is a distractor: a conventional page table has one entry per _virtual_ page. It would determine the number of frames, 2²⁹/2¹² = 2¹⁷, i.e. the size of an _inverted_ table.)

**30. One process tries to access another's memory.** Every address the process generates goes through the MMU. With base/limit, an out-of-range address → trap → the OS kills the process. With paging, the process's page table simply contains no mapping to the other process's frames (invalid bit → trap). The process can't change these mappings because the registers and tables are kernel-only. Without protection: corruption, crashes, stolen secrets, OS takeover.

**31. Mobile: static or dynamic linking?** **Dynamic** for system libraries. One copy in limited RAM, smaller app downloads and storage, and OS security fixes apply to all apps without each one updating. The small call-time overhead is negligible. (Apps often bundle their own private libraries statically for version stability, which is a sensible mix.)

**32. TLB hit ratio 90%.** a. Hit → 1 memory access; miss → page-table access + data access = 2 (more with multi-level tables). With m = 100 ns: EAT = 0.9×100 + 0.1×200 = 110 ns (a 10% slowdown). b. A larger TLB → higher hit ratio → EAT approaches m. But a bigger associative memory is costlier, uses more power, and can be slower per lookup, and there are diminishing returns once the working set fits.

**33. Very large virtual space + thousands of processes.** a. **Inverted** (with hashing + TLB). Its size is fixed by RAM regardless of thousands of processes. Per-process hashed tables would multiply with the number of processes. b. Inverted: minimal memory, but a search/hash lookup and hard sharing. Hashed: per-process memory overhead, chains on collisions, easy sharing.

**34. Many processes running the same application.** a. All their page tables map the code pages to the same frames: 1 copy instead of N. b. Shared code is marked read-only (a write → trap). Each process's data/stack pages are private frames that appear only in its own page table. Copy-on-write handles pages that start shared.

**35. Mobile avoids traditional swapping.** a. Flash wear-out (limited write cycles), small capacity, slow flash-to-CPU throughput, battery drain from I/O. b. iOS: apps voluntarily free memory, read-only pages are discarded and reloaded, and non-compliant apps are terminated. Android: kills low-importance apps after saving their state. Both use paging (of clean pages) and compressed memory.

**36. Paging + swapping.** a. When free frames run low, the OS chooses victim pages, writes them (if modified) to swap space, and marks them invalid. A later access → trap → the OS reads the page back into a free frame and updates the page table. b. Compared with pure swapping: far less I/O (only pages, not whole processes), and a process can run partly in memory. Compared with pure paging without swap: more processes fit, at the cost of occasional disk latency. Too much of it → thrashing.

**37. Inverted page table + TLB, step by step.**

1. The CPU issues ⟨pid, p, d⟩.
2. **TLB** lookup with (pid/ASID, p) → hit → frame i → physical = i|d. Done.
3. Miss → **hash(pid, p)** → index into the hash anchor table → candidate entries of the inverted table.
4. Compare the (pid, p) stored at each candidate entry. The match is at index **i**.
5. Physical address = **i | d**. Insert (p → i) into the TLB.
6. No match → trap (invalid access / page fault). Hardware is critical in: the TLB's parallel search, the MMU's bit slicing and concatenation, the hashing/table walk (in some CPUs), protection checks, and raising the trap.

---

# PART 4 — FINAL REVISION SHEET

**One-line definitions**

- Process = a program in execution with its PC, registers, stack, heap, data, and text.
- PCB = the kernel's record of everything needed to stop and resume a process.
- Context switch = saving one PCB and loading another; pure overhead.
- fork = copy, exec = replace, wait = block until a child exits.
- Zombie = dead child not yet waited on; orphan = living child whose parent died.
- IPC: shared memory (fast, kernel only at setup, programmer synchronizes) vs message passing (kernel every time, works across machines).
- Race condition = the result depends on the interleaving of concurrent accesses to shared data.
- MMU = hardware that converts logical → physical addresses on every access.
- Paging = fixed-size pages → frames; no external fragmentation, some internal.
- TLB = an associative cache of translations; EAT = αm + (1−α)2m.
- Inverted page table = one entry per frame, system-wide.

**Formulas**

|Quantity|Formula|
|---|---|
|Offset bits|n = log₂(page size)|
|Page-number bits|m − n|
|Page number / offset|p = ⌊L / P⌋, d = L mod P|
|Physical address|f × P + d|
|# pages for a process|⌈size / P⌉|
|Internal fragmentation|P − (size mod P) (if the remainder ≠ 0)|
|Page table entries|2^(m−n)|
|Page table size|entries × entry size|
|Inverted table entries|RAM / P|
|EAT (one level)|α·m + (1−α)·2m|
|EAT (k-level, miss)|α·m + (1−α)(k+1)m|
|Swap time|size / transfer rate (× 2 for out + in)|
|Context-switch overhead|s / (q + s)|
|Processes after n forks|2ⁿ|
|Usable slots in in/out circular buffer|SIZE − 1|

**Diagrams to reproduce in the exam:** process state diagram (§1.3), PCB fields (§1.4), context switch timeline (§1.6), queueing diagram (§1.5), shared memory vs message passing (§1.10), base/limit check (§2.1), relocation MMU (§2.3), paging hardware [p|d] → table → [f|d] (§2.7), paging with TLB (§2.8), two-level address split (§2.10), inverted page table (§2.10), swapping schematic (§2.11).

**Top exam traps**

1. Waiting → running is impossible (it goes via ready).
2. p (the pointer) is on the stack; *p's target is on the heap.
3. After fork, variables are copies; the parent never sees the child's changes.
4. Paging eliminates **external** fragmentation, not internal.
5. A TLB miss costs 2 memory accesses (more with multi-level tables), not 1.
6. A conventional page-table size depends on the **virtual** address space; an inverted table depends on **physical** RAM.
7. Dynamic loading needs no OS support; dynamic linking does.
8. Compaction requires execution-time binding.
9. The circular buffer holds only SIZE − 1 items.
10. Hardware page protection is page-granular, so an access past the end of the data but inside the last valid page is not caught.
11. An API is not a system call; a system call is a deliberate trap.
12. A context switch flushes the TLB unless entries carry ASIDs.

---

# Comprehensive Critical Thinking Question Bank (With Answers)

## 1. Fundamental Conceptual Questions

**Q1.1 Is a process the same as "a program in RAM"?** **A:** No. A program copied into RAM is still just bytes. A process also includes its **execution state**: PC, registers, stack contents, open files, scheduling state, and a PCB in the kernel. Reasoning: two processes running the _same_ program in RAM differ only in this state. _Components:_ loader, PCB, memory manager.

**Q1.2 Why does the PCB need a memory-management field when the MMU already does translation?** **A:** The MMU translates using **whatever is currently in its registers** (base/limit or PTBR). It has no idea which process is running. On every context switch, the OS must reload those registers **from the new process's PCB**. Without that field, the next process would run with the previous process's memory map, which means wrong data and broken protection. _Components:_ PCB, dispatcher, MMU.

**Q1.3 Why is the logical address space of every process allowed to start at 0?** **A:** Because the MMU translates each process's addresses separately (a different relocation register or page table per process). Logical 0 in process A and logical 0 in process B map to different frames. This makes programs relocatable and isolated.

## 2. Why and How Questions

**Q2.1 Why must address checking be in hardware, not done by the OS in software?** **A:** (1) Speed: a check on every load/store, billions per second, done in software would make each memory access many times slower. (2) Security: a software check runs in the same process, which could simply skip it. Hardware checks happen _outside_ the program's control and trap into the kernel. _Components:_ MMU, mode bit, trap handler.

**Q2.2 How does fork() give the child its own copy of memory without copying gigabytes?** **A:** **Copy-on-write.** fork copies only the page table. Both processes' entries point to the same frames, marked read-only. When either one writes, a protection trap occurs, and the kernel copies just that one page into a new frame, updates the writer's page table to read-write, and resumes it. Sequence: fork → shared read-only pages → write → trap → copy page → retry the instruction. _Components:_ fork syscall, page tables, protection bits, trap handler, free-frame list.

**Q2.3 Why does the bounded buffer avoid a race but the counter version doesn't?** **A:** In the first version, each shared variable has exactly one writer (`in`: producer, `out`: consumer). The counter version has a variable with **two writers**, and its read-modify-write takes 3 instructions, so an interleaving between them loses an update.

## 3. Component Interaction Questions

**Q3.1 You type `./a.out` in a shell. List every OS component involved until its first instruction runs.** **A:**

1. Keyboard **interrupt** → the terminal driver gives the characters to the shell.
2. The shell calls **fork()** (system call → trap → kernel): the **process manager** creates a PCB and pid, and the **memory manager** copies the page table (COW).
3. The child is put in the **ready queue**. The **CPU scheduler** eventually dispatches it (**context switch**).
4. The child calls **exec("a.out")**: the **file system** reads the executable header, and the **memory manager** builds a new address space (text/data/heap/stack) with a new page table. Pages may be loaded lazily; the **dynamic linker** stub sets up shared libraries.
5. The PCB gets a new PC = the program's entry point. Returning to **user mode** → the first instruction is fetched. The **MMU** translates its address (TLB miss → page-table walk).
6. The parent shell is in `wait()` in a wait queue.

**Q3.2 Which components participate when two processes communicate through POSIX shared memory, and which one is NOT involved in each read/write?** **A:** Setup: system calls `shm_open`, `ftruncate`, `mmap` → the kernel's memory manager creates the object and maps the **same frames** into **both page tables**. Each later access: the CPU + MMU/TLB only. **The kernel is not involved.** Synchronization (e.g. semaphores) is the processes' responsibility.

## 4. Process and Execution Tracing Questions

**Q4.1 How many processes does this create, and what is printed?**

```c
int main(){ int i;
  for(i=0;i<3;i++) fork();
  printf("x\n"); }
```

**A:** Each fork doubles the number of processes: 2³ = **8 processes**, printing "x" **8 times**. The order is unpredictable (it depends on the scheduler).

**Q4.2 Trace `in` and `out` for BUFFER_SIZE = 5: produce 4, consume 3, produce 3.** **A:** Start 0/0. After 4 produces: in = 4, out = 0 (full: (4+1)%5 = 0 = out). After 3 consumes: out = 3. Produce: in = 0 (wraps), then in = 1, then in = 2. Check: (2+1)%5 = 3 = out → full again. Final in = 2, out = 3, with 4 items stored.

**Q4.3 Translate logical address 9000 with 4 KB pages and the table 0→6, 1→2, 2→9.** **A:** p = ⌊9000/4096⌋ = 2, d = 9000 − 8192 = 808 → frame 9 → 9×4096 + 808 = 36864 + 808 = **37672**.

## 5. What-If and Hypothetical Scenarios

**Q5.1 What if the OS forgot to flush the TLB (no ASIDs) on a context switch?** **A:** The new process's addresses would hit the **old process's** translations. It would read and write the other process's frames, which completely breaks isolation (a security breach) and corrupts data. That is why the TLB is flushed, or entries are tagged with ASIDs.

**Q5.2 What if the timer interrupt didn't exist?** **A:** A process with an infinite loop would never give up the CPU. There would be no running → ready transitions, no time-sharing, and the OS itself would never get control back, so the system would freeze. The timer is what makes preemption possible.

**Q5.3 What if page size doubled from 4 KB to 8 KB?** **A:** The number of page-table entries is halved (a smaller table, better TLB reach: each entry covers more memory). Average internal fragmentation doubles (~½ page = 4 KB per region). Offset bits go from 12 to 13, page bits drop by 1.

**Q5.4 What if a parent creates 10,000 children that exit and it never calls wait()?** **A:** 10,000 **zombies**. Each one holds a process-table entry (pid + status). The table can fill up, and new process creation fails. Fix: the parent calls `wait` (or handles SIGCHLD), or if the parent is killed, init adopts and reaps them.

## 6. Comparison and Differentiation Questions

**Q6.1 Interrupt vs trap vs system call — which can happen in the middle of `counter++`?** **A:** All three can happen _between_ its three instructions: a timer interrupt (asynchronous), a page-fault trap on accessing `counter`, and a system call (not in `counter++` itself, but in surrounding code). The interrupt is what causes the race in §1.16: a context switch between the load and the store.

**Q6.2 Hierarchical vs inverted page table for a 64-bit server with 1,000 processes.** **A:** Hierarchical: 4+ levels → 4+ memory accesses per TLB miss, and tables multiplied by 1,000 processes. Inverted: one table sized to RAM, with hashed lookup. Inverted saves memory but makes sharing hard. Modern x86-64 still uses 4-level hierarchical tables plus big TLBs, while IBM POWER and SPARC use hashed/inverted variants. Both work; it is a trade-off.

**Q6.3 Load-time vs execution-time binding — which one allows compaction, and why?** **A:** Only execution-time binding. Compaction moves a running process. With load-time binding, absolute addresses are already baked into its code, so they would all be wrong after the move. With execution-time binding, the OS only updates the relocation register.

## 7. Algorithmic and Numerical Problems

**Q7.1 Holes: 300, 600, 350, 200, 750, 125 KB. Requests: 115, 500, 358, 200, 375. Apply first fit, best fit, and worst fit.** **A:** _First fit:_ 115→300 (185); 500→600 (100); 358→750 (392); 200→350 (150); 375→392 (17). ✅ All placed. _Best fit:_ 115→125 (10); 500→600 (100); 358→750 (392); 200→200 (0); 375→392 (17). ✅ All placed. _Worst fit:_ 115→750 (635); 500→635 (135); 358→600 (242); 200→350 (150); 375 → largest hole is 300 ❌ **fails**.

**Q7.2 m = 100 ns, two-level page table, hit ratio 98%. EAT?** **A:** Hit = 100 ns. Miss = outer + inner + data = 300 ns. EAT = 0.98×100 + 0.02×300 = 98 + 6 = **104 ns**.

**Q7.3 A 48-bit virtual address, 4 KB pages, 8-byte entries. Size of a single-level page table?** **A:** 2⁴⁸/2¹² = 2³⁶ entries × 8 B = 2³⁹ B = **512 GB** per process. This is impossible, which is exactly why multi-level, hashed, or inverted tables exist.

**Q7.4 A process of 10,500 bytes with 1 KB pages. Number of pages and internal fragmentation?** **A:** 10,500 = 10×1024 + 260 → **11 pages**. Waste = 1024 − 260 = **764 bytes**.

**Q7.5 A context switch of 2 μs; what time slice keeps overhead ≤ 1%?** **A:** s/(q+s) ≤ 0.01 → 2 ≤ 0.01(q+2) → q ≥ 198 μs. So the slice must be **≥ 198 μs**.

**Q7.6 Swap time: a 200 MB process, disk at 100 MB/s, swapped out, and a 150 MB process swapped in.** **A:** 2 s + 1.5 s = **3.5 s**. This is why standard swapping is unacceptable for context switches.

## 8. Integrated Questions Combining Multiple OS Topics

**Q8.1 Process P runs `x = a[5000];` (a is a global int array). Walk through everything from fetch to completion, assuming a TLB miss on the data and paging with a 2-level table.** **A:**

1. **Fetch:** the PC holds the logical address of the instruction → the MMU checks the TLB (assume a hit for code) → frame → the instruction is fetched (cache/RAM).
2. **Decode:** load from &a[5000] = a + 20000.
3. **MMU:** split into p1|p2|d → **TLB miss** → read the outer table (PTBR + p1) → the inner table frame → read the inner entry → frame f. Check the valid bit and the read permission. Insert into the TLB.
4. If the page is invalid → **trap** → kernel → kill (segfault). If the page was swapped out → page fault → the OS reads it from the backing store (P goes to **waiting**, another process is **context-switched** in; the disk interrupt later moves P back to **ready**).
5. The data at f|d is read into a register, then stored into x (on the stack, another translation).
6. If the timer fires midway, a context switch saves the registers in P's PCB, and the TLB is flushed or tagged. When P resumes, its first accesses will miss in the TLB. _Components:_ CPU, PC, MMU, TLB, PTBR, page tables, trap handler, scheduler, disk driver, PCB.

**Q8.2 Chrome opens a new tab. Connect processes, IPC, memory, and protection.** **A:** The browser process **forks/creates** a renderer process (a new PCB, a new page table → its own address space, so a bug in that site can't touch other tabs' memory). The renderer runs **sandboxed** (no direct disk/network access; those are system calls it isn't allowed to make). It talks to the browser process through **IPC** (message passing for control, shared memory for big bitmaps). Common code (libraries) is in **shared read-only pages**. If the renderer crashes, only its process terminates, and the browser can call `wait` on it and restart it.

**Q8.3 Why does a phone kill your background app while a laptop just slows down? Connect swapping, flash, process importance, and PCB/state saving.** **A:** The laptop **swaps/pages** to disk: it stays correct but slow (thrashing). The phone **doesn't swap** (flash wear, space, throughput, battery). It uses the **importance hierarchy** to terminate empty and background processes first. Android first saves the app state to flash so a relaunch can restore it. What survives is saved app state, not the process's memory or PCB.

## 9. Tricky University Exam Questions

**Q9.1 "Paging eliminates fragmentation." True or false?** **A:** **False.** It eliminates **external** fragmentation. Internal fragmentation remains in the last page of each region (average ½ page per region).

**Q9.2 "A program's logical addresses are always different from its physical addresses." True or false?** **A:** **False.** They are identical under compile-time and load-time binding. They differ only under execution-time binding.

**Q9.3 "With a TLB, every memory reference takes one memory access." True or false?** **A:** **False.** Only TLB _hits_ do. Misses need 2 or more (1 + the number of levels).

**Q9.4 "In the slide's base/limit example, address base + limit is legal." True or false?** **A:** **False.** The legal range is [base, base + limit). base + limit is the first **illegal** address (e.g. 420940 traps).

**Q9.5 "A system call is just a function call into the library."** **A:** **False.** A library function (an API, e.g. `printf`) may _wrap_ a system call (`write`). The system call itself is a trap that switches to kernel mode.

**Q9.6 "Dynamic loading requires a special OS mechanism."** **A:** **False.** It is done by program design. **Dynamic linking** is the one that needs the OS.

## 10. Challenging Questions That Require Independent Reasoning

**Q10.1 Design question: you are building an OS for an embedded device with no MMU (e.g. a microcontroller). What memory and process features can you NOT have, and what do you lose?** **A:** No execution-time binding → no paging, no relocation while running, no compaction (only static or load-time placement). No hardware protection → any task can corrupt any other or the OS, so isolation depends on trusting the code (or using an MPU, which offers range checks without translation). Fork with COW isn't possible (uClinux, for example, provides `vfork`). Benefit: deterministic timing and no TLB misses, which is why real-time systems sometimes accept these limits.

**Q10.2 A program has a TLB hit ratio of 99.9% but still runs slowly with the disk constantly busy. What's happening?** **A:** The TLB hit ratio only covers translation. The **pages themselves** are being evicted to the backing store and faulted back in (thrashing: the working set is bigger than the available frames). A page fault costs milliseconds (millions of times a memory access), so even a tiny fault rate dominates EAT. Fix: more RAM, fewer processes, or better locality.

**Q10.3 Can two processes have the same logical address mapped to the same physical frame? Can they have different logical addresses mapped to the same frame? When is each useful, and which page-table design struggles?** **A:** Both are possible with per-process page tables. Same logical → same frame: shared libraries mapped at identical addresses. Different logical → same frame: POSIX `mmap` shared memory placed anywhere. The **inverted page table** struggles, because each frame records only **one** (pid, page) owner, so only one mapping exists at a time. Other sharers take a fault and the mapping is swapped around.

**Q10.4 The RPC withdraw problem shows up even with "exactly once" semantics if the server crashes after withdrawing but before replying. Why, and what deeper mechanism is needed?** **A:** The server's record of handled request IDs is lost in the crash (if it was kept in memory), so a resent request looks new and executes again. You need the **ID log and the withdrawal committed together to stable storage** (atomic transactions/logging), so that after a restart the server still knows the request was done. This is beyond the OS IPC layer and requires durable storage.

**Q10.5 Predict: increasing the time slice from 10 ms to 1 s for an interactive desktop. What happens to overhead, throughput, and responsiveness?** **A:** Overhead (s/(q+s)) drops to almost zero, and throughput for CPU-bound jobs improves slightly. Responsiveness collapses: if 10 processes are ready, a keypress might wait up to ~9 s for its turn, so the system feels frozen. This shows that the time slice is a trade-off between overhead and response time.

---

_End of guide. Chapters not yet uploaded (e.g. Ch 4 Threads, Ch 5 CPU Scheduling, Ch 6–8 Synchronization/Deadlocks) can be added as new parts in the same format._