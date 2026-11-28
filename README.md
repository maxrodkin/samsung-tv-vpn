# Samsung TV VPN

**Как мы голосом, через ChatGPT и DeepSeek, установили VPN непосредственно на Samsung Tizen TV.**

Это журнал воспроизводимого эксперимента, а не универсальный установщик. В нём сохранены доступные запросы владельца, задания агенту, неудачные подходы и подтверждённый результат. Работа проводилась 26–28 ноября 2026 года.

![Архитектура](assets/architecture.png)

## Что получилось

- Samsung QE50Q60AAUXXH (Q60A, 2021), Tizen 6.0, ARMv7.
- Vetro 0.7.1 с Samsung Partner-подписью, root-агент с UID 0.
- TIZY Shard 0.4.4, Xray 26.10.31 на телевизоре.
- Xray 26.11.9 на EC2 t4g.micro в AWS us-east-1; VLESS / TCP / Reality / Vision.
- Внешний IPv4 телевизора совпал с Elastic IP EC2 в двух проверках; DNS и HTTPS работали.
- Владелец нашёл Grey’s Anatomy в Netflix. Отдельного подтверждения запуска серии в журнале нет: это не следует выдавать за проверку воспроизведения.
- Автоподключение VPN после полной перезагрузки телевизора не включали и не проверяли.

Raspberry Pi используется для настройки. Видеопоток идёт **телевизор ↔ AWS ↔ Netflix**, без Pi и AI в тракте передачи.

## С чего начать

1. [Пошаговое воспроизведение](docs/reproduce.ru.md).
2. [Запросы владельца](prompts/user-requests.ru.md) — доступные текстовые сообщения в порядке диалога.
3. [Полный набор пользовательских промптов основной Harness-сессии](prompts/harness-original.ru.md) — 17 сообщений из оригинального журнала, включая исходный установочный промпт.
4. [Подборка relay-промптов, отправленных DeepSeek](prompts/deepseek-relay.ru.md) — доступные точные тексты, с заменой адресов на плейсхолдеры.
5. [Уроки и ограничения](docs/lessons.ru.md).
6. [Архитектура и порты](docs/architecture.md).
7. [Происхождение и полнота архива](docs/provenance.md).
8. [Один промпт для повторения эксперимента](prompts/replay.ru.md) — новый редакционный текст, не историческая цитата.

**Оригинальный журнал Harness извлечён:** опубликованы все 17 фактических user-промптов основной VPN-сессии. Служебные сообщения исключены. Для ChatGPT сохранены доступные сообщения этой ветки; полного экспорта других веток нет. См. описание полноты и редакции. Инструмент экспорта — `tools/export_harness.py`.

## Плейсхолдеры

`<TV_IP>` — телевизор; `<PI_IP>` — Raspberry Pi; `<HOME_PUBLIC_IPV4>` — внешний IPv4 домашнего интернета; `<EC2_PUBLIC_IP>` — Elastic IP сервера. `127.0.0.1` сохранён: это важный loopback-адрес, а не персональный адрес.

В репозитории нет рабочих токенов, UUID клиента, приватных ключей, сертификатов, cookies, DUID, серийного номера, AWS account/instance ID и адресов домашней сети.

## Стоимость и география

На момент эксперимента t4g.micro стоил $0.0084/час в us-east-1, us-east-2 и us-west-2; t4g.nano — $0.0042/час. Выбран micro с 1 ГБ RAM. Пример для 730 часов: EC2 $6.13 + один публичный IPv4 $3.65 + 8 ГБ gp3 $0.64 = **около $10.42/месяц**, без трафика и налогов. Остановка EC2 оставляет расходы на EBS и Elastic IP, примерно $4.29/месяц. Тарифы нужно перепроверять.

Исходящий трафик может стоить больше EC2: первые 100 ГБ в месяц учитываются суммарно по аккаунту, далее типовой тариф для этого региона — $0.09/ГБ. Это не выделенные 100 ГБ только для VPN.

Американский сервер даёт IP США. Исходная идея Canal+ France требует отдельной проверки во Франции; такой сервер здесь не разворачивали. Каталоги и реакция стриминговых сервисов на VPN меняются; IP облачного провайдера может распознаваться как VPN.

## Upstream и ссылки

- [Vetro](https://github.com/andrearicci93/vetro), [инструкция установки](https://github.com/andrearicci93/vetro/blob/main/app/docs/INSTALLATION.md).
- [Vetro Shards](https://github.com/andrearicci93/vetro-plugins), [TIZY](https://github.com/mxbforge/tizy).
- [Apps2Samsung CLI](https://github.com/PatrickSt1991), [tizen-sdb](https://github.com/PatrickSt1991/tizen-sdb).
- [Samsung TV root research](https://github.com/chris-ritsen/samsung-tv-root).
- [Xray-core](https://github.com/XTLS/Xray-core), [конфигурация транспорта](https://xtls.github.io/en/config/transport.html).
- [AWS EC2 prices](https://aws.amazon.com/ec2/pricing/on-demand/), [IPv4 prices](https://aws.amazon.com/vpc/pricing/).
- [Netflix и VPN](https://help.netflix.com/en/node/114701).

Чужие программы и их лицензии не перепубликуются в этом репозитории. Root-совместимость зависит от модели и прошивки; успешный опыт на одном Q60A не гарантирует результат на другом.

## English summary

A redacted Russian-language field journal of an AI-assisted Samsung Tizen TV VPN installation: ChatGPT → SentinelX → Raspberry Pi / DeepSeek Harness → Vetro → TIZY / Xray → AWS EC2 in Virginia. Includes available user prompts and agent relay prompts, reproducibility notes, failed OAuth approaches and an architecture infographic. This is an incomplete historical archive, not an unattended rooting tool or a guarantee of streaming-service access.
