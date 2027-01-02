# LeetCoach 0.1.1 · Store artwork

## Lift

The owner chose the orange and gray bird from four original concept studies. The approved [1024 px PNG](../../design/logo-concepts/D-Lift.png) came from [these original paths](../../design/logo-concepts/D-Lift.svg). The initial sketches used image generation. The final silhouette was drawn with four vector paths. Keep both masters in the source tree and outside the extension ZIP.

The icon exports use area sampling of the transparent master to preserve coverage without a matte or ringing. The original orange `#FFA116` and slate `#757A83` are unchanged. The release builder checks every export against the master. The policy embeds the four paths directly for offline reading. The panel uses the packaged 128 px image. Below 320 CSS px the wordmark remains and the icon hides to preserve room for controls.

**Store icon** · [128 px PNG](../../public/icons/128.png). This matches the ZIP byte for byte. The toolbar uses [16](../../public/icons/16.png), [32](../../public/icons/32.png) and [48](../../public/icons/48.png) px. Review the [actual-size comparison](branding-preview.png) at 100%. The gray feather is subtle at 16 px on dark gray, where the orange wing and direction of flight carry the shape.

## Upload order

Upload the following five opaque 1280 × 800 PNGs separately from the ZIP. Each pairs a real panel capture or close-up with an explanatory caption. The comparison sheet is for internal review only. [Chrome image guidance](https://developer.chrome.com/docs/webstore/images)

| Image | What it shows |
| --- | --- |
| [01 · Welcome](screenshots/01-welcome.png) | The dark Home screen, including the Two Sum shortcut |
| [02 · Strategies](screenshots/02-strategies.png) | The second strategy for Two Sum and its summary |
| [03 · Thinking](screenshots/03-thinking.png) | Recognition Signals and the first thinking step, with the next step still hidden |
| [04 · Practice](screenshots/04-practice.png) | Easier, similar and harder practice choices |
| [05 · Privacy](screenshots/05-privacy.png) | Stop sharing, forget one workspace or delete local data |

Captures came from the packaged panel in isolated Chrome for Testing, using a 484 CSS px viewport at 1.5 device scale. The active tab and service responses were simulated locally. Two Sum uses the repository's static editorial and related records. The UI was left intact. The layout adds captions and branding outside the captures. No AI outputs, signed-in accounts, LeetCode page imagery, editor contents or provider traffic were used. The third capture includes a short problem quotation from the catalog. Include that text in the owner's rights decision before upload.
