# Mail

Read only the designated message or thread; no arrival, label or scheduled collector authorizes compilation.
Use [mail](../assets/mail.md): one Raw per message, your own sent messages included. `author` is the sender, `date_published` the sent date shown, `source` a non-private message/thread identity (no account names or workstation paths).
A reply whose earlier message already has a Raw embeds it under `## Thread` instead of repeating the quoted history, so each message is stored once.

Do not merge distinct messages by subject or infer missing dates or participants.
Analysis cites the exact message and quote location; a summary is not a new source.

Sending, forwarding, labeling, deleting and modifying mail are separate effects, never ingest side effects.
The helper preserves a supplied export; it does not authenticate or query a mailbox.
