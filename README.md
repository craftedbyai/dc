## Title: Group Communication

## Aim: To implement group communication using Python using socket programming.

## Theory:

### Group Communication

Group Communication is a communication mechanism used in distributed systems where a message sent by one process is delivered to multiple processes that belong to the same group. Instead of sending individual messages to each process separately, a single message can be transmitted and automatically delivered to all members of the group.

Group communication is commonly used in distributed applications such as collaborative systems, online chat applications, distributed databases, multiplayer games, and cluster computing. It allows multiple processes or clients to stay synchronized by sharing information efficiently.

Group Communication can be defined as:

“A communication model in which a single message transmitted by one process is received by all the processes that are members of the group.”

It is an extension of point-to-point communication. In point-to-point communication, a message is exchanged between exactly two processes (one sender and one receiver). However, in group communication, a message sent by one process is delivered to multiple receivers simultaneously.

Group communication systems help ensure efficient communication, scalability, and coordination among distributed processes.

### Components of Group Communication System

A typical group communication system consists of the following components:

1. Server

The server acts as a central coordinator that manages all the clients connected to the system. The server itself does not create messages but only manages communication between the clients.

The main responsibilities of the server include:

Listening for incoming client connections on a specific port.
Maintaining a list of all active clients connected to the server.
Receiving messages from one client and broadcasting them to all other connected clients.
Handling multiple client connections simultaneously using multithreading.
Managing client join and leave operations.

When a client sends a message to the server, the server receives it and forwards the same message to every client in the group.

2. Master (Sender)

The master acts as the main sender in the communication system. It is responsible for broadcasting messages to the entire group.

The functions of the master client are:

Connecting to the server.
Registering with a unique name (usually starting with master).
Accepting input messages from the user through the keyboard.
Sending the message to the server.
Receiving broadcast messages from the server and displaying them.

The master is the active participant in communication since it sends messages to other clients.

3. Slave (Receiver)

The slave is a client that only receives messages from the server. It acts as a passive participant in the communication system.

The responsibilities of a slave client are:

Connecting to the server.
Registering with a name such as slave1, slave2, etc.
Continuously listening for messages broadcast by the server.
Displaying received messages on the screen.
Not sending any messages to the group.

Thus, the slave acts as a read-only client in the communication group.

Working of the System

The group communication system works in the following sequence:

The server program is started first. It opens a socket and waits for client connections.
Multiple clients connect to the server using socket communication.
Each client sends its name to the server when it joins.
The server stores all connected clients in a list.
When the master sends a message, it is sent to the server.
The server receives the message and broadcasts it to all connected clients.
All slave clients receive and display the message.

To handle multiple clients simultaneously, the server uses multithreading, where each client connection is handled by a separate thread.

### Advantages of Group Communication

Efficient message delivery to multiple clients.
Reduces communication overhead compared to sending individual messages.
Enables coordination between distributed processes.
Useful for chat systems, distributed computing, and collaborative applications.
Scalable for multiple clients.

### Applications of Group Communication

Chat applications
Distributed systems
Online collaboration tools
Multiplayer gaming systems
Distributed databases
Cluster computing
