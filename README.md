# GTA VI on Netflix from Czechia: an evening of vibe coding with ChatGPT and DeepSeek

[Русская версия](README_ru.md) · [English documentation](en/README.md)

**Outside the window: Czechia. On my Samsung: GTA VI on Netflix, through our own server in the United States. It started with an ordinary request to ChatGPT.**

![GTA VI: An Extended Look on our Samsung, with Russian subtitles selected](images/photos/netflix-gta-vi-title.jpg)

*The result on our living-room TV: “Grand Theft Auto VI: An Extended Look,” 26 minutes, with Russian subtitles available.*

We wanted to watch US Netflix from Czechia, directly on the TV, without a laptop connected over HDMI or an extra streaming box.

We decided to spend an evening vibe coding a system we could control by voice through **ChatGPT in Work Mode**. I described what I wanted, ChatGPT relayed tasks to DeepSeek, and DeepSeek worked with the TV through Raspberry Pi. Along the way we got root access, a remote browser for Samsung sign-in, and our own VPN server on AWS.

This repository preserves the story, prompts and reproduction notes for anyone who wants to follow the same path.

## The interesting part: how we asked for things

**[Read the 45 original user requests, translated into English](en/prompts/user-requests.md).** They are probably the clearest picture of what this experiment felt like. The [Russian source](ru/prompts/user-requests.ru.md) preserves the original conversational wording, subject to the documented redactions.

Most requests were ordinary, everyday requests:

> Go on, find a VPN client we can install on this TV.

> Rebooted it. Check.

> The page opened. It says Remote Browser is ready.

> Turn on the VPN server.

> I turned on the VPN, but the location is Czechia. Do I need to reboot the TV or something?

You do not need to invent an elaborate prompt, write a formal specification, or understand Tizen certificates and Xray protocols before starting this conversation. You can explain what you want, describe what is on the screen, and ask the agent to fix an inconvenience. That is how we communicated, often by voice from a phone.

Some requests were technical suggestions, such as using Nginx or restricting EC2 access. Much of the conversation, though, consisted of questions, requests and short confirmations. The agents turned those into checks, commands and configuration changes.

**Getting started was simple: use your own words and proceed one step at a time.** The installation still required investigation and several fixes. The detailed [DeepSeek task prompts](en/prompts/harness-original.md) are preserved too, so you can compare an everyday request with the technical work it led to.

![Architecture of the TV VPN and its AI-assisted management](en/images/architecture.png)

## “Put a VPN on the TV”

The TV is a 2021 Samsung Q60A running Tizen 6.0, so the usual “download an Android app” approach does not apply.

The first request was straightforward: find a client, check compatibility, and install it on the TV itself. That led to checking the processor architecture, firmware, Developer Mode and available networking features.

We first had to learn the hidden Developer Mode menu. Enter **12345** on the Apps screen. We initially tried searching for an app with that name and, unsurprisingly, found nothing.

We connected over SDB and inspected the system. Our configuration lacked the TUN interface required by the proposed WireGuard setup. Another route was available: **Vetro + TIZY + Xray**, using TCP and DNS redirection.

## Who delegated what

My main interface was **ChatGPT in Work Mode**. I could speak, read the replies and clarify things without constantly switching to a terminal.

Through the **SentinelX** plugin, ChatGPT ran commands on **Raspberry Pi**. **DeepSeek Harness** ran there: it maintained the session, called the DeepSeek model and executed installation and diagnostic tools.

The control chain was:

**Me → ChatGPT Work Mode → SentinelX → Raspberry Pi / DeepSeek Harness → TV.**

When a remote-control action or account sign-in was needed, the agent explained the step, we performed it, and reported back. Investigation, installation and checks used the same chain.

ChatGPT provisioned the AWS server separately through the AWS plugin.

## The evening's main quest: localhost

Samsung Account sign-in for the installation certificate turned out to be the most awkward part.

Samsung redirected the browser to `localhost:4794`. The browser was on an iPhone; the program waiting for the callback was on Raspberry Pi. The phone dutifully tried to contact itself.

We first tried manually editing the address and transferring the callback URL. It soon became clear that this was a poor interface for a person using a phone.

I suggested an Nginx reverse proxy. DeepSeek tested the idea: simply substituting the callback address did not pass Samsung's checks. We found a working approach: **run the browser on Raspberry Pi** and expose its screen to the phone using **noVNC**.

Nginx provided HTTPS and WebSocket access to that remote screen. We signed in on Samsung's official page inside the remote browser, and the callback returned to the same Raspberry Pi. No manual address editing was needed.

We also had to fix the noVNC entry page: the short URL initially did not open the correct interface. After the fix, we finally saw **Remote browser is ready**, followed by **Signed in**.

## Root, Vetro and the VPN client

A working Vetro installation required a **Samsung Partner** certificate. We obtained it, signed the application and installed it on the TV.

Next, we changed Host PC IP in Developer Mode to **127.0.0.1** and fully rebooted the TV. Vetro then connected its local root agent. The status confirmed **UID 0** and a connected agent.

We installed **TIZY** through Vetro. TIZY downloaded Xray for the TV's ARM processor.

The TV now had its own VPN client and a management dashboard accessible from a phone on the home network.

## A server in the United States

We launched a small EC2 instance in **Virginia, us-east-1**:

- **t4g.micro**: 2 vCPUs, 1 GB RAM;
- an encrypted **8 GB gp3** disk;
- a static public IP;
- **Xray**, using **VLESS / TCP / Reality / Vision**;
- inbound TCP 443 allowed only from our home's public IPv4 address;
- management through AWS Systems Manager, with no inbound SSH access.

We imported the profile into TIZY. Two services queried from the TV returned our US server's public IP. We checked DNS, HTTPS and the redirection rules.

Raspberry Pi does not carry the video stream: **TV ↔ AWS ↔ Netflix** is the data path. The AI agents and Raspberry Pi handle management.

## New on the TV: a TIZY tile you can use with the remote

We installed the standalone **TIZY 0.14.4** app on the Samsung Q60A and copied the existing **US-Virginia** profile from the Vetro Shard. Now you can open **TIZY** from the Samsung Home bar, select **US-Virginia** under **Servers**, and press **OK** on the round power button on TIZY's **Home** screen to connect or disconnect. We confirmed the new app showed **Connected** with the existing profile.

The app uses Vetro on the TV itself. We used Raspberry Pi for installation and profile transfer. Day-to-day control uses the TV remote, and the AWS server still starts and stops separately. Once the TIZY tile is set up, the earlier **TV VPN** launcher can be removed. Keep **Vetro** installed. [Setup and migration instructions](en/docs/reproduce.md#9-install-the-standalone-tizy-tile)

## The result

The TV acquired a US public IP. **Grey's Anatomy**, our chosen comparison between the US and Czech catalogs, appeared in Netflix.

The tunnel, DNS and HTTPS were verified technically. Later, the owner supplied photos showing the “GTA VI: An Extended Look” subtitle selection screen and a frame of playback on the TV.

![A frame of GTA VI playing on the TV with Russian subtitles](images/photos/netflix-gta-vi-playing.jpg)

*Playback on the Samsung, with Russian subtitles visible. A title photograph alone does not establish that it is exclusive to the United States.*

### Checking location and speed on the TV

![fast.com on the Samsung: Client Arlington, US, showing 200 Mbps](images/photos/fast-us-speed-redacted.jpg)

*fast.com in the TV browser: Client — **Arlington, US**. At the time of the photograph, the test showed **200 Mbps** download, **53 Mbps** upload, **114 ms** unloaded latency and **189 ms** loaded latency. These are readings from one test run, not a guarantee of sustained speed.*

### What the TIZY connection looks like

<p align="center">
  <img src="images/photos/tizy-connected-redacted.png" alt="TIZY inside Vetro: Connected to US-Virginia using VLESS TCP Reality" width="420">
</p>

*Vetro on the phone: TIZY is connected to **US-Virginia**, using **VLESS · TCP · REALITY**, with a displayed Ping of **115 ms**. IP addresses are covered in the technical images; measurements are unchanged.*

The original phone-based controls are still available through Vetro:

**Vetro → Shards → TIZY → Connect / Disconnect.**

### Voice-controlled server start/stop: no need to pay for EC2 around the clock

Before watching, ask ChatGPT in Work Mode:

> Turn on the VPN for the TV.

After watching:

> Turn off the VPN for the TV.

These requests mean starting or stopping **the EC2 server itself**. We tested EC2 start/stop through ChatGPT. There is no need to open the AWS Console each time. TIZY's Connect / Disconnect switch controls the TV client; it does not stop EC2 by itself.

**$10.42 per month assumes 730 hours of continuous operation. It is not a mandatory monthly cost for this setup.** Turn the server on only when watching and pay for the EC2 hours actually used.

At the rates recorded during our experiment:

| EC2 usage | Compute | IP + disk | Monthly total* |
|---|---:|---:|---:|
| Stopped all month | $0 | ≈ $4.29 | **≈ $4.29** |
| 60 hours — roughly 2 hours a day | ≈ $0.50 | ≈ $4.29 | **≈ $4.79** |
| 120 hours — roughly 4 hours a day | ≈ $1.01 | ≈ $4.29 | **≈ $5.30** |
| 730 hours — around the clock | ≈ $6.13 | ≈ $4.29 | **≈ $10.42** |

*Excludes traffic and taxes. EC2 t4g.micro was $0.0084/hour. The static IP and 8 GB disk remain allocated and billable while EC2 is stopped. Outbound video traffic is charged separately. Fixed costs use a standard 730-hour estimate.*

Voice control makes it practical to use the server on demand and stop it between viewing sessions.

## Reproduce the experiment

We used existing open-source projects: [Vetro](https://github.com/andrearicci93/vetro), [TIZY](https://github.com/mxbforge/tizy), [tizen-sdb](https://github.com/PatrickSt1991/tizen-sdb), [Samsung TV root research](https://github.com/chris-ritsen/samsung-tv-root) and [Xray-core](https://github.com/XTLS/Xray-core). Thanks to their authors: these are the components the agents assembled into a working system.

The repository contains:

- [Step-by-step reproduction guide](en/docs/reproduce.md).
- [45 user requests from this ChatGPT thread](en/prompts/user-requests.md), translated into English.
- [17 original-session DeepSeek Harness prompts](en/prompts/harness-original.md), translated, including the initial detailed task.
- [A thematic selection of relay prompts](en/prompts/deepseek-relay.md), overlapping the original-session archive.
- [Failures and fixes](en/docs/lessons.md).
- [Architecture and ports](en/docs/architecture.md).
- [A consolidated starter prompt](en/prompts/replay.md) for a new experiment.
- [Sources, archive completeness and redactions](en/docs/provenance.md).

Personal network addresses, tokens, keys and device identifiers have been replaced with placeholders. The guide records the tested versions and limitations. Root compatibility depends on the TV model and firmware; Netflix catalogs and its treatment of cloud VPN addresses can change too.

The original experiment took place on November 26–28, 2026. We added the standalone TIZY tile on November 30. We assembled the main working system in an evening; the archive also includes preparatory attempts and next-day checks. English prompt texts are translations; the Russian sources remain in [`ru/`](ru/).
