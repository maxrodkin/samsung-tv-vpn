# Consolidated starter prompt

This is an English translation of the new editorial prompt in the [Russian edition](../../ru/prompts/replay.ru.md), not a historical quotation.

```text
Help me reproduce the Samsung TV VPN Lab experiment on my own television. Do not assume my model and firmware are compatible: identify them first and check the current Vetro, TIZY and Apps2Samsung documentation.

Goal: a VPN running directly on Tizen TV, managed through Raspberry Pi and a persistent agent session. The Pi handles management, not video routing. Known values: TV_IP=<TV_IP>, PI_IP=<PI_IP>, HOME_PUBLIC_IPV4=<HOME_PUBLIC_IPV4>. Use one persistent session and report brief, verified results.

Start with diagnostics only: OS/architecture, Developer Mode, SDB, root compatibility, TUN, iptables/net_cls. Do not update firmware, factory-reset the TV or remove user apps. Obtain the required signature through supported Samsung mechanisms. The owner enters the password and 2FA.

If OAuth requires localhost:4794, open Samsung's official sign-in in a browser on the same machine as the CLI, and give the owner a secure remote screen. Do not promise that replacing redirect_uri or using a reverse proxy will work. Prepare the screen first, then start the short-lived sign-in. After obtaining the certificate, close the temporary remote browser and all its listener/debug ports.

After installing Vetro, check status. If upstream requires Host PC IP=127.0.0.1, give the owner exact remote-control instructions and wait for a reboot. Confirm UID 0 and agent.connected, then install TIZY and check the runtime. Do not treat installation or Connected as proof of a working tunnel.

Choose a small Xray server and show the instance, IPv4, disk and traffic costs. Do not create paid resources without my permission. Once authorized, use a minimal compatible EC2 instance, encrypted gp3, IMDSv2 and SSM; restrict the VPN port to the home's public IPv4/32. Generate secrets locally on the server; do not print or commit them.

Import a compatible VLESS Reality TCP Vision profile into TIZY. From the TV itself, check the public IP with two services, DNS, HTTPS, interception rules, LAN exclusions and the absence of IPv6/UDP bypass. If unsuccessful, restore normal connectivity and report the real error. Distinguish verified playback, title visibility and unproven catalog assumptions.

Document exact user requests and relay prompts, versions, failures and fixes. Do not publish reasoning, raw tool logs, passwords, API keys, cookies, certificates, DUID, serial numbers, home addresses or actual VPN credentials. Use placeholders in public documentation. Finish with Connect/Disconnect instructions and separate EC2 stop/start instructions explaining ongoing costs.
```
