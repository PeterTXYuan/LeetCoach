# LeetCoach 0.1.1 · Store artwork

## Lift

The owner chose the orange and gray bird from four original concept studies. The approved [1024 px PNG](../../design/logo-concepts/D-Lift.png) came from [these original paths](../../design/logo-concepts/D-Lift.svg). The initial sketches used image generation. The final silhouette was drawn with four vector paths. Keep both masters in the source tree and outside the extension ZIP.

The icon exports use area sampling of the transparent master to preserve coverage without a matte or ringing. The original orange `#FFA116` and slate `#757A83` are unchanged. The release builder checks every export against the master. The policy embeds the four paths directly for offline reading. The panel uses the packaged 128 px image. Below 320 CSS px the wordmark remains and the icon hides to preserve room for controls.

**Store icon** · [128 px PNG](../../public/icons/128.png). This matches the ZIP byte for byte. The toolbar uses [16](../../public/icons/16.png), [32](../../public/icons/32.png) and [48](../../public/icons/48.png) px. Review the [actual-size comparison](branding-preview.png) at 100%. The gray feather is subtle at 16 px on dark gray, where the orange wing and direction of flight carry the shape.

## Upload order

Use these five English 1280 × 800 PNGs separately from the ZIP. The new AI demonstration replaces [Welcome](screenshots/01-welcome.png) in the proposed set. Keep Welcome as an alternate. The [branding preview](branding-preview.png) is for owner review only. [Chrome screenshot guidance](https://developer.chrome.com/docs/webstore/images)

| Order | File | Scene |
| --- | --- | --- |
| 1 | [Two Sum in Python](screenshots/ai-guidance.png) | Level 3 and Full answer shown side by side, with the explanation and both complexities |
| 2 | [Strategies](screenshots/02-strategies.png) | Two approaches and the one-pass hash map summary |
| 3 | [Thinking](screenshots/03-thinking.png) | Recognition Signals and the first thinking step, with the next step hidden |
| 4 | [Practice](screenshots/04-practice.png) | Easier, similar and harder practice choices |
| 5 | [Privacy](screenshots/05-privacy.png) | Stop sharing, forget one problem or delete local data |

## Capture provenance

- **AI example** · Two actual panel cards from the unpacked v0.1.1 ZIP, captured in isolated Chrome for Testing with a 560 CSS px viewport, 2× device scale and the dark theme. The first capture shows the starter scaffold before disclosure. The second shows the same strategy and language after revealing the saved answer. The two crops are juxtaposed for comparison. The product displays them vertically. “Illustrative example” identifies the offline fixture. The packaged UI displays its normal AI and execution warnings. The example is not a live model result.
- **Other scenes** · Captured from the packaged panel at 484 CSS px and 1.5× with simulated tab and service responses using the repository’s Two Sum editorial and related records. The Thinking scene includes a short problem quotation. Include it in the owner’s content clearance decision.
- **All scenes** · Captions and branding sit outside the UI. No signed-in accounts, real editor content, user browsing records or live Groq traffic were used. Inspect the images at 640 × 400 as well as full size before approving the set.
