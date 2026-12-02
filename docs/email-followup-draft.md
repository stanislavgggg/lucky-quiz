# 3-email follow-up – DRAFT (nothing sent, nothing scheduled)
Merge fields: `{{brand}}`, `{{offer}}` (plain-words headline from the quiz), `{{pref_lt}}` (what they like: slotai / live kazino / nemokami sukimai / cashback), `{{min_deposit}}`, `{{wager}}`, `{{expiry}}`, `{{cta_url}}` (same tracker + `eid`), `{{runner_up_brand}}`, `{{runner_up_offer}}`.
Rule: never invent urgency. The only real advertised deadline is **Pike**: the welcome bonus is valid within 24 hours after registration (not after visiting the landing). Email 2 may be sent **only for Pike**. Other brands: no E2 "ends soon" mail.

## E1 – right after the quiz (same day)
**Subject:** Tavo bonusas laukia: {{offer}} 🎁  *(RU: «Твой бонус ждёт: {{offer}}»)*
**Preheader:** Parinkta pagal tai, ką mėgsti: {{pref_lt}}.  *(RU: «Подобрано по тому, что ты любишь»)*

> Labas!
> Tu pasakei, kad tau patinka **{{pref_lt}}** – todėl parinkome vieną pasiūlymą: **{{brand}} – {{offer}}**.
> Trumpai: įnašas {{min_deposit}}, {{wager}}, galioja {{expiry}}.
> {{#if pike}}Sveikinimo bonusas galioja 24 val. po registracijos.{{else}}Sąlygas ir galiojimą visada patikrink pas operatorių.{{/if}}
> **[Pasiimti bonusą]** → {{cta_url}}
> 18+. Lošimai gali sukelti priklausomybę. Žaisk atsakingai. Reklaminis turinys.

*RU-gloss:* Привет! Ты сказал(а), что тебе нравится {{pref}} — поэтому мы подобрали одно предложение: {{brand}} — {{offer}}. Кратко: взнос {{min_deposit}}, {{wager}}, срок {{expiry}}. [Если Pike: приветственный бонус действует 24 ч. после регистрации. Иначе: условия и срок всегда проверяй у оператора.] [Забрать бонус]. 18+, ответственная игра, рекламный контент.

## E2 – only for Pike (real 24h-after-registration window)
Do **not** send this email for Taboobet, Spinhub, Sweetsino or Hercules — they have no advertised deadline. Do **not** start a countdown from the landing visit or quote a clock time unless you actually know when the player registered.

**Subject:** Tavo Pike sveikinimo bonusas galioja 24 val. po registracijos  *(RU: «Твой приветственный бонус Pike действует 24 ч. после регистрации»)*
**Preheader:** Jei jau užsiregistravai – nepalik jo dulkėti.  *(RU: «Если уже зарегистрировался — не откладывай»)*

> Labas, tai Lucky 👋
> Primenu: sveikinimo bonusas **{{offer}}** (Pike Casino) galioja **24 val. po registracijos**.
> Jei jau pasiėmei – puiku, sėkmės! Jei dar ne – užtrunka minutę:
> **[Pasiimti bonusą]** → {{cta_url}}
> Trumpai: įnašas nuo 10 €. 20% atgal nuo pralaimėjimų (10% kasdien + 10% kas savaitę) gali atsiimti be peržaidimo.
> 18+. Žaisk atsakingai.

*RU-gloss:* Привет, это Лаки. Напоминаю: приветственный бонус Pike действует 24 часа после регистрации (не после визита на лендинг). Если уже забрал(а) — отлично. Если нет — это минута. Мин. взнос 10 €, кэшбек 20% без отыгрыша. 18+.

## E3 – day 3, different angle: "how it works" + safety + alternative
**Subject:** Nežinai, nuo ko pradėti? 3 paprasti žingsniai  *(RU: «Не знаешь, с чего начать? 3 простых шага»)*
**Preheader:** Be painiavos – ir su atsarginiu variantu.  *(RU: «Без путаницы — и с запасным вариантом»)*

> Labas,
> Daug kas dvejoja prieš pirmą įnašą – ir tai normalu. Štai kaip tai veikia:
> 1️⃣ Paspaudi nuorodą ir susikuri paskyrą.
> 2️⃣ Padarai įnašą {{min_deposit}} (žaisk tik tiek, kiek gali sau leisti).
> 3️⃣ Bonusas pritaikomas pagal sąlygas: {{wager}}.
> {{#if safety_net}}🛡️ Papildoma apsauga: **{{safety_net}}**.{{/if}}
> Netinka šis variantas? Štai antras pagal tavo atsakymus: **{{runner_up_brand}} – {{runner_up_offer}}** → {{runner_up_url}}
> **[Pasiimti bonusą]** → {{cta_url}}
> 18+. Lošimai gali sukelti priklausomybę. Nustatyk limitus ir žaisk atsakingai.

*RU-gloss:* Многие сомневаются перед первым депозитом — это нормально. Как это работает: 1) переходишь по ссылке и создаёшь аккаунт; 2) вносишь {{min_deposit}} (играй только на то, что можешь себе позволить); 3) бонус применяется по условиям: {{wager}}. [Если есть: дополнительная страховка: {{safety_net}}]. Не подходит этот вариант? Второй по твоим ответам: {{runner_up}}. 18+, ставь лимиты.
