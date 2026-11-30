# Architecture

## Control path

The owner talks to ChatGPT by voice or text. Through SentinelX, ChatGPT runs scripts on Raspberry Pi. DeepSeek Harness runs on the Pi, calls the cloud DeepSeek API, executes tools and preserves the session. The relay used its HTTP API methods `session/prompt`, `session/state` and `session/wait`.

Harness manages the TV through Vetro's API. Initial installation used SDB from the Pi. After installing Vetro and changing Host PC IP to `127.0.0.1`, root access runs locally on the TV. External SDB access closed in our setup; this is an observation about the tested configuration.

## Control with the TV remote

The daily control path is **remote → TIZY → local Vetro agent → Xray on the TV**. We used the Pi to install the TIZY WGT and transfer the profile. The standalone app and Vetro Shard have separate profile stores. EC2 start and stop remain separate operations. [Installation and setup](reproduce.md#9-install-the-standalone-tizy-tile)

## Traffic path

Netflix on TV → TIZY TCP/DNS rules → Xray on TV → VLESS / Reality / Vision over TCP 443 → Xray on EC2 → internet. The returning video stream follows the reverse path. The Pi is not a video router.

| Component | Port / interface | Purpose |
|---|---|---|
| DeepSeek Harness on Pi | HTTP 8080 | Sessions and relay API; authorization required |
| Vetro on TV | HTTP 8099 | LAN dashboard and management |
| SDB on TV | TCP 26101 | Installation, then local root connection |
| TIZY Shard on TV | 20081 | Local TCP interception |
| TIZY Shard on TV | 20053 | Local DNS resolver; port 53 is redirected here |
| Xray on EC2 | TCP 443 | Encrypted client connection |
| AWS Systems Manager | Outbound HTTPS | EC2 management without inbound SSH |
| Temporary noVNC | HTTPS/WSS 8443 | Manual Samsung sign-in; closed afterward |
| Local noVNC / VNC / Chromium | 6080 / 5900 / 9222 | Temporary supporting services; closed afterward |
| Samsung OAuth callback | localhost:4794 | Temporary callback to the CLI on the Pi |

Vetro uses plain HTTP: do not expose it to the internet. The EC2 Security Group allows TCP 443 only from `<HOME_PUBLIC_IPV4>/32`. Reality private keys stay on the server. The client profile containing the UUID is stored outside this repository.

## What remains unproven

Automatic reconnection after a full power cycle, sustained streaming throughput and the behavior of every app. In this configuration, TIZY intercepts TCP/DNS without TUN; arbitrary UDP/QUIC support must not be assumed. Direct IPv6 was blocked in the tested connection.
