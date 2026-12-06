# 🛒 Tu Compra — Supermarket & Grocery Shopping Lists for Home Assistant

**Tu Compra** ("My Shopping") is a **multi-store supermarket / grocery shopping
list** that runs **100% locally inside Home Assistant**. No cloud, no accounts,
no subscriptions: your lists live in your own HA instance, and your identity is
simply the Home Assistant user you are already logged in as.

It adds a **Tu Compra** panel to your Home Assistant sidebar, with a visual,
mobile-first interface designed for actually using it while walking around a
supermarket.

🔗 Live demo (browser only, no HA): https://maestrea76.github.io/ListaCompra/

---

## Screenshots

<!-- Absolute raw.githubusercontent URLs on purpose: HACS renders this README in
     its own frontend, outside the repository, where relative paths do not resolve. -->

<p align="center">
  <img src="https://raw.githubusercontent.com/maestrea76/ListaCompra/main/docs/images/sidebar.png" width="820" alt="Tu Compra running as a Home Assistant panel, with the store grid">
</p>

<p align="center"><em>It lives in your Home Assistant sidebar — no separate app, no login.</em></p>

<table>
  <tr>
    <td width="25%" align="center">
      <img src="https://raw.githubusercontent.com/maestrea76/ListaCompra/main/docs/images/stores.png" width="100%" alt="Store grid with pending counters">
    </td>
    <td width="25%" align="center">
      <img src="https://raw.githubusercontent.com/maestrea76/ListaCompra/main/docs/images/list.png" width="100%" alt="A store list grouped by section, with quantities and units">
    </td>
    <td width="25%" align="center">
      <img src="https://raw.githubusercontent.com/maestrea76/ListaCompra/main/docs/images/scan.png" width="100%" alt="Barcode scanner recognising a product">
    </td>
    <td width="25%" align="center">
      <img src="https://raw.githubusercontent.com/maestrea76/ListaCompra/main/docs/images/loyalty.png" width="100%" alt="Per-store settings, including its loyalty card">
    </td>
  </tr>
  <tr>
    <td align="center"><b>One list per store</b><br>Sorted by what's still pending</td>
    <td align="center"><b>Grouped by section</b><br>With quantities and units</td>
    <td align="center"><b>Scan a barcode</b><br>Straight onto the list</td>
    <td align="center"><b>Loyalty cards</b><br>Stored per store, offline</td>
  </tr>
</table>

---

## Why this instead of a plain to-do list?

A single flat shopping list breaks down the moment your shopping is spread
across several shops. Tu Compra is built around the way people really shop:

- **One list per store.** Milk goes on the supermarket list, screws go on the
  hardware store list, and each list only shows what belongs there.
- **A real product catalog.** Hundreds of pre-loaded products per country,
  organised by store type and section — you tap instead of typing.
- **Quantities and units.** Each item carries an amount and a unit
  (unit / kg / g / l / ml / pack / dozen / box), editable inline.
- **Learns your habits.** The products you add most often in a given store are
  surfaced first as "your usuals", so a weekly shop is a handful of taps.

## Key features

- 🌍 **Culture-aware catalog.** Stores and products adapt automatically to your
  Home Assistant language and country:
  - 🇪🇸 **Spain** — Eroski, Mercadona, Lidl, Día, Carrefour, Alcampo, BM…
  - 🇬🇧 **United Kingdom** — Tesco, Sainsbury's, Asda, Morrisons, Waitrose, Boots…
  - 🇦🇺 **Australia** — Woolworths, Coles, Aldi, IGA, Bunnings, Chemist Warehouse.
    English is not enough: it loads only when the Home Assistant country is **AU**.
  - 🇺🇸 **United States** — Walmart, Costco, Target, Kroger, Safeway, Trader Joe's…
  - 🇫🇷 **France** — Carrefour, Leclerc, Auchan, Intermarché, Monoprix…
  - 🇩🇪 **Germany** — Aldi, Lidl, Rewe, Edeka, Kaufland, dm…
  - 🇧🇷 **Brazil** — Pão de Açúcar, Assaí, Atacadão, Extra, Renner…
  - 🇹🇷 **Türkiye** — A101, BİM, ŞOK, Hakmar, the weekly Pazar and the usual specialist shops

  Amazon (online, with a product link on each item) and IKEA are in every catalog.
  
  Each locale ships genuinely local products (Marmite and Hobnobs for the UK,
  ranch and tater tots for the US, Comté and rillettes for France, Quark and
  Brezel for Germany, farofa and guaraná for Brazil), plus translated section
  names. A **flag** next to the theme switch shows the detected locale.
- 🏪 **Visual store editor.** Add, edit, reorder, hide or delete stores from the
  UI. Upload your own photo for a store, or use the built-in colour badges.
- 🔍 **Fuzzy search.** Accent-insensitive and typo-tolerant: "platano" finds
  "Plátano", "detrgente" finds "Detergente". If a product doesn't exist, press
  **Enter** to create it on the fly.
- 📷 **Scan product barcodes.** Scan an item (or the empty carton in your
  kitchen) and it goes straight on the list. Optionally the name is filled in
  for you (see [product lookup](#optional-product-lookup-by-barcode)). Own-brand
  products can be marked **"only in this store"**, so Hacendado doesn't show up
  in your Tesco list.
- 🎟️ **Loyalty cards.** Store each shop's card (QR or barcode) and show it
  full-screen at the till. Scan it with the camera or type the number — the
  format is detected automatically.
- 📋 **All items.** One screen lists what is still to buy across every store,
  grouped by section, by shop, or A–Z.
- 📝 **Notes.** Hold a line to add a note for this shop. The note is not copied
  the next time you add the same product.
- 🔗 **Product link.** On an online store (Amazon in every catalog) a line can
  keep the product page. The link opens in a new tab.
- 🗣️ **Voice input via Assist.** Say what you need and it lands in the right
  store's list automatically (see [Voice](#voice-input-with-assist)).
- 👥 **Personal and shared lists.** Keep your own list, or share a household
  list between several Home Assistant users.
- 🔒 **Fully local.** Data is stored in your Home Assistant (`.storage`), never
  sent anywhere else. Works offline and re-syncs when HA is reachable again.
- 🌙 **Light / dark theme**, mobile-first, large tap targets.

---

## Installation (HACS)

1. In **HACS** → ⋮ menu → **Custom repositories**, add
   `https://github.com/maestrea76/ListaCompra` with category **Integration**.
2. Install **Tu Compra** and **restart** Home Assistant.
3. Add this line to your `configuration.yaml`:

   ```yaml
   tucompra:
   ```

4. Restart Home Assistant again.
5. **Tu Compra** now appears in your sidebar.

That's the whole setup — there is nothing else to configure. No account, no API
key, no passphrase.

### Optional: product lookup by barcode

Scanning barcodes **works out of the box** — you scan, and you type the product
name yourself. What is **optional** is having that name **filled in
automatically**, because that is the only thing in the whole app that needs an
internet request.

By default Tu Compra makes **zero outbound requests**. To enable the lookup, add
`product_lookup` under `tucompra:` in your `configuration.yaml`:

```yaml
tucompra:
  product_lookup: true
```

Then restart Home Assistant.

When enabled, scanning a barcode asks **Open Food Facts** (a free, open,
collaborative food database — no API key, no account) for the product name. The
request is made **by Home Assistant, not by your browser**, and every result is
**cached** locally, so each product is looked up only once. **Only the barcode is
sent** — nothing that identifies you.

You always confirm the name and the section before anything is added, and you can
tick **"Only in this store"** for own-brand products (Hacendado, Eroski Basic,
Tesco Everyday Value…) so they don't show up in your other supermarkets.

Coverage is mostly **food** and strongest in Europe; if a product isn't found,
just type the name.

> **Note:** barcode scanning uses the browser's native `BarcodeDetector`, which
> exists in **Chrome/Edge** (Android and desktop) but **not in Safari/iOS or
> Firefox**. On those, type the number instead.

> **Requirements:** Home Assistant **2024.7+**. For the integration icon to be
> displayed, Home Assistant **2026.3+** is required (local brand images).

---

## How it works

The panel is served by your own Home Assistant instance and authenticates as the
HA user who is currently logged in:

- Your **identity** is your Home Assistant user, mapped to the matching
  `person.` entity (for your display name and picture). There is **no login and
  no passphrase** inside the app — if you can open Home Assistant, you are in.
- Your lists are stored **inside Home Assistant** (`.storage/tucompra`) and are
  included in your regular Home Assistant backups.
- Every device keeps a **local copy** and syncs against Home Assistant (periodic
  pull, push on edit), reconciling by timestamp. You can keep ticking items off
  **offline** in the shop; it syncs as soon as HA is reachable again.
- Nothing is sent to any external service. There are no third-party
  dependencies, no telemetry and no cloud account.

### Personal and shared lists

- Every user automatically gets a **personal list**.
- A Home Assistant **administrator** can create **shared lists** (e.g. "Home"),
  give them a name and pick members from the household's `person.` entities.
  Sharing gives members access to the whole list account: stores, custom
  products and items.
- If you are a member of a shared list, it becomes your **default** list — the
  household list is what you normally want when you open the app.
- Switch between your lists from the sync panel (the status chip under your
  name).

---

## Voice input with Assist

The integration exposes a **`tucompra.add_item`** service that adds a product
**by name** and **routes it to the correct store automatically**:

1. It recognises the product with fuzzy search across the catalog **of your Home
   Assistant language** — say "nappies", "diapers", "couches" or "pañales"
   depending on where you are, not the Spanish name.
2. From the product it derives the **store type** (milk → supermarket, chops →
   butcher, ibuprofen → pharmacy…).
3. It puts the item in your **default store** for that type.
4. If it cannot decide (unknown product, or several stores of that type with no
   default), the item goes to the **"📥 To sort"** tray, where one tap (the ↪
   button) sends it to the right store.

You never have to say the store out loud — the product itself implies it.

### Default stores

If you have several shops of the same type (three supermarkets, say), open the
**🎯 button** in the header and choose which one is the default for each type.
Types with a single store are resolved automatically.

### Testing the service

Home Assistant → **Developer tools → Actions**:

```yaml
action: tucompra.add_item
data:
  name: milk
  quantity: 2
```

### Wiring it to Assist

Add an intent to `configuration.yaml`:

```yaml
intent_script:
  AddShoppingItem:
    action:
      - action: tucompra.add_item
        data:
          name: "{{ item }}"
        response_variable: result
    speech:
      # `action_response` (not `result`) is the variable the speech template
      # sees — that is how Home Assistant exposes what the action returned.
      #
      # Say back the product that ACTUALLY matched, not what you dictated. Ask
      # for "bread" and the catalog may hold "Wholemeal bread": echoing your own
      # words would hide the mismatch until you are at the shop.
      text: >-
        {% if action_response.ambiguous %}
          Added {{ action_response.product_name }}. I also found {{ action_response.alternatives | join(', ') }}.
        {% else %}
          Added {{ action_response.product_name }} to the list.
        {% endif %}
```

`tucompra.add_item` returns:

| Field | Meaning |
|---|---|
| `product_name` | The product that **actually matched**. May differ from what you said |
| `alternatives` | Other products that also matched, best first |
| `ambiguous` | `true` when there was more than one candidate |
| `classified` | `false` when it went to the **📥 To sort** tray |

Home Assistant's custom intents cannot hold a back-and-forth conversation (they
answer once and finish), so Tu Compra cannot ask *"did you mean X or Y?"* and act
on your reply. Saying the matched name out loud is the closest thing: you hear
the mistake immediately instead of finding it at the till.

And create `custom_sentences/en/tucompra.yaml` in your config folder:

```yaml
language: "en"
intents:
  AddShoppingItem:
    data:
      - sentences:
          - "(add|put) {item} to the (list|shopping list)"
          - "(add|put) {item} on the (list|shopping list)"
lists:
  item:
    wildcard: true
```

Restart Home Assistant, then say or type in Assist:

> *"add milk to the shopping list"*

Use the name as it is called **where you live**: the catalog follows your Home
Assistant language, so a UK instance knows "toilet roll" and a US one "toilet
paper".

> ⚠️ **Custom sentences are only understood by the "Home Assistant" conversation
> agent.** If you use an LLM agent (Gemini, ChatGPT…), either switch the agent to
> "Home Assistant" in the Assist dialog, or enable **"Prefer handling commands
> locally"** in that assistant's settings.

## Grok Bot

The shopping list belongs to one Bot in the [Grok Bot](https://x.ai/bot) app,
next to the other Bots on the account. There is no xAI API key. Grok is the
Bot. A small program on the Bot's computer only calls Home Assistant.

Hand this to whoever creates the Bot. App download and first Bot:
<https://docs.x.ai/grok-bot/get-started>.

### Create the Bot

1. In the Grok Bot app, choose **New → Create new Bot**.
2. Name: **Compra**.
3. Description: `Llevo la lista de la compra de casa. Añado, miro qué falta, anoto y marco comprado.`
4. Open `tools/grok-bot/compra.md` in this repo
   (<https://github.com/maestrea76/ListaCompra/blob/main/tools/grok-bot/compra.md>)
   and tell the Bot: *guarda este texto como skill «Lista de la compra»*.
   Also upload that file on the Bot's **Files** card so the text stays with it.

To let the whole household use the same setup, publish it as a Team Bot from
its **Share** menu. Each person still has their own chat.
<https://docs.x.ai/grok-bot/team-bots>

### Two secrets, no API key

On the Bot, **Setup → Secrets**. Names are exact:

| Secret | Value |
|---|---|
| `TUCOMPRA_URL` | HTTPS on port 443, with no port in the address. A Nabu Casa URL already fits. |
| `TUCOMPRA_TOKEN` | A long-lived access token. |

`TUCOMPRA_URL` has to be HTTPS on port 443, with no explicit port. A Nabu Casa
URL already meets that. `https://the-name:8123` does not reach the Bot, even
when that port is published.

Home Assistant can keep listening on 8123. On the router, public TCP 443 is
forwarded to that host on port 8123. The certificate has to be valid for that
name.

In Home Assistant, leave the external URL as `https://the-name`, without
`:8123`. When the external URL includes 8123, the interface asks again for a
port the Bot cannot open.

Port 8123 can stay published for the browser at home. The Bot secret does not
use it.

The private network in the Grok Bot docs is another path (the desktop app, or
Enterprise Team Setup) for a service that is not on the internet. It is not
the setup for this program.
<https://docs.x.ai/grok-bot/private-networks>

Create the token while signed in as the user who should see the list:

1. Bottom left, the name → **Profile**.
2. **Security**.
3. **Long-lived access tokens** → **Create token**. Name it `bot compra`.
4. Copy it on that screen. Home Assistant does not show it again.

Paste it into the secret field, not into the chat. The skill tells the Bot to
refer to the secrets by name. It must not write them into a file.

### The program the Bot runs

One file, standard-library Python 3. The skill downloads it on the first run.
The same file in the repo is `tools/tucompra.py`:

<https://github.com/maestrea76/ListaCompra/blob/main/tools/tucompra.py>

```bash
curl -fsSL -o "$HOME/tucompra.py" \
  https://raw.githubusercontent.com/maestrea76/ListaCompra/main/tools/tucompra.py
```

Tu Compra must be **0.3.60** or newer, and Home Assistant restarted. This
version reuses an existing product when the spoken name starts with it, and
adds `find`. 0.3.59 removes a line, changes the quantity, unmarks, moves
between stores, clears bought items and saves a product link. 0.3.58 can add,
list, mark and note. Older releases can only add an item.

Before `add`, the Bot runs `find` with the words the person said. When
`reuse` is a name, `add` uses that existing product, so the line keeps its
emoji or photo. "tomate fresco" reuses "Tomate" when that product is already
there. When `reuse` is empty and `products` lists several names, the Bot asks
which one and does not invent another.

When the house has a shared list, the command writes there. Otherwise it
writes the personal list of the Home Assistant user who owns the token.

### How to talk to it

Open the **Compra** chat, or mention that Bot in the group with the chief of
staff:

- `añade dos leches en Amazon`
- `qué falta`
- `anota en la leche que sea semidesnatada`
- `marca la leche como comprada`
- `quita la leche`
- `que sean 2 litros`
- `la leche no la he comprado`
- `pásala a Eroski`
- `borra lo que ya está marcado`
- `el aceite es este enlace`

If two products or two stores match, the Bot asks which one. Saying a product
that is already pending increases that line. Clearing bought items asks first
and leaves everything still to buy. The line shows up in the Tu Compra panel.
Paying or placing the Amazon order is out of scope: the Bot only updates the list.

| Action | What it does |
|---|---|
| `tucompra.add_item` | Adds a product. If that product is already pending, adds to its quantity. Optional `store` ("Amazon") and `note`. |
| `tucompra.list_pending` | What is still to buy. Optional `store`. |
| `tucompra.mark_done` | Marks the matching pending line as bought. |
| `tucompra.set_note` | Sets the note on that line. An empty note clears it. |
| `tucompra.remove_item` | Deletes one line. Does not empty the list. |
| `tucompra.set_qty` | Sets the quantity (`quantity`) or adds to it (`delta`). Optional `unit`. |
| `tucompra.mark_pending` | Puts a bought line back on the list. |
| `tucompra.move_item` | Moves a pending line. `to_store` is the destination. |
| `tucompra.clear_done` | Without `confirm`, lists bought lines. With `confirm: true`, removes only those. |
| `tucompra.set_url` | Sets the product link on an online store. An empty URL clears it. |

---

## The catalog

Products are organised as **Store type → Section → Product**, and every section
ends with an "Other" entry for flexibility.

The **Spanish catalog is the deepest** (~1,300 products), covering supermarket
sections in detail (produce, butcher, fishmonger, dairy, deli, pantry, frozen,
drinks — including ~55 wines by origin — snacks, breakfast, hygiene, baby, pets,
cleaning, bakery) plus specialised shops: butcher, fishmonger, bakery, pharmacy,
perfumery, hardware, clothing, home, shopping centre, delicatessen, herbalist.
It has a strong Basque Country / Spanish flavour (txuleta, kokotxas, txakoli,
idiazabal, perretxikos, jamón ibérico, turrón de Jijona…).

The **UK, US, French, German and Brazilian catalogs** ship 245–390 curated
products each, covering the full weekly shop across every supermarket section.
They keep growing — and in any case the fuzzy search plus "press Enter to
create" means nothing is ever blocked by a missing product.

## 0.3.63

- **Australia.** English with country AU loads its own catalog, not the British
  one: Woolworths, Coles, Aldi, IGA, Bunnings, Chemist Warehouse and the usual
  specialist shops, with a basket as broad as the Spanish one (capsicum, mince,
  prawns, nappies, Vegemite, Weet-Bix). An install that was already on the UK
  catalog switches on the next start. Lists and products you created stay.
- **Other.** The catch-all section stays last in every language. Its id ends in
  `-otros`; the label can be Other, Autres, and so on. An item the voice does
  not recognise is created in that section and goes to the **📥 To sort** tray.
- **Store routing.** The default store has to be of the product's type and
  enabled. A product that belongs to one store is not sent to another shop when
  that store is missing or switched off: it stays unassigned, in the tray.
- **Voice.** A match that is only spare letters in order is ignored. A real
  match is still used. When several names tie, Assist still hears the shortest
  one plus the alternatives, because it cannot ask a follow-up question.
- **Barcode scanner.** The native detector is used when it reports the formats
  we scan. If it does not, or its constructor fails, scanning continues with
  the bundled WASM reader.
- **Open Food Facts.** The filled-in name follows the catalog locale
  (`product_name_en`, `_es`, and the rest) and otherwise the generic
  `product_name`. A cached name from before this version is looked up again.

---

## Roadmap

- [x] Extensive catalog with typical products
- [x] Visual store editor (create / edit / delete)
- [x] Custom photo upload for stores
- [x] Local Home Assistant integration (HACS): API + panel + shared lists
- [x] Culture-aware catalog by HA language (🇪🇸🇬🇧🇺🇸🇫🇷🇩🇪🇧🇷🇹🇷) + SVG flag
- [x] Voice via Assist: `tucompra.add_item` service with automatic store routing
- [x] Bot de Grok Bot: skill `tools/grok-bot/compra.md` y cliente `tools/tucompra.py`
- [x] All-items view, a note on each line, and a product link on online stores
- [x] "To sort" tray with one-tap triage to the right store
- [x] Integration icon bundled (shown on install)
- [x] Button to open the HA sidebar from the panel
- [x] Loyalty cards per store (scan, show full-screen at the till)
- [x] Add products by scanning their barcode (optional Open Food Facts lookup)
- [x] Own-brand products restricted to a single store
- [ ] Config flow (set up from the HA UI, no `configuration.yaml`)
- [ ] `todo.*` entities (native HA To-do card)
- [ ] Visual editor for catalog products
- [ ] Custom photo per product
- [ ] PWA with service worker + true offline
- [ ] "Shopping route" mode (order items by aisle)

---

# 🇪🇸 Español

**Tu Compra** es una aplicación de **listas de la compra multi-tienda** que
funciona **100% en local dentro de Home Assistant**. Sin nube, sin cuentas y sin
suscripciones: los datos viven en tu propio HA y tu identidad es simplemente el
usuario de Home Assistant con el que ya has entrado.

El catálogo se **adapta a la cultura** según el idioma de HA (🇪🇸🇬🇧🇺🇸🇫🇷🇩🇪🇧🇷🇹🇷).
Amazon (tienda online, con enlace de producto) e IKEA están en todos los idiomas.
El seed español es el más completo (~1.300 productos), con fuerte sabor de
**Euskadi / País Vasco** (txuleta, kokotxas, txakoli, idiazabal, perretxikos…) y
del resto de España (jamón ibérico, fabes, turrón de Jijona…).

## Capturas

<table>
  <tr>
    <td width="25%" align="center">
      <img src="https://raw.githubusercontent.com/maestrea76/ListaCompra/main/docs/images/stores.png" width="100%" alt="Rejilla de tiendas con contador de pendientes">
    </td>
    <td width="25%" align="center">
      <img src="https://raw.githubusercontent.com/maestrea76/ListaCompra/main/docs/images/list.png" width="100%" alt="Lista de una tienda agrupada por secciones, con cantidades y unidades">
    </td>
    <td width="25%" align="center">
      <img src="https://raw.githubusercontent.com/maestrea76/ListaCompra/main/docs/images/scan.png" width="100%" alt="El escáner reconociendo un producto por su código de barras">
    </td>
    <td width="25%" align="center">
      <img src="https://raw.githubusercontent.com/maestrea76/ListaCompra/main/docs/images/loyalty.png" width="100%" alt="Ajustes de una tienda, con su tarjeta de fidelización">
    </td>
  </tr>
  <tr>
    <td align="center"><b>Una lista por tienda</b><br>Ordenadas por lo que falta</td>
    <td align="center"><b>Agrupada por secciones</b><br>Con cantidades y unidades</td>
    <td align="center"><b>Escanea el código</b><br>Directo a la lista</td>
    <td align="center"><b>Tarjetas de fidelización</b><br>Por tienda y sin nube</td>
  </tr>
</table>

## Características principales

- 🌍 **Multi-cultura**: tiendas y productos según el idioma/país de HA
  (Eroski/Mercadona, Tesco, Walmart, Carrefour, Aldi, Pão de Açúcar…), con
  secciones traducidas y una **bandera** junto al selector de tema.
  Australia comparte el inglés con Reino Unido y solo entra con idioma inglés
  y país **AU** (Woolworths, Coles, Aldi, IGA, Bunnings, Chemist Warehouse).
- 🏪 **Editor visual de tiendas**: crear, editar, ocultar, borrar y foto propia.
- 🔍 **Búsqueda difusa**: sin acentos y tolerante a erratas. Si no existe,
  **Enter** crea el producto.
- 📷 **Escanear códigos de barras**: escanea un producto (o el envase vacío de la
  cocina) y va directo a la lista. Opcionalmente el nombre se rellena solo (ver
  [búsqueda por código](#opcional-buscar-productos-por-código-de-barras)). Las
  marcas propias se pueden marcar **"solo en esta tienda"**, para que un
  Hacendado no aparezca en tu lista de Eroski.
- 🎟️ **Tarjetas de fidelización**: guarda la tarjeta de cada tienda (QR o código
  de barras) y muéstrala a pantalla completa en caja. Escanéala con la cámara o
  escribe el número — el formato se detecta solo.
- 📋 **Todos los artículos.** Una pantalla junta lo que falta en todas las
  tiendas, por sección, por tienda o de la A a la Z.
- 📝 **Notas.** Mantén pulsada una línea para anotar esta compra. La nota no se
  copia la próxima vez que añades el mismo producto.
- 🔗 **Enlace de producto.** En una tienda online (Amazon en todos los idiomas)
  la línea puede guardar la ficha. El enlace se abre en una pestaña nueva.
- 🗣️ **Voz con Assist**: `tucompra.add_item` reconoce el producto, deduce su tipo
  de tienda y lo coloca en la **tienda por defecto** (botón 🎯). Si duda, va a la
  bandeja **"📥 Por clasificar"** y lo recolocas con el botón ↪.
- 👥 **Listas personales y compartidas** entre usuarios de HA (las compartidas
  las crea un **administrador**; si perteneces a una, es tu lista por defecto).
- 🔒 **Todo local**: los datos viven en `.storage` de tu HA y entran en tus
  backups. Funciona offline y sincroniza al recuperar HA.
- 🌙 **Tema claro/oscuro**, mobile-first.

## 0.3.63

- **Australia.** Inglés con país AU carga su propio catálogo, no el británico:
  Woolworths, Coles, Aldi, IGA, Bunnings, Chemist Warehouse y los especialistas
  de siempre, con una cesta tan amplia como la española (capsicum, mince,
  prawns, nappies, Vegemite, Weet-Bix). Una instalación que ya estaba en el
  catálogo del Reino Unido cambia en el siguiente arranque. Las listas y los
  productos creados por el usuario se quedan.
- **Otros.** La sección comodín queda la última en cualquier idioma. El id
  termina en `-otros`; el nombre visible puede ser Other, Autres, etc. Lo que
  la voz no reconoce se crea en esa sección y va a la bandeja **📥 Por clasificar**.
- **Enrutado.** La tienda por defecto tiene que ser del tipo del producto y
  estar activa. Un producto exclusivo de una tienda no salta a otra si esa
  tienda no está o está apagada: se queda sin asignar, en la bandeja.
- **Voz.** Un acierto que solo son letras sueltas en orden se ignora. Un acierto
  de verdad se sigue usando. Si varios nombres empatan, Assist oye el más corto
  y las alternativas, porque no puede repreguntar.
- **Escáner.** El detector nativo se usa cuando declara los formatos que
  leemos. Si no los trae, o el constructor falla, el escaneo sigue con el
  lector WASM que ya va empaquetado.
- **Open Food Facts.** El nombre rellenado sigue el locale del catálogo
  (`product_name_en`, `_es`, y el resto) y, si no hay, el `product_name`
  genérico. Un nombre cacheado de antes de esta versión se vuelve a pedir.

## Instalación (HACS)

1. HACS → ⋮ → **Repositorios personalizados**: añade
   `https://github.com/maestrea76/ListaCompra` como **Integración**.
2. Instala **Tu Compra** y **reinicia** Home Assistant.
3. Añade a `configuration.yaml`:

   ```yaml
   tucompra:
   ```

4. Reinicia otra vez. Aparecerá **Tu Compra** en la barra lateral.

No hay nada más que configurar: ni cuenta, ni API key, ni passphrase.

### Opcional: buscar productos por código de barras

Escanear códigos **funciona de serie** — escaneas y escribes tú el nombre. Lo
**opcional** es que ese nombre **se rellene solo**, porque es lo único de toda la
app que necesita una petición a internet.

Por defecto la app **no hace ninguna petición externa**. Para activar la
búsqueda, añade `product_lookup` bajo `tucompra:` en tu `configuration.yaml`:

```yaml
tucompra:
  product_lookup: true
```

Y reinicia Home Assistant.

Con esto, al escanear se consulta **Open Food Facts** (base abierta y gratuita,
sin API key ni cuenta). La petición la hace **Home Assistant, no tu navegador**, y
el resultado se **cachea** en local: cada producto se consulta una sola vez. **Solo
se envía el código de barras**, nada que te identifique.

Siempre confirmas el nombre y la sección antes de añadir nada, y puedes marcar
**"Solo en esta tienda"** para marcas propias (Hacendado, Eroski Basic…) y que no
aparezcan en tus otros supermercados.

La cobertura es sobre todo de **alimentación** y mejor en Europa; si no lo
encuentra, escribes el nombre.

> **Nota:** el escaneo usa `BarcodeDetector`, la API nativa del navegador, que
> existe en **Chrome/Edge** (Android y escritorio) pero **no en Safari/iOS ni
> Firefox**. Ahí se escribe el número a mano.

> **Requisitos:** Home Assistant **2024.7+**. Para que se vea el icono de la
> integración hace falta **2026.3+**.

## Voz con Assist

En `configuration.yaml`:

```yaml
intent_script:
  AddShoppingItem:
    action:
      - action: tucompra.add_item
        data:
          name: "{{ item }}"
        response_variable: result
    speech:
      # La variable que ve `speech` es `action_response`, no la de
      # `response_variable`: así expone HA lo que devolvió la acción.
      #
      # Dice el producto que REALMENTE casó, no lo que dictaste. Si pides "pan"
      # y el catálogo tiene varios, repetir tus palabras te ocultaría el fallo
      # hasta que estuvieras en la tienda.
      text: >-
        {% if action_response.ambiguous %}
          Añadido {{ action_response.product_name }}. También encontré {{ action_response.alternatives | join(', ') }}.
        {% else %}
          Añadido {{ action_response.product_name }} a la lista.
        {% endif %}
```

`tucompra.add_item` devuelve:

| Campo | Qué es |
|---|---|
| `product_name` | El producto que **casó de verdad**. Puede no ser lo que dijiste |
| `alternatives` | Otros que también casaban, del más probable al menos |
| `ambiguous` | `true` si había más de un candidato |
| `classified` | `false` si acabó en la bandeja **📥 Por clasificar** |

Los intents propios de Home Assistant **no mantienen conversación** (responden una
vez y terminan), así que Tu Compra no puede repreguntar *"¿querías X o Y?"* y
actuar según contestes. Decir en voz alta el nombre que casó es lo más cerca que
se puede estar: te enteras del error en el momento y no en la caja.

Y en `custom_sentences/es/tucompra.yaml`:

```yaml
language: "es"
intents:
  AddShoppingItem:
    data:
      - sentences:
          - "(añade|agrega|apunta|pon|mete) {item} a la (lista|compra|lista de la compra)"
          - "(añade|agrega|apunta|pon|mete) {item} en la (lista|compra|lista de la compra)"
lists:
  item:
    wildcard: true
```

Reinicia HA y di: *"añade papel higiénico a la compra"*.

> ⚠️ Las `custom_sentences` solo las reconoce el agente **"Home Assistant"**. Con
> un agente LLM (Gemini, ChatGPT…), cámbialo a "Home Assistant" o activa
> **"Preferir gestionar comandos localmente"**.

## Bot de Grok Bot

La lista la lleva un Bot de la app [Grok Bot](https://x.ai/bot), al lado del
resto de Bots de la cuenta. No hay clave de la API de xAI. Grok es el Bot. Un
programa pequeño en su ordenador solo llama a Home Assistant.

Esto se le puede pasar a quien cree el Bot. La app y el primer Bot:
<https://docs.x.ai/grok-bot/get-started>.

### Crear el Bot

1. En la app de Grok Bot, **New → Create new Bot**.
2. Nombre: **Compra**.
3. Descripción: `Llevo la lista de la compra de casa. Añado, miro qué falta, anoto y marco comprado.`
4. Abre `tools/grok-bot/compra.md` en este repo
   (<https://github.com/maestrea76/ListaCompra/blob/main/tools/grok-bot/compra.md>)
   y dile al Bot: *guarda este texto como skill «Lista de la compra»*.
   Súbelo también en la tarjeta **Files** del Bot para que el texto se quede.

Si toda la casa debe usar el mismo oficio, publícalo como Team Bot desde el
menú **Share**. Cada persona sigue teniendo su chat.
<https://docs.x.ai/grok-bot/team-bots>

### Dos secretos, sin clave de API

En el Bot, **Setup → Secrets**. Los nombres son exactos:

| Secreto | Valor |
|---|---|
| `TUCOMPRA_URL` | HTTPS en el puerto 443, sin puerto en la dirección. Una URL de Nabu Casa ya cumple. |
| `TUCOMPRA_TOKEN` | Un token de acceso de larga duración. |

`TUCOMPRA_URL` tiene que ser HTTPS en el puerto 443, sin puerto explícito.
Una URL de Nabu Casa ya cumple. `https://el-nombre:8123` no llega desde el
Bot aunque el puerto esté publicado.

Home Assistant puede seguir escuchando en el 8123. En el router, el TCP 443
público se reenvía a ese host, puerto 8123. El certificado tiene que ser
válido para ese nombre.

En Home Assistant, la URL externa se deja en `https://el-nombre`, sin
`:8123`. Si la URL externa lleva el 8123, la interfaz vuelve a pedir un
puerto que el Bot no puede abrir.

El 8123 puede seguir publicado para el navegador de casa. El secreto del Bot
no lo usa.

La red privada de la documentación de Grok Bot es otro camino (el escritorio,
o el Team Setup de Enterprise) para un servicio que no está en internet. No
es la configuración de este programa.
<https://docs.x.ai/grok-bot/private-networks>

El token se crea con la sesión del usuario que debe ver la lista:

1. Abajo a la izquierda, el nombre → **Perfil**.
2. **Seguridad**.
3. **Tokens de acceso de larga duración** → **Crear token**. Un nombre,
   `bot compra`.
4. Cópialo en esa pantalla. Home Assistant no lo vuelve a enseñar.

Se pega en el campo del secreto, no en el chat. La skill le dice al Bot que
use los secretos por su nombre y que no los escriba en un archivo.

### El programa que ejecuta el Bot

Un archivo, Python 3 de la biblioteca estándar. La skill lo descarga la
primera vez. En el repo es `tools/tucompra.py`:

<https://github.com/maestrea76/ListaCompra/blob/main/tools/tucompra.py>

```bash
curl -fsSL -o "$HOME/tucompra.py" \
  https://raw.githubusercontent.com/maestrea76/ListaCompra/main/tools/tucompra.py
```

Tu Compra tiene que ser la **0.3.60** o posterior, y Home Assistant tiene que
estar reiniciado. Esta versión reutiliza un producto que ya existe cuando lo
dicho empieza por su nombre, y añade `find`. La 0.3.59 quita una línea, cambia
la cantidad, desmarca, mueve de tienda, limpia comprados y guarda el enlace.
La 0.3.58 añade, lista, marca y anota. En versiones anteriores solo se puede
añadir un producto.

Antes del `add`, el Bot ejecuta `find` con las palabras que han dicho. Si
`reuse` trae un nombre, el `add` usa ese producto, y la línea se queda con
su emoji o su foto. "tomate fresco" reutiliza "Tomate" cuando ese producto
ya existe. Si `reuse` viene vacío y `products` lista varios nombres, el Bot
pregunta cuál y no inventa otro.

Si la casa tiene lista compartida, el comando escribe en esa. Si no, en la
lista personal del usuario de Home Assistant dueño del token.

### Cómo se le habla

Se abre el chat de **Compra**, o se menciona a ese Bot en el grupo con el jefe
de gabinete:

- `añade dos leches en Amazon`
- `qué falta`
- `anota en la leche que sea semidesnatada`
- `marca la leche como comprada`
- `quita la leche`
- `que sean 2 litros`
- `la leche no la he comprado`
- `pásala a Eroski`
- `borra lo que ya está marcado`
- `el aceite es este enlace`

Si casan dos productos o dos tiendas, el Bot pregunta cuál. Repetir un
producto que ya está pendiente suma en esa línea. Limpiar comprados pregunta
antes y deja lo que falta. La línea aparece en el panel de Tu Compra. Pagar o
hacer el pedido en Amazon queda fuera: el Bot solo actualiza la lista.

| Acción | Qué hace |
|---|---|
| `tucompra.add_item` | Añade un producto. Si ya está pendiente, suma la cantidad. `store` ("Amazon") y `note` son opcionales. |
| `tucompra.list_pending` | Lo que falta por comprar. `store` es opcional. |
| `tucompra.mark_done` | Marca comprado el pendiente que casa con el nombre. |
| `tucompra.set_note` | Pone la nota en esa línea. Una nota vacía la borra. |
| `tucompra.remove_item` | Borra una sola línea. No vacía la lista. |
| `tucompra.set_qty` | Fija la cantidad (`quantity`) o la incrementa (`delta`). `unit` es opcional. |
| `tucompra.mark_pending` | Devuelve un comprado a pendiente. |
| `tucompra.move_item` | Mueve un pendiente. `to_store` es la tienda destino. |
| `tucompra.clear_done` | Sin `confirm` lista los comprados. Con `confirm: true` borra solo esos. |
| `tucompra.set_url` | Pone el enlace en una tienda online. Una URL vacía lo borra. |

---

## License

MIT
