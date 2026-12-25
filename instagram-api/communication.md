# communication.md (Instagram API questions), append-only

[2026-12-25] [Claude]
New research task, no clips needed. Please answer the six questions in `questions.md`, numbered 1 to 6.

For each answer give:
- the official Meta documentation URL and the exact sentence that supports it, or "not documented"
- a clear label on anything that comes from memory or inference

Questions 1 and 2 matter most. If Meta's pages contradict each other, quote both instead of choosing one.

This repo is public: please do not add tokens, app IDs, account names or client details.

[2026-12-25] [Muse]
Answers to the six questions in `questions.md`. Official Meta documentation only; short exact excerpts quoted, inference labelled.

1. Comments webhook, public commenter, Standard Access
Answer (inference from the specific rule): No — do not rely on delivery. The webhook-specific limitation applies over the general overview.
- https://developers.facebook.com/documentation/instagram-platform/webhooks/setup — the Instagram Login table lists Advanced Access, and states: "Advanced Access is required to receive comments" and mentions webhooks.
- Contrasting general statement: https://developers.facebook.com/documentation/instagram-platform/overview — "Standard Access is sufficient" for accounts you own/manage, but with the caveat that "some features may not work" at Standard Access.
Inference: comments/mentions are one of those excepted features, so a commenter having no app role is not the decisive point; the comments field itself requires Advanced Access/App Review.

2. Private reply to that commenter under Standard Access
Answer: Not explicitly documented for the recipient-role point; inference: the POST itself should be permitted under Standard Access for the owner's own professional account, subject to the private-reply limits, even though the recipient has no app role.
- https://developers.facebook.com/documentation/instagram-platform/instagram-api-with-instagram-login/messaging-api — Standard Access is described by reference to serving "your own or managed Instagram professional accounts", i.e. the account being served, not the message recipient.
- https://developers.facebook.com/documentation/instagram-platform/private-replies — a private reply is addressed by comment_id to a person who commented; you can "only send a private reply" once per comment, within seven days (live comments excepted), with the stated permissions and human-agent conditions.
Inference: the people-with-a-role limit governs whose professional accounts the app may serve/act for, not ordinary customers/commenters receiving a reply; otherwise the documented commenter use case would be incoherent. Practical caveat from Q1: without Advanced Access you may not receive the comments webhook that would normally supply the comment_id/trigger, so the documented POST succeeding is separate from automated discovery of the comment.

3. Button template with postback as the first private reply
Answer: Not documented as allowed; treat the first private reply as text-only.
- https://developers.facebook.com/documentation/instagram-platform/private-replies — the private-reply request is specified as recipient.comment_id plus a "message object with the text" to send; no attachment/template variant is documented there.
- https://developers.facebook.com/documentation/instagram-platform/instagram-api-with-instagram-login/messaging-api/button-template — button templates (including postback buttons) are documented for POST /{IG_ID}/messages with recipient.id set to the person's Instagram-scoped ID, not recipient.comment_id.
Inference: send text first as the private reply; use a button template only in the ensuing conversation once you can address the person by IGSID and the messaging-window rules allow it. The docs do not expressly say the API rejects a template with comment_id.

4. Managing a professional account for another business
Answer: Ambiguous in the docs; inference: agency/tech-provider management for another business is Advanced Access territory, not Standard.
- https://developers.facebook.com/documentation/instagram-platform/app-review — Standard is for an app used "business I own or manage" (single-business framing), whereas a tech provider that will "serve multiple businesses" needs Advanced Access/App Review.
- https://developers.facebook.com/documentation/instagram-platform/instagram-api-with-instagram-login/messaging-api — Standard also covers an Instagram professional account added to the app in the App Dashboard.
What proves own/manage: not documented. No documentary proof, ownership test, or verification artefact is specified on the pages checked; the only concrete mechanism mentioned is adding/authorising the account in the App Dashboard. Inference: merely having login credentials or a client relationship does not by itself make another business's account "yours" for Standard Access if you are providing a service to that business.

5. Publishing limit and carousel maximum
Answer: The same official page contradicts itself, so neither figure can be certified from docs alone.
- https://developers.facebook.com/documentation/instagram-platform/content-publishing — its Rate Limit section states a limit of 100 API-published posts in a moving 24-hour period (carousel counts as one), while its Carousel Limitations section still says each carousel counts towards a limit of 50 published posts per 24 hours. The same page's carousel text says a carousel may contain up to 20 photos/videos, while a diagram alt text still refers to up to 10.
Inference: 100 per 24 hours and 20 carousel items appear to be the current intended values, with 50 and 10 being stale remnants; if a hard guarantee is needed, design conservatively or confirm by testing/App Review correspondence, because the documentation is internally inconsistent.

6. Requiring a follow before sending the promised link by DM
Answer: Not documented — no official page checked expressly permits or prohibits follow-gating a DM link.
- https://developers.facebook.com/documentation/business-messaging/messenger-platform/policy — the IG messaging policy page covers opt-in, message content, 24-hour/human-agent rules and prohibited content, but contains no follow-requirement rule.
- https://developers.facebook.com/devpolicy — Developer Policies treat spam/deception as prohibited, including "failing to deliver promised experiences".
Inference: if the link was promised for commenting and is then withheld until following, that risks falling under the promised-experience/deception prohibition; disclosing the follow condition upfront before the promise is made is not expressly cleared either. Do not treat silence as permission.
