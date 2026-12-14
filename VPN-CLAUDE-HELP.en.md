# Samsung TV VPN: control AWS servers with Claude Code

On the TV, open **VPN → Servers** and select a profile. Start the matching EC2 instance, then use the power button in the TV app to connect. When finished, disconnect the TV client and stop the EC2 instance separately.

| TV profile | AWS region | EC2 `Name` tag |
|---|---|---|
| France-Paris | `eu-west-3` (Paris) | `samsung-tv-vpn-fr` |
| US-Virginia | `us-east-1` (Northern Virginia) | `samsung-tv-vpn-us` |

## Open the prompt

[Open the prompt in Claude](https://claude.ai/new?q=Help%20me%20operate%20my%20two%20AWS%20VPN%20servers%20through%20the%20official%20AWS%20MCP%20Server.%20If%20aws-mcp%20is%20unavailable%2C%20guide%20me%20through%20the%20local%20Claude%20Code%20setup%20at%20https%3A%2F%2Fgithub.com%2Fmaxrodkin%2Fsamsung-tv-vpn%2Fblob%2Fmain%2FVPN-CLAUDE-HELP.en.md%20and%20wait%20for%20authentication.%20France%20(Paris)%3A%20eu-west-3%2C%20EC2%20Name%20tag%20samsung-tv-vpn-fr.%20United%20States%20(Virginia)%3A%20us-east-1%2C%20EC2%20Name%20tag%20samsung-tv-vpn-us.%20Ask%20which%20server%20to%20start%2C%20stop%2C%20or%20check%20if%20my%20request%20is%20ambiguous.%20Use%20DescribeInstances%20with%20the%20specified%20region%20and%20Name%20tag%20and%20require%20exactly%20one%20non-terminated%20match.%20Run%20StartInstances%20or%20StopInstances%20only%20when%20I%20explicitly%20ask.%20Verify%20the%20resulting%20running%20or%20stopped%20state%20with%20DescribeInstances.%20For%20status%20requests%2C%20use%20read-only%20operations.%20Leave%20other%20AWS%20resources%20and%20the%20TV%20VPN%20client%20alone.)

To operate AWS, use **Claude Code on the computer where your AWS credentials are configured**. The link opens Claude in your browser. You can also copy the prompt below into your local Claude Code session.

## Connect AWS MCP to Claude Code

1. Install Claude Code, AWS CLI v2 and `uv`, which provides `uvx`.
2. Sign in with `aws login`, or use `aws sso login --profile <profile>` if you use IAM Identity Center. Run `aws sts get-caller-identity` with the same profile to check the account. Your role needs access to AWS MCP and permission to describe, start and stop the VPN instances.
3. Register the official AWS MCP Server:

   ```bash
   claude mcp add-json --scope user aws-mcp '{"type":"stdio","command":"uvx","args":["mcp-proxy-for-aws-cli@latest","https://aws-mcp.us-east-1.api.aws/mcp"],"env":{}}'
   ```

   If you use a named AWS profile, set `"AWS_PROFILE":"your-profile"` in `env`. The AWS MCP endpoint and the target EC2 region are separate. Use the region in the table for each EC2 request.
4. Start a new session with `claude`, check the connection with `/mcp`, and paste the prompt.

## Claude Code prompt

```text
Help me operate my two AWS VPN servers through the official AWS MCP Server. If aws-mcp is unavailable, guide me through the local Claude Code setup at https://github.com/maxrodkin/samsung-tv-vpn/blob/main/VPN-CLAUDE-HELP.en.md and wait for authentication. France (Paris): eu-west-3, EC2 Name tag samsung-tv-vpn-fr. United States (Virginia): us-east-1, EC2 Name tag samsung-tv-vpn-us. Ask which server to start, stop, or check if my request is ambiguous. Use DescribeInstances with the specified region and Name tag and require exactly one non-terminated match. Run StartInstances or StopInstances only when I explicitly ask. Verify the resulting running or stopped state with DescribeInstances. For status requests, use read-only operations. Leave other AWS resources and the TV VPN client alone.
```

Try “Start the France VPN server,” “Stop the US VPN server,” or “Check both VPN servers.”

[AWS MCP documentation](https://docs.aws.amazon.com/agent-toolkit/latest/userguide/getting-started-aws-mcp-server.html) · [Claude Code MCP documentation](https://code.claude.com/docs/en/mcp)
