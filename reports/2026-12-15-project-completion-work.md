# Trend Hunter project completion work — 2026-12-15

Boss authorized execution to move Trend Hunter toward completion. Scope is the connected Facebook Page **Trending Finds** and intended Instagram professional profile **@official.trending.finds** only. TikTok is excluded.

## Live checks performed
- Read the repository README, Trend Hunter workflow, app backend, public Instagram signal parser, queue-preparation script, strict queue gate, validation tests, Instagram publisher, generated queue and publish status.
- Confirmed the current structured content queue contains **0 items**. No verified products or reviewed true-3D CGI videos exist in the queue.
- Confirmed the existing Trend Hunter GitHub Actions workflow runs tests, research, queue prep and queue safety validation on push, manual workflow dispatch and every six hours; it archives reports and generated queue data.
- Confirmed the current publish status says Instagram publishing was skipped because `AUTO_PUBLISH_ENABLED` is not `true`.
- Confirmed the fail-closed Instagram publisher checks the live Meta username and is locked to `official.trending.finds`; it needs `META_IG_USER_ID`, `META_ACCESS_TOKEN`, and the intentional enable flag before publishing.
- Confirmed the queue gate demands exact Daraz product/variant and named brand, current price, sold count or explicit not-displayed, rating or explicit not-displayed, live availability, seller consistency, a fresh check, direct public Instagram/Facebook post trend evidence observed within 7 days and >1.0x creator usual, verified Daraz affiliate URL, reviewed public 9:16 MP4/MOV true-3D CGI with at least four distinct angles and quality checks, and platform-specific Comment ORDER CTAs.
- Confirmed no 2.5D still-image zoom can pass. The current legacy renderer intentionally produces no video.
- Confirmed connected Windsor accounts: Facebook Page ID `1212885835249403` (“trending finds”), Instagram Insights account ID `17841411097923255` (“mister.unknown.111”), and a separate Instagram Public account label `official.trending.finds`.
- Tried a fresh Instagram profile/metrics pull; Windsor blocked the read because the Free plan has 1 account allowance but 3 connected accounts. It offered a self-service connect page to disconnect two accounts or upgrade. No account was disconnected, and no metrics were fabricated.
- Available Windsor publishing actions include Facebook Page post/photo/reel/video and Instagram image/video/carousel; Instagram comment replies are supported. The current account identity and media permissions must still be aligned. Facebook comment-reply automation, profile editing, and official ORDER-triggered affiliate-link DM automation are not established by the available integration.

## Actions actually completed in this run
- Repository/project architecture and gates audited against live files.
- Current publishing block and account identity/quota blockers documented.
- No external social post, profile change, comment reply, or DM was attempted because there is no approved product creative/verified affiliate item and identity/permissions are not fully confirmed.

## Remaining completion blockers / exact requirements
1. **Windsor reporting quota:** resolve the 3-connected-account / 1-account Free-plan limit using its self-service connection page (disconnect two accounts or upgrade); then rerun Insights. No user credential needed in chat.
2. **Instagram identity:** ensure the intended professional account `@official.trending.finds` is the same account authorized for Insights and Meta publishing. Current Insights connector label is `mister.unknown.111`; fail-closed publisher correctly refuses a mismatch.
3. **GitHub Actions publishing secrets:** add/verify privately in repo Settings → Secrets and variables → Actions: `AUTO_PUBLISH_ENABLED=true`, `META_IG_USER_ID`, `META_ACCESS_TOKEN`, and for Facebook Page video publishing `FACEBOOK_AUTO_PUBLISH_ENABLED=true`, `FACEBOOK_PAGE_ACCESS_TOKEN`. Never send tokens in chat or commit them.
4. **Product and affiliate verification:** use live direct social post evidence plus exact same branded Daraz product listing, variant, seller, price, availability, displayed sales/rating, and an authorized tested affiliate URL. Existing public trend trackers alone are not sufficient for the exact product gate; no product is pre-approved.
5. **Creative:** obtain/create a real reviewed multi-angle 3D CGI render (9:16 MP4/MOV, 4+ distinct camera angles, true 3D motion, lighting, close-ups, transitions) and host it at a stable public HTTPS video URL. The current still-zoom renderer is disabled by design.
6. **Facebook publishing / comments / Meta messaging:** validate Page token and publish permissions. Instagram comments may be monitored/replied through supported actions once media/comment data is accessible. ORDER DM automation remains off unless official messaging API integration, permissions and policy-window handling are implemented and verified. No bulk/unsolicited DM.
7. **Profile polish:** no verified profile-edit action currently available; do not change handle, identity, contacts or make unverifiable claims.

## Safe status
- Verified publishable products: **0**
- Unique brands ready: **0**
- Reviewed true-3D CGI videos: **0**
- Published posts this run: **0**
- Comment replies this run: **0**
- Affiliate-link DMs this run: **0**
- Native audience metrics: **not retrieved (Windsor quota block)**

Maintain the fail-closed gate. No trends, verification, posts, replies, DMs, metrics or completion are claimed without platform evidence.
