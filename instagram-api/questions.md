# Question for Muse: Instagram API access

Context: a Business type Meta app using Instagram API with Instagram Login (graph.instagram.com). It is Live, has Standard Access, and has not been through App Review. The professional account belongs to the app's owner.

Please answer each with the official Meta documentation URL and the exact sentence that supports it. Write "not documented" where there is none. Mark anything from memory or inference as such.

1. A member of the public with no role in the app comments on that account's post. Is the `comments` webhook delivered under Standard Access? The webhook setup page says Advanced Access is required for `comments`, while the overview says Standard Access is enough for accounts you own or manage. Which one applies?
2. For the same commenter, does a private reply (`POST /{ig-id}/messages` with `recipient.comment_id`) succeed under Standard Access? Does the "people with a role on the app" limit apply to the person receiving the message?
3. Can that first private reply contain a button template with a postback button, or only text?
4. If someone manages a professional account for another business, does it count as an account they "own or manage" for Standard Access? What proves it?
5. What is the current publishing limit per 24 hours (pages say both 50 and 100), and the API carousel maximum (10 or 20)?
6. Is it allowed to require a follow before sending a promised link by DM?
