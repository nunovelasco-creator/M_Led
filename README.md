# M_LED

<!-- M-PROJECT-UPDATE:BEGIN -->
<img src="apps/ambient_config/icon.png" alt="M_LED launcher icon" width="144" />

## Latest project update — 2026-12-18

Ambient Config retains the original lighting functionality with the M_LED name and approved HD icon. Source 2.8.19 was qualified; central 2.8.20 uses native-size artwork. Future shared-runtime changes require review.

[Approved HD icon master](https://github.com/nunovelasco-creator/M_STORE/blob/main/branding/hd-352/M_LED.png) · [Source history](https://github.com/nunovelasco-creator/M_Led/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_Led/releases)
<!-- M-PROJECT-UPDATE:END -->


<!-- M-DISTRIBUTION:BEGIN -->
## M_STORE distribution

**Status checked on 2026-12-18:** **M_LED 2.8.20** is present in the central catalog (installation ID `ambient_config`). Available — physical validation pending. The central package version may differ from the source release; catalog inclusion does not itself establish physical validation.

[Current catalog](https://github.com/nunovelasco-creator/M_STORE/blob/main/catalog.json) · [Sync status](https://github.com/nunovelasco-creator/M_STORE/blob/main/status.json) · [Integration policy](https://github.com/nunovelasco-creator/M_STORE/blob/main/UPSTREAM_POLICY.md)

The live catalog takes precedence over this dated snapshot.
<!-- M-DISTRIBUTION:END -->

<!-- M-DOCS:BEGIN -->
## Current status

> Automatically generated from source, releases and catalog. This does not imply physical MGU validation. The descriptive sections below preserve project history.

- **Latest change on main:** [397a304f](https://github.com/nunovelasco-creator/M_Led/commit/397a304f5a381d0071b8e9f270055337c98fc173) — 2026-12-18
- **Code and history:** [Commits](https://github.com/nunovelasco-creator/M_Led/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_Led/releases) · [Tests / Actions](https://github.com/nunovelasco-creator/M_Led/actions)
- **Recorded upstream baseline:** [24afb646](https://github.com/cauliflowermossgrape/idrive7-apps/commit/24afb6465027f4b4cb342251ae7ae306c8643086)

### Source versions

| Component | Version | Source |
|---|---|---|
| M&#95;LED | 2.8.19 | [Manifest](https://github.com/nunovelasco-creator/M_Led/blob/main/apps/ambient_config/app.json) |

### Recent releases

- [v2.8.19](https://github.com/nunovelasco-creator/M_Led/releases/tag/v2.8.19) — 2026-12-17
- [v2.8.18](https://github.com/nunovelasco-creator/M_Led/releases/tag/v2.8.18) — 2026-12-17
- [v2.8.17](https://github.com/nunovelasco-creator/M_Led/releases/tag/v2.8.17) — 2026-12-17
- [Installation catalog](https://github.com/nunovelasco-creator/M_Led/releases/tag/catalog)
- [See versions actually available in M_STORE](https://github.com/nunovelasco-creator/M_STORE#current-status)

### Recent changes

- [397a304f](https://github.com/nunovelasco-creator/M_Led/commit/397a304f5a381d0071b8e9f270055337c98fc173) · 2026-12-18 — docs: mirror original application documentation
- [5950dc68](https://github.com/nunovelasco-creator/M_Led/commit/5950dc681f34b8cef1173ff36507739a9a562217) · 2026-12-17 — docs: mirror original application documentation
- [7340c759](https://github.com/nunovelasco-creator/M_Led/commit/7340c759bfa8554d55a9fea9d5d5b8f37c3a9346) · 2026-12-17 — Qualify approved HD icon as new immutable 2.8.19 package
- [89aa018d](https://github.com/nunovelasco-creator/M_Led/commit/89aa018d4865d72e58bfee817f182f6a5d47632d) · 2026-12-17 — Integrate approved M&#95;STORE HD 352px launcher icon
- [55f1d1ff](https://github.com/nunovelasco-creator/M_Led/commit/55f1d1ffe15b0a10b31e4bd2f66848cd67d8fc84) · 2026-12-17 — docs: mirror original application documentation
- [eba38408](https://github.com/nunovelasco-creator/M_Led/commit/eba38408f59ec71f5926c28ea8a2b22514e95da2) · 2026-12-17 — Apply approved premium launcher icon &#40;2.8.18&#41;
- [7dc9f8c7](https://github.com/nunovelasco-creator/M_Led/commit/7dc9f8c7d3be3b0ee341ab47353356556bfa0aa2) · 2026-12-17 — docs: mirror original application documentation
- [e0cbdb16](https://github.com/nunovelasco-creator/M_Led/commit/e0cbdb16c1ddc8ecace8540dcb807e5330d304b6) · 2026-12-17 — docs: record English-only rule and recheck M&#95;LED documentation mirror

<!-- M-DOCS:END -->

<!-- M-UPSTREAM-DOCS:BEGIN -->
## M_LED — adaptation of the original project

**Upstream:** [cauliflowermossgrape/idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps) · [accepted baseline 24afb6465027](https://github.com/cauliflowermossgrape/idrive7-apps/commit/24afb6465027f4b4cb342251ae7ae306c8643086)

**M-specific changes:** Custom name and icon. Transparent margin for native focus; original layout, logic and functions preserved.

**Installing the M edition:** [M_STORE](https://github.com/nunovelasco-creator/M_STORE#current-status). Do not install the original edition with the same ID at the same time.

### Original description and screenshots

> Original screenshots and instructions describe the upstream project; they do not establish identical M layouts or physical validation.

- **Ambient config** — The ambient light's colour: set one of BMW's colours by number, or let the driving mode choose (a colour each for Sport, Comfort and Eco Pro, on a plug-in hybrid Sport, Hybrid, Electric and Eco Pro, and Adaptive on cars that have it; *Leave as is* gives your own colour back). It runs from the head unit's start, so the modes work with the app closed. Only the colour is set; brightness and the light's other modes stay as they are. On the Animations tab, Turn signal glow (that side's lights blink green), Open door red and Hazard red (the whole cabin pulses red while the hazards are on) can be switched on; all are off by default. With the car locked and left, it gives the lights back and writes nothing, so the car can sleep. Only for use on private property (hidden until its setting is switched on, off by default): a Strobe tab flashes the high beam. **Police** (the default) flashes one headlight, then both, then the other (4 flashes of 80 ms, tunable: flashes a burst, flash length, order); **Strobe** flashes the high beam and fog lights; **In turn** the left and right lights; up to about 5 flashes a second, the most the head unit's diagnostic link passes. The flashes are the car's own light functions, switched on for a set time by the body controller (`LEUCHTEN_FUNKTION`, BDC / BDC_G11 / BDC_G05), so nothing runs brighter than the car makes it and nothing stays on if the app stops; for police the other LED headlight unit (FLM01 / FLE) is held at its own lights meanwhile. Cars without that job fall back to the headlight units' LED channels (never above the current the car's own lamp test uses) or the body controller's lamp outputs. A light show flashes every outside light in turn for 15 s. Lever start (off until switched on): flash the high beam 3 times quickly with the stalk while parked to start the strobe (2 to 5 times, set on the Strobe tab), and hold the stalk on while it flashes to stop it. At most 30 s a press, then a rest at least as long, at most 2 minutes in any 10, and on FLM01 headlights it stops at 90 °C LED temperature. It needs someone in the car; Stop, switching the setting off or locking and leaving the car stops it and hands the lamps back to the car. If IterioDev's Comfort tool (behind his Ambient Light app) is running, it changes the same lights, so the app stands aside (writes nothing to the lights until Comfort is gone) and says so in red, recommending to uninstall Comfort: one ambient app at a time.

![Original ambient_config screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/24afb6465027f4b4cb342251ae7ae306c8643086/docs/screens/ambient_config.png)

[Full original documentation and instructions](docs/upstream/README.md) · [Original license](docs/upstream/LICENSE.original)
[Latest original documentation — not necessarily integrated](docs/upstream/LATEST-ORIGINAL.md)

<!-- M-UPSTREAM-DOCS:END -->

Adaptation of Ambient Config for M_STORE (BMW MGU ID7). Original ambient lighting color and drive-mode profiles, with local changes limited to name, icon and version. Original technical ID `ambient_config` retained; do not install alongside the original. Exterior lighting features must only be used lawfully and safely, respecting original restrictions.

Upstream: [idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps) · [baseline 2.8.16](https://github.com/cauliflowermossgrape/idrive7-apps/tree/24afb6465027f4b4cb342251ae7ae306c8643086/apps/ambient_config) · original MIT license.

The original 2.8.17 candidate preceded the qualified releases; see the current distribution snapshot above. The package requires `idrive7-renderd >= 2.1.18` and `mgu-inputgate >= 1.1.0`. Physical MGU validation pending. [M_STORE](https://github.com/nunovelasco-creator/M_STORE).
