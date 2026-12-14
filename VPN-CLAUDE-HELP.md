# VPN на Samsung: управление серверами через Claude Code

На телевизоре откройте **VPN → Серверы** и выберите нужный профиль. После запуска EC2 нажмите кнопку питания в приложении VPN. По окончании отключите клиент на телевизоре и остановите EC2.

| Профиль на ТВ | Регион AWS | Тег EC2 `Name` |
|---|---|---|
| France-Paris | `eu-west-3` (Париж) | `samsung-tv-vpn-fr` |
| US-Virginia | `us-east-1` (Северная Вирджиния) | `samsung-tv-vpn-us` |

## Открыть промпт

[Открыть промпт в Claude](https://claude.ai/new?q=%D0%9F%D0%BE%D0%BC%D0%BE%D0%B3%D0%B8%20%D1%83%D0%BF%D1%80%D0%B0%D0%B2%D0%BB%D1%8F%D1%82%D1%8C%20%D0%B4%D0%B2%D1%83%D0%BC%D1%8F%20%D0%BC%D0%BE%D0%B8%D0%BC%D0%B8%20VPN-%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D0%B0%D0%BC%D0%B8%20%D0%B2%20AWS%20%D1%87%D0%B5%D1%80%D0%B5%D0%B7%20%D0%BE%D1%84%D0%B8%D1%86%D0%B8%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20AWS%20MCP%20Server.%20%D0%95%D1%81%D0%BB%D0%B8%20aws-mcp%20%D0%B5%D1%89%D1%91%20%D0%BD%D0%B5%20%D0%B4%D0%BE%D1%81%D1%82%D1%83%D0%BF%D0%B5%D0%BD%2C%20%D0%BE%D0%B1%D1%8A%D1%8F%D1%81%D0%BD%D0%B8%2C%20%D0%BA%D0%B0%D0%BA%20%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B8%D1%82%D1%8C%20%D0%BB%D0%BE%D0%BA%D0%B0%D0%BB%D1%8C%D0%BD%D1%8B%D0%B9%20Claude%20Code%20%D0%BF%D0%BE%20%D0%B8%D0%BD%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%86%D0%B8%D0%B8%20https%3A%2F%2Fgithub.com%2Fmaxrodkin%2Fsamsung-tv-vpn%2Fblob%2Fmain%2FVPN-CLAUDE-HELP.md%2C%20%D0%B8%20%D0%B4%D0%BE%D0%B6%D0%B4%D0%B8%D1%81%D1%8C%20%D0%B0%D0%B2%D1%82%D0%BE%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D0%B8.%20%D0%A1%D0%B5%D1%80%D0%B2%D0%B5%D1%80%D1%8B%3A%20%D0%A4%D1%80%D0%B0%D0%BD%D1%86%D0%B8%D1%8F%20(%D0%9F%D0%B0%D1%80%D0%B8%D0%B6)%2C%20%D1%80%D0%B5%D0%B3%D0%B8%D0%BE%D0%BD%20eu-west-3%2C%20%D1%82%D0%B5%D0%B3%20Name%3Dsamsung-tv-vpn-fr.%20%D0%A1%D0%A8%D0%90%20(%D0%92%D0%B8%D1%80%D0%B4%D0%B6%D0%B8%D0%BD%D0%B8%D1%8F)%2C%20%D1%80%D0%B5%D0%B3%D0%B8%D0%BE%D0%BD%20us-east-1%2C%20%D1%82%D0%B5%D0%B3%20Name%3Dsamsung-tv-vpn-us.%20%D0%A1%D0%BF%D1%80%D0%BE%D1%81%D0%B8%2C%20%D0%BA%D0%B0%D0%BA%D0%BE%D0%B9%20%D1%81%D0%B5%D1%80%D0%B2%D0%B5%D1%80%20%D0%B7%D0%B0%D0%BF%D1%83%D1%81%D1%82%D0%B8%D1%82%D1%8C%2C%20%D0%BE%D1%81%D1%82%D0%B0%D0%BD%D0%BE%D0%B2%D0%B8%D1%82%D1%8C%20%D0%B8%D0%BB%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B2%D0%B5%D1%80%D0%B8%D1%82%D1%8C.%20%D0%98%D1%81%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D1%83%D0%B9%20DescribeInstances%20%D1%81%20%D1%82%D0%B5%D0%B3%D0%BE%D0%BC%20%D0%B8%20%D1%80%D0%B5%D0%B3%D0%B8%D0%BE%D0%BD%D0%BE%D0%BC%2C%20%D1%83%D0%B1%D0%B5%D0%B4%D0%B8%D1%81%D1%8C%2C%20%D1%87%D1%82%D0%BE%20%D0%BD%D0%B0%D0%B9%D0%B4%D0%B5%D0%BD%20%D1%80%D0%BE%D0%B2%D0%BD%D0%BE%20%D0%BE%D0%B4%D0%B8%D0%BD%20%D0%B4%D0%B5%D0%B9%D1%81%D1%82%D0%B2%D1%83%D1%8E%D1%89%D0%B8%D0%B9%20%D0%B8%D0%BD%D1%81%D1%82%D0%B0%D0%BD%D1%81.%20%D0%92%D1%8B%D0%BF%D0%BE%D0%BB%D0%BD%D1%8F%D0%B9%20StartInstances%20%D0%B8%D0%BB%D0%B8%20StopInstances%20%D1%82%D0%BE%D0%BB%D1%8C%D0%BA%D0%BE%20%D0%BF%D0%BE%20%D1%8F%D0%B2%D0%BD%D0%BE%D0%B9%20%D0%BA%D0%BE%D0%BC%D0%B0%D0%BD%D0%B4%D0%B5%20%D0%BF%D0%BE%D0%BB%D1%8C%D0%B7%D0%BE%D0%B2%D0%B0%D1%82%D0%B5%D0%BB%D1%8F.%20%D0%9F%D1%80%D0%BE%D0%B2%D0%B5%D1%80%D1%8C%20%D0%BA%D0%BE%D0%BD%D0%B5%D1%87%D0%BD%D1%8B%D0%B9%20%D1%81%D1%82%D0%B0%D1%82%D1%83%D1%81%20running%20%D0%B8%D0%BB%D0%B8%20stopped%20%D1%87%D0%B5%D1%80%D0%B5%D0%B7%20DescribeInstances.%20%D0%9F%D1%80%D0%B8%20%D0%B7%D0%B0%D0%BF%D1%80%D0%BE%D1%81%D0%B5%20%D1%81%D1%82%D0%B0%D1%82%D1%83%D1%81%D0%B0%20%D0%BE%D1%81%D1%82%D0%B0%D0%B2%D1%8C%20%D1%80%D0%B5%D1%81%D1%83%D1%80%D1%81%D1%8B%20%D0%BA%D0%B0%D0%BA%20%D0%B5%D1%81%D1%82%D1%8C.%20%D0%9D%D0%B5%20%D0%B8%D0%B7%D0%BC%D0%B5%D0%BD%D1%8F%D0%B9%20%D0%B4%D1%80%D1%83%D0%B3%D0%B8%D0%B5%20%D0%B8%D0%BD%D1%81%D1%82%D0%B0%D0%BD%D1%81%D1%8B%2C%20%D1%81%D0%B5%D1%82%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BD%D0%B0%D1%81%D1%82%D1%80%D0%BE%D0%B9%D0%BA%D0%B8%20%D0%B8%D0%BB%D0%B8%20VPN-%D0%BA%D0%BB%D0%B8%D0%B5%D0%BD%D1%82.)

Для управления AWS используйте **Claude Code на компьютере**, где настроен доступ к вашему AWS-аккаунту. Веб-чат Claude открывается отдельно. Если браузер не подставил текст, скопируйте промпт из блока ниже.

## Подключить AWS к Claude Code

1. Установите Claude Code, AWS CLI v2 и `uv` (он предоставляет команду `uvx`).
2. Войдите в нужный AWS-аккаунт через `aws login` или `aws sso login --profile <профиль>`. Проверьте аккаунт командой `aws sts get-caller-identity` с тем же профилем. Нужен доступ к AWS MCP и разрешения EC2 на `DescribeInstances`, `StartInstances` и `StopInstances` для этих серверов.
3. Зарегистрируйте официальный AWS MCP Server в локальном Claude Code:

   ```bash
   claude mcp add-json --scope user aws-mcp '{"type":"stdio","command":"uvx","args":["mcp-proxy-for-aws-cli@latest","https://aws-mcp.us-east-1.api.aws/mcp"],"env":{}}'
   ```

   Для именованного AWS-профиля укажите в `env` значение `"AWS_PROFILE":"имя-профиля"`. Адрес MCP-сервера в `us-east-1` общий. Регион для каждой команды EC2 задаётся отдельно по таблице выше.
4. Запустите новую сессию командой `claude`, проверьте соединение через `/mcp` и вставьте промпт.

## Промпт для Claude Code

```text
Помоги управлять двумя моими VPN-серверами в AWS через официальный AWS MCP Server. Если aws-mcp ещё не доступен, объясни, как настроить локальный Claude Code по инструкции https://github.com/maxrodkin/samsung-tv-vpn/blob/main/VPN-CLAUDE-HELP.md, и дождись авторизации. Серверы: Франция (Париж), регион eu-west-3, тег Name=samsung-tv-vpn-fr. США (Вирджиния), регион us-east-1, тег Name=samsung-tv-vpn-us. Спроси, какой сервер запустить, остановить или проверить. Используй DescribeInstances с тегом и регионом, убедись, что найден ровно один действующий инстанс. Выполняй StartInstances или StopInstances только по явной команде пользователя. Проверь конечный статус running или stopped через DescribeInstances. При запросе статуса оставь ресурсы как есть. Не изменяй другие инстансы, сетевые настройки или VPN-клиент.
```

Затем можно сказать «Запусти VPN во Франции», «Останови VPN в Америке» или «Покажи статус обоих VPN-серверов».

[Документация AWS MCP](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/getting-started-aws-mcp-server.html) · [Документация Claude Code](https://code.claude.com/docs/en/mcp)
