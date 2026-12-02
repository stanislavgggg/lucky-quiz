# 3-email follow-up – DRAFT (nothing sent, nothing scheduled)
Merge fields: `{{brand}}`, `{{offer}}` (plain-words headline from the quiz), `{{pref_lt}}` (what they like: slotai / live kazino / nemokami sukimai / cashback), `{{min_deposit}}`, `{{wager}}`, `{{expiry}}`, `{{cta_url}}` (same tracker + `eid`), `{{runner_up_brand}}`, `{{runner_up_offer}}`.
Rule: the "ends soon" claim in email 2 may only be sent if the offer/our window really ends; use the real deadline, never fake urgency. All terms = real values from Kasparis (see README placeholders).

## E1 – right after the quiz (same day)
**Subject:** Tavo bonusas laukia: {{offer}} 🎁  *(RU: «Твой бонус ждёт: {{offer}}»)*
**Preheader:** Parinkta pagal tai, ką mėgsti: {{pref_lt}}.  *(RU: «Подобрано по тому, что ты любишь»)*

> Labas!
> Tu pasakei, kad tau patinka **{{pref_lt}}** – todėl parinkome vieną pasiūlymą: **{{brand}} – {{offer}}**.
> Trumpai: įnašas {{min_deposit}}, {{wager}}, galioja {{expiry}}.
> Šis pasiūlymas tau rezervuotas 24 val.
> **[Pasiimti bonusą]** → {{cta_url}}
> 18+. Lošimai gali sukelti priklausomybę. Žaisk atsakingai. Reklaminis turinys.

*RU-gloss:* Привет! Ты сказал(а), что любишь {{pref}} — поэтому мы подобрали одно предложение: {{brand}} — {{offer}}. Простыми словами: взнос {{min_deposit}}, отыгрыш {{wager}}, действует {{expiry}}. Предложение зарезервировано за тобой на 24 ч. [Забрать бонус]. 18+, ответственная игра, рекламный контент.

## E2 – next day, before the window ends (only with a real deadline)
**Subject:** Dar kelios valandos – tavo bonusas {{brand}}  *(RU: «Ещё несколько часов — твой бонус {{brand}}»)*
**Preheader:** Nepraleisk to, ką mes tau parinkome.  *(RU: «Не упусти подобранное для тебя»)*

> Labas, tai Lucky 👋
> Primenu: tavo pasiūlymas **{{offer}}** ({{brand}}) galioja iki **{{deadline_local}}**.
> Jei jau pasiėmei – puiku, sėkmės! Jei dar ne – užtrunka minutę:
> **[Pasiimti bonusą]** → {{cta_url}}
> Sąlygos paprastos: {{min_deposit}}, {{wager}}.
> 18+. Žaisk atsakingai.

*RU-gloss:* Привет, это Лаки. Напоминаю: твоё предложение действует до {{deadline}}. Если уже забрал(а) — отлично. Если нет — это минута. Условия простые: ... 18+.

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
