# Sources, editing and translation

## Original Harness VPN session

The Russian `ru/prompts/harness-original.ru.md` and `.json` contain all 17 messages with `source.kind=user` found in the available JSONL log of the main VPN session. The snapshot ends with the task to connect the AWS profile. It includes the initial detailed installation prompt, direct questions from the owner in Harness, continue/pause instructions and ChatGPT relay prompts.

The log contained 34 `user/message` events. The other 17 were injected runtime context, time context, a skill catalog, a background-tool notification and an approval-policy change. They were excluded by source type instead of being mistaken for user prompts. Assistant reasoning, tool calls/results and authorization data were not exported.

## The owner's ChatGPT requests

The Russian `ru/prompts/user-requests.ru.md` and `.json` preserve the available text messages from this thread in order. System instructions, environment blocks, memory and screen photos that might reveal personal information were excluded from the prompt archive. There is no full machine-readable export of the ChatGPT conversation; completeness across inaccessible earlier or separate threads is not claimed.

The Russian `ru/prompts/deepseek-relay.ru.md` and `.json` are a previously prepared thematic selection of nine relay prompts, overlapping the original Harness log. The primary source is now `harness-original`.

## Publication edits

Real network addresses, resource IDs, UUIDs and private paths were replaced with placeholders. At the owner's request, the Pi's personal nickname was replaced with Raspberry Pi in quotations and the infographic. The Russian text is therefore verbatim subject to the stated edits, not a byte-for-byte copy of the original logs.

The README, guides, consolidated replay prompt, infographic and export tool are editorial material. Version numbers describe the November 26–28, 2026 experiment. Secrets, DUID, serial numbers and certificates are excluded. The exporter was checked against the observed `user/message.data` schema and a synthetic fixture that excludes runtime context.

## Result photos

On November 28, the owner supplied a Netflix “Grand Theft Auto VI: An Extended Look” screen with Russian subtitles, a frame of playback, a fast.com test photo and a TIZY dashboard screenshot. They are stored in `images/photos/` and included in the README with the owner's permission. Opaque overlays cover IP addresses in the technical images. Measurements and interface state are unchanged; EXIF metadata was omitted. No generative redrawing was used. Of two similar playback photographs, one was selected.

The photographs document the displayed interface and a frame of playback. They do not establish US exclusivity, a live-broadcast format, long-term stability or sustained throughput.

## English editions

Documents under `en/` and the root `README.md` are English translations of the Russian documentation, with links adapted for the language layout. English prompt texts are translations, not prompts originally sent in English. IDs, event sequence numbers, timestamps, order, placeholders, version numbers and command syntax are retained. For original wording and conversational mistakes, consult the Russian source linked from each prompt collection.

`en/images/architecture.png` is rendered with English labels. Photographs remain shared, including any Russian subtitles visible on the TV. Reusable scripts in `tools/` serve both language editions.
