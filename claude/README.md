# Folio for Claude

[Folio](https://folio.v17.in) is a private library for the documents and links you want to keep. This plugin connects Claude to your library and teaches it to run a reading list with you:

- **Save something to read.** Give Claude a link and it goes into Folio, marked unread. Claude does not open the page to save it.
- **Choose what to read next.** Claude suggests one to three saved items that fit the time you have and what you are interested in.
- **Finish well.** When you say you have read something, Claude asks whether to keep a takeaway, come back to it on a date, or archive it. A takeaway becomes a private document linked to the article.

Claude can also find and read what you saved, and write and edit documents in your library when you ask.

## Try it

- "Save this article to my reading list."
- "I have 15 minutes. What should I read from Folio?"
- "I finished the tram article. Keep a takeaway."
- "What have I put off reading this month?"

## What you need

A Gmail or Google Workspace account. Your library starts the first time you sign in. Allow changes when you connect, so Claude can save things.

## What it sends

The plugin connects only to `https://folio.v17.in/mcp`. It sends what you ask Claude to save or change, such as titles, links, document text, categories and reading state, and reads back what is in your library. Folio keeps a saved link's title and address, not a copy of the page. The skill includes one small Python file of rules for valid entries and ranking, which Claude may run. It uses no network and reads no files.

Claude cannot share a document or open another person's library. You invite people yourself on the Folio website.

[Help](https://folio.v17.in/help) · [Privacy](https://folio.v17.in/privacy) · [Terms](https://folio.v17.in/terms) · [Contact](https://folio.v17.in/contact)
