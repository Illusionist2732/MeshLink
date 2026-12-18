# MeshLink
What is MeshLink, and why is it being made? 

This is an Open-source, flexible project designed to use teh already growing Meshtastic network to transport critical information while remaining simple and secure, when Internet connectiviy is poor or unavailable. 
While I could try and transport internet traffic over Meshtastic/ LoRA, this is designed to send only the most important information to help limit bandwith usage and keep speed high. 

# How does it work? 

The remote device, (client) will send a simple encrypted message over the Meshtastic network to a server (hub) node at a pre-setup location. This Hub, will then decrypt and parse the message for a unique machine ID, and if it matches a whitelist then provide the requested information back over another secure message. Essentially, using the current network and pre-existing tools to automate sending and recieving of information. 
The first implementation will just use the Meshtastic messaging system and the base, though future plans may change. 

# Goals.
- Secure end-to-end communication
- Reliable operation over low-bandwidth links
- Modular architecture
- Open protocol
- Lightweight clients
- Self-hosted infrastructure
- Open-source hardware compatibility
- Easily Adaptable

# Current Status. 
🚧 Early Development (V1)

The current focus is building a proof of concept.

Initial goals include:
- Secure messaging
- Device authentication
- Request/response architecture
- Weather queries
- Server status
- Ping testing

# Design Philosophy
MeshLink  follows a few core principles:
- Move information, not webpages.
- Computation belongs on trusted, selfhosted servers.
- Every transmitted byte should have value.
- Clients should remain lightweight.
- Security and Optimization are equal. 

# Roadmap
Version 1
- Plain-text encrypted commands
- Meshtastic transport
- Home server daemon
- Weather
- Ping
- Status
    
    Future Versions

- Binary protocol
- Radar support
- AI summaries
- Modular hardware
- Additional transports
- Open hardware expansion modules

# License
This project is licensed under the Apache License 2.0.

# Contributing
Contributions are welcome.

As the project matures, contribution guidelines and development documentation will be added. This is my first foray into the world of coding, and is being done out of interest and necessity. As someone who does periodic simple storm chasing and enjoys campping and the wilderness, I often find myself with spotty cell serivice and wanting to be able to contact and pull information from my servers at home. That's where this will come in, and hopefully solve the issue. 