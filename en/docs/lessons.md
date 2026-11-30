# Failures, fixes and lessons

| Situation | What we learned |
|---|---|
| Searching for an app named “12345” | Enter the hidden sequence on the Apps screen, outside search |
| Considering WireGuard | No TUN support was found in this firmware; we chose TIZY/Xray TCP/DNS interception |
| Vetro installed but its service did not run | The actual signature and Samsung certificate level matter; installing a package does not prove the service works |
| Obtaining a Public certificate | A second sign-in and a Partner certificate were needed for the working result |
| Callback opened localhost on the iPhone | The callback landed on a different machine from the CLI |
| Replacing redirect_uri with a LAN IP | Samsung rejected the tested request; Nginx alone did not fix it |
| Copying callback URLs manually | Too awkward; replaced with remote Chromium on the Pi |
| Blank noVNC page | The listener root initially did not open the UI; added a redirect to vnc.html and checked JS/WSS |
| noVNC showed a Connect button | Connect to the remote screen first, then interact with Samsung's page |
| Vetro responded but agent=false | Change Host PC IP from the Pi address to 127.0.0.1 and fully reboot |
| The TV VPN launcher scrolls but the remote cannot select Vetro buttons | Use the standalone TIZY app, which supports arrows and OK |
| TIZY shows Waiting for root access | Restore the working Host PC IP, fully restart, then check that the local Vetro agent is connected |
| The standalone TIZY server list is empty | Import the existing profile into the standalone app's own store |
| Upload and Download are low while idle | These are live traffic rates. Measure throughput with fast.com on the TV |
| Xray installed on the TV | Without a server profile, a working tunnel was still unproven |
| EC2 existed but bootstrap failed | The x25519 parser missed a renamed output field; fixed it and rechecked |
| Stopping the server | Compute charges stop; EBS and Elastic IP charges continue |
| Netflix showed a regional title | Visibility does not prove playback or access to the entire catalog |
| fast.com showed Czechia | Check the IP and reconnect the client first; do not assume a reboot is required |
| ChatGPT sent a task and ended its turn | Harness does not automatically push replies here; actively wait with session/wait |

We measured success using the actual public IP, a running Xray process, redirection rules and HTTPS requests, rather than a green Connect button alone.
