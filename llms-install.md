# Installing Gouda Studios Agent Tools (for AI agents such as Cline)

This is a remote MCP server (Streamable HTTP). Nothing to clone, build or run locally.

1. Ask the user for an Apify API token (https://console.apify.com/settings/integrations). A free Apify account works; each tool is billed per result through Apify.
2. Add this entry to the MCP settings file (for Cline: cline_mcp_settings.json):

\`\`\`json
{
  "mcpServers": {
    "gouda-studios-agent-tools": {
      "type": "streamableHttp",
      "url": "https://gouda-studios-agent-tools.vercel.app/mcp",
      "headers": { "Authorization": "Bearer <APIFY_TOKEN>" }
    }
  }
}
\`\`\`

3. Replace <APIFY_TOKEN> with the user's token and reload MCP servers.
4. Check: tools/list returns the Gouda Studios tools (SAM.gov, SEC EDGAR, USAspending, GLEIF, contact details, YouTube, YouTube transcripts, Google Trends, Google Hotels, app reviews, ATS jobs, Telegram, Spotify and more). Tool inputs are documented at https://gouda-studios-agent-tools.vercel.app/tools.json.

Without a token, tools/list still works but tools/call returns 401.
