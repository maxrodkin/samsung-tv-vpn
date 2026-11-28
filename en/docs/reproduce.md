# Reproducing the experiment

This is a route through verified stages, not a universal command sequence for every firmware. Follow the upstream Vetro instructions for the root operations applicable to your model.

## 1. Prepare a local agent

Use Raspberry Pi 4 on the TV's network. Install Harness with a working DeepSeek API connection and an authorized remote-management channel; we used SentinelX. Keep one persistent session. Do not put API credentials or cookies in commands displayed in chat.

Our Harness web service listened on `<PI_IP>:8080`. The relay sent messages to the existing VPN session. It does not automatically push into ChatGPT: ChatGPT can relay a reply while actively checking `session/wait`; no background forwarding continues after its turn ends.

## 2. Check the TV and Developer Mode

Tested model: 2021 Q60A, Tizen 6.0, ARMv7. Record the actual firmware and check upstream compatibility. The initial photograph showed software version 2301.1.

On the remote, open **Home → Apps**, then send **1, 2, 3, 4, 5** in order outside app search. This is a hidden sequence, not an app name. In Developer Mode, select **On**, initially set Host PC IP to `<PI_IP>`, confirm and fully reboot the TV. Check SDB port 26101.

## 3. Obtain a Samsung signature

We used Apps2Samsung CLI 3.3.1 on Linux ARM64. Samsung sign-in is needed to issue a certificate bound to the TV's DUID. In our installation, a Public signature did not provide the required working service; Vetro ultimately ran with a Partner certificate. Verify the actual level from the CLI result rather than promising it for every account.

### Why the iPhone flow got stuck

The Samsung OAuth client returned to `http://localhost:4794/signin/callback`. On an iPhone, localhost means the phone itself. Samsung rejected replacing the callback with the Pi's LAN IP in the tested request. Installing Nginx alone was not enough.

### The working solution

Run Chromium on the Pi and show its screen through noVNC. Sign-in and callback then occur on the same machine. Nginx served as an HTTPS/WSS front end for the remote screen, not a proxy handling Samsung passwords. Use a trusted HTTPS certificate. The experiment used a self-signed certificate whose browser warning the owner handled manually.

Open `https://<PI_IP>:8443/` on the phone. The root should redirect to `/vnc.html?autoconnect=true&resize=scale`. Press Connect if needed. When the agent opens Samsung's official HTTPS sign-in page, the owner enters the password and 2FA themselves. **Signed in. Close this tab and return to the terminal** confirms the browser step; check the token exchange and certificate issuance in the CLI as well.

We needed two sign-ins: first Public, then Partner. Do not start a short-lived sign-in session before the owner is ready. After certificate issuance, close temporary Chromium, VNC/noVNC, the debug port and the Nginx listener.

## 4. Install Vetro and connect the root agent

Install and launch signed Vetro 0.7.1. Confirm that `http://<TV_IP>:8099/status` responds. In Developer Mode, change Host PC IP to **127.0.0.1**, leave Developer Mode enabled and fully reboot. Wait for the service to start.

Verify `mode=tv-integration`, `agent.connected=true`, `agent.uid=0` and `rooting.phase=connected`. External SDB from the Pi closed after this in our setup. Management continued through Vetro's API.

## 5. Install TIZY Shard

Install TIZY 0.4.4 from Vetro's Shards catalog, enable it and refresh its runtime. Our preflight downloaded **Xray 26.10.31 linux/arm**, with `ready=true`. The TV had net_cls and iptables but no TUN. This led us to TCP/DNS interception instead of WireGuard.

API flow verified for that version:

1. `POST /plugins/tizy/session` returns a `path` ending in `/api/ui`.
2. Remove `/ui` to get the temporary session base. Do not publish its token.
3. `POST <base>/import` with JSON `{"text":"<VLESS_URI>"}`.
4. Select the returned ID: `POST <base>/select`, JSON `{"id":"<PROFILE_ID>"}`.
5. `POST <base>/connect`, JSON `{}`.
6. `GET <base>/state`: inspect `phase`, `ready`, `coreVersion` and `error`.

Check paths and schemas against your installed version. Through the UI: **Vetro → Shards → TIZY → Add → select the profile → Connect**.

## 6. Launch the server

We chose **us-east-1**, On-Demand **t4g.micro**, Amazon Linux 2023 ARM64, an encrypted 8 GB gp3 disk, an Elastic IP and required IMDSv2. CPU credits were set to Standard to avoid surplus-credit charges; sustained high utilization may reduce speed once credits are exhausted.

Security Group: inbound **TCP 443 only from `<HOME_PUBLIC_IPV4>/32`**, no inbound SSH. We used an IAM role with AmazonSSMManagedInstanceCore and Systems Manager. This is an Xray proxy, not an EC2 NAT router; a separate NAT Gateway is unnecessary.

We downloaded Xray 26.11.9 ARM64 from its official GitHub release and verified SHA256. The server generated its UUID and X25519 key pair locally, restricted configuration access and ran Xray under systemd with restricted privileges and `CAP_NET_BIND_SERVICE`. Never commit the private key.

Relevant settings: VLESS inbound, decryption none, TCP, Reality and Vision flow; Reality target `www.microsoft.com:443`, serverNames `["www.microsoft.com"]`, locally generated privateKey and shortIds. Recheck the target's TLS compatibility. This was the experiment's historical choice, not a permanent recommendation to use that domain. Proxy routing blocked private IP destinations, including metadata.

Client template, containing no working credentials:

```text
vless://<CLIENT_UUID>@<EC2_PUBLIC_IP>:443?encryption=none&flow=xtls-rprx-vision&security=reality&sni=www.microsoft.com&fp=chrome&pbk=<REALITY_PUBLIC_KEY>&sid=<SHORT_ID>&type=tcp#US-Virginia
```

Two bootstrap issues mattered: a newer CLI renamed the public-key output field, so parsing needed to handle `Password (PublicKey)`; Xray's geoip/geosite files also needed the correct `XRAY_LOCATION_ASSET` path. We checked the fix with `xray run -test`, systemd status and the port 443 listener.

## 7. Verify the result

- TCP 443 is reachable from home. Do not open the Security Group to the entire internet just to test.
- TIZY reports `phase=connected`, `ready=true`, and Xray is actually running.
- From the TV itself, query `https://api.ipify.org` and `https://ifconfig.me`. Both should return `<EC2_PUBLIC_IP>`.
- HTTPS tests: gstatic generate_204 returned 204; example.com and google.com returned 200.
- Inspect DNS redirection from 53 to 20053, TCP redirection to 20081, LAN exceptions, direct-IPv6 blocking and growing traffic counters.
- In the TV browser, open fast.com → Show more info → Client. Compare the **IP**, not only the country label. A phone without its own VPN does not test the TV's connection.
- Fully restart Netflix and check both visibility and **playback** of a regional title. The initial log confirms Grey's Anatomy visibility, not playback of an episode. Later, the owner supplied photos of “GTA VI: An Extended Look” with Russian subtitles and a frame of playback; they appear in the [README](../../README.md) alongside fast.com and TIZY screenshots.

## 8. Operate it and control costs

Disconnect in TIZY stops the client, **not EC2**. Stop the instance separately after watching. Elastic IP and EBS remain billable. Eliminating recurring resource costs requires deleting the chargeable resources; we kept them for quick restart.

After starting EC2, check `running`, `systemctl is-active xray` and the port 443 listener. Update the Security Group /32 if the home's public IP changes. Rebooting the TV is not the first troubleshooting step: automatic client reconnection is disabled in this setup.
