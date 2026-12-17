# M_LED

<!-- M-DOCS:BEGIN -->
## Estado atual / Current status

> Secção gerada automaticamente a partir do código, releases e catálogo. Não implica validação física no MGU. As secções descritivas abaixo mantêm o histórico do projeto.

- **Última alteração na main:** [6e923673](https://github.com/nunovelasco-creator/M_Led/commit/6e923673d45581df0648742e97cca61af5961cf3) — 2026-12-17
- **Código e histórico:** [Commits](https://github.com/nunovelasco-creator/M_Led/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_Led/releases) · [Testes / Actions](https://github.com/nunovelasco-creator/M_Led/actions)
- **Base upstream registada:** [24afb646](https://github.com/cauliflowermossgrape/idrive7-apps/commit/24afb6465027f4b4cb342251ae7ae306c8643086)

### Publicações recentes / Recent releases

Ainda não há releases versionadas publicadas neste repositório.
- [Consultar versões efetivamente disponíveis na M_STORE](https://github.com/nunovelasco-creator/M_STORE#estado-atual--current-status)

### Histórico recente / Recent changes

- [6e923673](https://github.com/nunovelasco-creator/M_Led/commit/6e923673d45581df0648742e97cca61af5961cf3) · 2026-12-17 — docs: mirror original application documentation
- [cc35bc46](https://github.com/nunovelasco-creator/M_Led/commit/cc35bc4682d045562542236ec88d4ac4a6908e59) · 2026-12-17 — Initialize M&#95;LED approved branding and pinned upstream qualification
- [a4b8a147](https://github.com/nunovelasco-creator/M_Led/commit/a4b8a1475b41ea7e5093a499ab55d4dcfa54c693) · 2026-12-17 — Initial commit

<!-- M-DOCS:END -->

<!-- M-UPSTREAM-DOCS:BEGIN -->
## M_LED — adaptação do projeto original

**Origem:** [cauliflowermossgrape/idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps) · [base aceite 24afb6465027](https://github.com/cauliflowermossgrape/idrive7-apps/commit/24afb6465027f4b4cb342251ae7ae306c8643086)

**Alterações específicas da nossa aplicação:** Nome e ícone próprios. Margem transparente para o foco nativo; layout, lógica e funções originais preservados.

**Instalação da versão M:** [M_STORE](https://github.com/nunovelasco-creator/M_STORE#estado-atual--current-status). Não instalar simultaneamente a versão original com o mesmo ID.

### Descrição e imagens do autor original

> As imagens e instruções originais documentam o upstream; não são garantia de que o layout M ou a validação física sejam idênticos.

- **Ambient config** — The ambient light's colour: set one of BMW's colours by number, or let the driving mode choose (a colour each for Sport, Comfort and Eco Pro, on a plug-in hybrid Sport, Hybrid, Electric and Eco Pro, and Adaptive on cars that have it; *Leave as is* gives your own colour back). It runs from the head unit's start, so the modes work with the app closed. Only the colour is set; brightness and the light's other modes stay as they are. On the Animations tab, Turn signal glow (that side's lights blink green), Open door red and Hazard red (the whole cabin pulses red while the hazards are on) can be switched on; all are off by default. With the car locked and left, it gives the lights back and writes nothing, so the car can sleep. Only for use on private property (hidden until its setting is switched on, off by default): a Strobe tab flashes the high beam. **Police** (the default) flashes one headlight, then both, then the other (4 flashes of 80 ms, tunable: flashes a burst, flash length, order); **Strobe** flashes the high beam and fog lights; **In turn** the left and right lights; up to about 5 flashes a second, the most the head unit's diagnostic link passes. The flashes are the car's own light functions, switched on for a set time by the body controller (`LEUCHTEN_FUNKTION`, BDC / BDC_G11 / BDC_G05), so nothing runs brighter than the car makes it and nothing stays on if the app stops; for police the other LED headlight unit (FLM01 / FLE) is held at its own lights meanwhile. Cars without that job fall back to the headlight units' LED channels (never above the current the car's own lamp test uses) or the body controller's lamp outputs. A light show flashes every outside light in turn for 15 s. Lever start (off until switched on): flash the high beam 3 times quickly with the stalk while parked to start the strobe (2 to 5 times, set on the Strobe tab), and hold the stalk on while it flashes to stop it. At most 30 s a press, then a rest at least as long, at most 2 minutes in any 10, and on FLM01 headlights it stops at 90 °C LED temperature. It needs someone in the car; Stop, switching the setting off or locking and leaving the car stops it and hands the lamps back to the car. If IterioDev's Comfort tool (behind his Ambient Light app) is running, it changes the same lights, so the app stands aside (writes nothing to the lights until Comfort is gone) and says so in red, recommending to uninstall Comfort: one ambient app at a time.

![Original ambient_config screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/24afb6465027f4b4cb342251ae7ae306c8643086/docs/screens/ambient_config.png)

[Documentação e instruções originais completas](docs/upstream/README.md) · [Licença original](docs/upstream/LICENSE.original)

<!-- M-UPSTREAM-DOCS:END -->

![M_LED](apps/ambient_config/icon.png)

Adaptação da Ambient Config para a M_STORE (BMW MGU ID7). Cor, brilho, zonas, animações e perfis de iluminação ambiente conforme o original. Alterações locais limitadas ao nome, ícone e versão. ID técnico `ambient_config` preservado; não instalar simultaneamente a versão original. Utilizar as funções de iluminação exterior apenas em condições legais e seguras, respeitando os bloqueios originais.

Origem: [idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps) · [baseline 2.8.16](https://github.com/cauliflowermossgrape/idrive7-apps/tree/24afb6465027f4b4cb342251ae7ae306c8643086/apps/ambient_config) · licença MIT original.

Versão candidata 2.8.17; importação e qualificação automática pendentes. Não disponibilizar para instalação até validar o pacote e dependências `idrive7-renderd >= 2.1.18` e `mgu-inputgate >= 1.1.0`. Validação física no MGU pendente. [M_STORE](https://github.com/nunovelasco-creator/M_STORE).
