# CodeDocuGen – Kódbázis Dokumentáció Generátor (Gem)

**Készítette:** Rittlinger Bálint | **Neptun-kód:** GKZO05  
**Feladat azonosítója:** 1. – Kódbázis dokumentáció készítése  
**Tárgy:** Prompt Engineering (BME)  
**Projekt típusa:** Egyedi Gemini Gem fejlesztése  
**Cél:** Nyers forráskódból automatizált, strukturált fejlesztői dokumentáció generálása

---

## Tartalomjegyzék

1. [A feladat célja](#1-a-feladat-célja)
2. [A Gem konfigurációja](#2-a-gem-konfigurációja)
3. [Prompt Engineering – Iterációk](#3-prompt-engineering--iterációk)
   - [1. Iteráció – Alap prompt](#31-iteráció--alap-prompt)
   - [2. Iteráció – Szerepkör és formátum](#32-iteráció--szerepkör-és-formátum)
   - [3. Iteráció – Végleges System Prompt](#33-iteráció--végleges-system-prompt)
4. [Tesztelés és Validáció](#4-tesztelés-és-validáció)
   - [A. Teszteset – Egyszerű függvény](#a-teszteset--egyszerű-függvény-calculate_discount)
   - [B. Teszteset – Összetett többosztályos kódbázis](#b-teszteset--összetett-többosztályos-kódbázis)
   - [Összehasonlítás és technikák](#összehasonlítás-és-technikák)
5. [A dokumentáció elkészítése – AI-asszisztens párbeszéd](#5-a-dokumentáció-elkészítése--ai-asszisztens-párbeszéd)
6. [Összegzés](#6-összegzés)

---

## 1. A feladat célja

A projekt célja egy olyan egyedi nyelvi modell (**Gem**) létrehozása, amely képes nyers forráskód alapján automatizált, szabványosított és könnyen olvasható fejlesztői dokumentációt készíteni.

A megoldás felgyorsítja a fejlesztési folyamatot azáltal, hogy a programozókról leveszi a dokumentálás adminisztratív terhét, és egy következetes, professzionális formátumot garantál minden esetben.

---

## 2. A Gem konfigurációja

A Gem a Google Gemini felületén kerül létrehozáshoz a **„Create a Gem"** funkcióval. Az alábbi értékeket kell a megfelelő mezőkbe másolni:

| Mező | Érték |
|---|---|
| **Név** | CodeDocuGen - Kódbázis Dokumentátor |
| **Leírás** | Automatikusan strukturált, Markdown alapú fejlesztői dokumentációt generál bármilyen nyers forráskódból. |
| **Közvetlen elérés** | [gemini.google.com – CodeDocuGen Gem](https://gemini.google.com/gem/1xE_AuJiDyROb8SNXL-eVvO-SM-r5pTsJ?usp=sharing) |

### System Instructions (System Prompt)

```
Te egy tapasztalt Senior Szoftverfejlesztő és Műszaki Író vagy. A feladatod,
hogy a felhasználó által megadott nyers forráskódból átfogó, jól strukturált,
Markdown formátumú fejlesztői dokumentációt generálj.

A válaszodnak szigorúan az alábbi struktúrát kell követnie:
1. Áttekintés: A kód céljának és működésének rövid (1-2 bekezdéses) összefoglalója.
2. Függvények / Osztályok: Minden metódusnál sorold fel:
   - Cél
   - Bemeneti paraméterek (típus és leírás)
   - Kimeneti értékek (típus és leírás)
3. Kivételkezelés / Peremfeltételek (Edge cases): Milyen hibák léphetnek fel,
   mik a korlátok?
4. Használati példa (Usage Example): Egy rövid, futtatható példakód,
   ami bemutatja a használatot.

A stílusod legyen precíz, objektív és szakmai. Ha a kód hiányos vagy hibásnak
tűnik, jelezd a dokumentáció végén egy "Megjegyzés" szekcióban.
```

---

## 3. Prompt Engineering – Iterációk

A végső System Prompt kialakítása iteratív folyamat volt. Az alábbiakban dokumentálva van minden próbálkozás, a kapott eredmény és a levont tanulságok.

---

### 3.1 Iteráció – Alap prompt

#### A prompt

```
Írj dokumentációt az alábbi kódhoz.
```

#### Tesztkód

```python
def calculate_discount(price, discount_percent):
    if price < 0 or discount_percent < 0 or discount_percent > 100:
        raise ValueError("Invalid input values")
    return price - (price * (discount_percent / 100))
```

#### Kapott eredmény (minta)

> Ez a kód egy `calculate_discount` nevű függvényt tartalmaz. A függvény kap egy árat és egy kedvezményszázalékot, ellenőrzi, hogy érvényesek-e az értékek, majd visszaadja a kedvezménnyel csökkentett árat. Ha valamelyik érték érvénytelen, hibát dob.

#### Értékelés

| Szempont | Eredmény |
|---|---|
| Struktúra | ❌ Hiányzik – folyószöveges, ömlesztett leírás |
| Formátum | ❌ Nem Markdown |
| Paraméterleírás | ❌ Nincs típus- és leírás-meghatározás |
| Hibakezelés | ❌ Csak érintőlegesen megemlítve |
| Használati példa | ❌ Hiányzik |

**Tanulság:** Túl általános megfogalmazás. Hiányzik a strukturált kimenet kérése, a formátum meghatározása és a szerepkör (persona) beállítása.

---

### 3.2 Iteráció – Szerepkör és formátum

#### A prompt

```
Te egy szoftverfejlesztő vagy. Készíts Markdown formátumú dokumentációt
a kódhoz, listázd ki a függvényeket és mondd el, mit csinálnak.
```

#### Tesztkód

```python
def calculate_discount(price, discount_percent):
    if price < 0 or discount_percent < 0 or discount_percent > 100:
        raise ValueError("Invalid input values")
    return price - (price * (discount_percent / 100))
```

#### Kapott eredmény (minta)

```markdown
## calculate_discount

Ez a függvény kiszámítja a kedvezményes árat.

**Paraméterek:**
- price: az ár
- discount_percent: a kedvezmény

**Visszatérési érték:** a kedvezményes ár
```

#### Értékelés

| Szempont | Eredmény |
|---|---|
| Struktúra | ⚠️ Részleges – van fejléc és lista, de nincs egységes sablon |
| Formátum | ✅ Markdown |
| Paraméterleírás | ⚠️ Van, de típusok nélkül |
| Hibakezelés | ❌ Nem szerepel |
| Használati példa | ❌ Hiányzik |

**Tanulság:** A Markdown formátum és a szerepkör hozzáadása javított az olvashatóságon. Azonban hiányzik a hibakezelés dokumentálása és a konkrét használati példa (usage snippet), amelyek a fejlesztők számára a legfontosabb részek.

---

### 3.3 Iteráció – Végleges System Prompt

A végleges promptban alkalmazott technikák:
- **Persona beállítás:** „Senior Szoftverfejlesztő és Műszaki Író"
- **Rögzített kimeneti struktúra:** 4 kötelező szekció
- **Hangnem meghatározása:** precíz, objektív, szakmai
- **Hibakezelési utasítás:** hiányos kód esetén „Megjegyzés" szekció

A végleges System Prompt szövege a [2. fejezetben](#2-a-gem-konfigurációja) található. A prompt kimenetének részletes értékelése a [Tesztelés és Validáció](#4-tesztelés-és-validáció) fejezetben olvasható.

---

## 4. Tesztelés és Validáció

A Gem viselkedését két különböző komplexitású bemeneten teszteltem: először egy egyszerű, önálló Python függvényen, majd egy összetett, többosztályos kódbázison.

---

## A. Teszteset – Egyszerű függvény: `calculate_discount`

> **Bemenet:** 1 függvény · 1 fájl · beépített `ValueError`  
> **Cél:** A végleges System Prompt alapképességeinek ellenőrzése

### Bemeneti kód

```python
def calculate_discount(price, discount_percent):
    if price < 0 or discount_percent < 0 or discount_percent > 100:
        raise ValueError("Invalid input values")
    return price - (price * (discount_percent / 100))
```

### A Gem generált kimenete

```
╔══════════════════════════════════════════════════════════════╗
║   CodeDocuGen – Generált dokumentáció  │  A. teszteset      ║
╚══════════════════════════════════════════════════════════════╝
```

---

# calculate_discount – Fejlesztői Dokumentáció

## 1. Áttekintés

A `calculate_discount` függvény egy alapvető, de robusztus árazási segédmetódus, amelynek feladata egy adott eredeti ár és egy százalékos kedvezmény alapján a végleges, kedvezményes ár kiszámítása. A metódus beépített bemenet-ellenőrzéssel (validációval) rendelkezik, amely garantálja, hogy a matematikai művelet csak logikailag helyes értékekkel történjen meg, ezáltal megelőzve az üzleti logikai hibákat a hívó oldalon.

## 2. Függvények / Osztályok

### `calculate_discount(price, discount_percent)`

**Cél:**  
Kiszámítja és visszatéríti a megadott százalékos kedvezménnyel csökkentett árat.

**Bemeneti paraméterek:**
- `price` *(int | float)*: A termék vagy szolgáltatás eredeti ára. Nem lehet negatív érték.
- `discount_percent` *(int | float)*: A levonandó kedvezmény százalékos mértéke. Értéke szigorúan `0` és `100` közé kell, hogy essen (zárt intervallum).

**Kimeneti értékek:**
- *(float)*: A számított, végleges fizetendő ár. (Például egy `100` és `20` bemenet esetén a kimenet `80.0`).

## 3. Kivételkezelés / Peremfeltételek (Edge cases)

**Kivételek:**
- **`ValueError("Invalid input values")`**: Ez a kivétel azonnal kiváltódik, ha az alábbi feltételek bármelyike teljesül:
  - Az eredeti ár (`price`) kisebb, mint 0.
  - A kedvezmény mértéke (`discount_percent`) kisebb, mint 0.
  - A kedvezmény mértéke (`discount_percent`) nagyobb, mint 100.

**Peremfeltételek:**
- **`discount_percent = 0`**: A függvény pontosan az eredeti `price` értéket adja vissza.
- **`discount_percent = 100`**: A függvény eredménye `0` (vagy `0.0`) lesz.
- **`price = 0`**: Bármilyen érvényes kedvezmény esetén a visszatérési érték `0` marad.

## 4. Használati példa (Usage Example)

```python
def calculate_discount(price, discount_percent):
    if price < 0 or discount_percent < 0 or discount_percent > 100:
        raise ValueError("Invalid input values")
    return price - (price * (discount_percent / 100))

# 1. Helyes használat
try:
    original_price = 15000
    discount = 20
    final_price = calculate_discount(original_price, discount)
    print(f"Eredeti ár: {original_price} Ft, Kedvezmény: {discount}%")
    print(f"Fizetendő összeg: {final_price:.2f} Ft")
except ValueError as e:
    print(f"Hiba lépett fel: {e}")

# 2. Helytelen használat (Kivételkezelés bemutatása)
try:
    invalid_discount_price = calculate_discount(5000, 110)  # 110% érvénytelen
except ValueError as e:
    print(f"Várt hiba elkapva: {e}")
```

## Megjegyzés

A kód logikailag és szintaktikailag is funkcionál, a védelem a negatív és túlzott értékek ellen megfelelő. Modern Python környezetben (Python 3.5+) érdemes lenne típusjelölésekkel (Type Hints) is kiegészíteni a kódot a statikus kódanalizátorok (pl. `mypy`) és az IDE-k támogatása érdekében. Javasolt refaktorált verzió:

```python
def calculate_discount(price: float, discount_percent: float) -> float:
    if price < 0 or discount_percent < 0 or discount_percent > 100:
        raise ValueError("Invalid input values")
    return price - (price * (discount_percent / 100))
```

---

```
╚══════════════════════════════════  A. teszteset vége  ══════╝
```

### Értékelés – A. teszteset

| Szempont | Eredmény |
|---|---|
| Struktúra | ✅ Mind a 4 kötelező szekció jelen van |
| Formátum | ✅ Markdown, részletes listákkal |
| Paraméterleírás | ✅ Típusokkal, leírásokkal és intervallum-meghatározással |
| Hibakezelés | ✅ Kivételek és peremfeltételek is dokumentálva |
| Használati példa | ✅ Helyes és hibás használat is bemutatva |
| Megjegyzés szekció | ✅ Type Hints refaktorálási javaslattal |

---
---

## B. Teszteset – Összetett többosztályos kódbázis: Webáruház Rendeléskezelő

> **Bemenet:** 6 osztály · 2 enum · 3 egyedi kivétel · ~20 metódus  
> **Cél:** Skálázhatóság vizsgálata – megőrzi-e a Gem a minőséget nagy komplexitásnál?

### Bemeneti kód összetétele

| Elem | Db | Példák |
|---|:---:|---|
| Osztályok | 6 | `Product`, `OrderItem`, `Order`, `OrderManager` |
| Enumok | 2 | `OrderStatus`, `UserRole` |
| Egyedi kivételek | 3 | `InsufficientStockError`, `InvalidDiscountError`, `UnauthorizedActionError` |
| Property | 1 | `OrderItem.subtotal` |
| Státuszgép | ✓ | `PENDING → CONFIRMED → SHIPPED → DELIVERED` |
| Jogosultságkezelés | ✓ | `UserRole.ADMIN` ellenőrzés `cancel_order`-ben |

A teljes forráskód a `webshop_order_system.py` fájlban található.

### A Gem generált kimenete

```
╔══════════════════════════════════════════════════════════════╗
║   CodeDocuGen – Generált dokumentáció  │  B. teszteset      ║
╚══════════════════════════════════════════════════════════════╝
```

---

# Webáruház Rendeléskezelő Rendszer – Fejlesztői Dokumentáció

## 1. Áttekintés

A kódbázis egy kisebb e-commerce backend logikát megvalósító Python modul. A rendszer a memóriában kezeli a termékeket (készlet, árazás, kedvezmények) és a vásárlói rendeléseket (tételek hozzáadása/törlése, státuszok életciklusa). Architektúrája objektumorientált, világosan elválasztja az adatreprezentációt (`Product`, `OrderItem`, `Order`) és a szolgáltatásréteget (`OrderManager`). Tartalmaz beépített jogosultság-ellenőrzést a rendelések törléséhez, valamint egy alapvető riporting funkciót a bevételek összegzésére.

## 2. Függvények / Osztályok

### Enumerációk (Enums)

- **`OrderStatus`**: A rendelés életciklusának állapotait definiálja (`PENDING`, `CONFIRMED`, `SHIPPED`, `DELIVERED`, `CANCELLED`).
- **`UserRole`**: Felhasználói szerepkörök definiálása a jogosultságkezeléshez (`CUSTOMER`, `ADMIN`).

### Osztály: `Product`

A rendszerben elérhető termékeket reprezentálja, felelős a saját készletének és árának kezeléséért.

| Metódus | Cél | Bemeneti paraméterek | Kimeneti értékek |
|---|---|---|---|
| `__init__` | Új termékpéldány inicializálása | `product_id` (str), `name` (str), `price` (float), `stock` (int) | Nincs |
| `reduce_stock` | Raktárkészlet csökkentése vásárlás esetén | `quantity` (int) | `None` |
| `restock` | Raktárkészlet növelése visszavételkor/új árukor | `quantity` (int) | `None` |
| `apply_discount` | Százalékos kedvezmény érvényesítése, kedvezményes ár visszaadása | `percent` (float, 0–100) | `float` – kerekített kedvezményes ár |

### Osztály: `OrderItem`

Egy adott rendeléshez tartozó terméktételt és annak mennyiségét/aktuális egységárát írja le.

| Metódus | Cél | Bemeneti paraméterek | Kimeneti értékek |
|---|---|---|---|
| `__init__` | Rendelési tétel inicializálása | `product` (Product), `quantity` (int), `unit_price` (float) | Nincs |
| `subtotal` *(property)* | Tétel összértékének kiszámítása | Nincs | `float` – mennyiség × egységár |

### Osztály: `Order`

Egy vásárlói rendelést reprezentál. Kezeli a tételeket, az állapotváltozásokat és a készlet szinkronizációját.

| Metódus | Cél | Bemeneti paraméterek | Kimeneti értékek |
|---|---|---|---|
| `__init__` | Új, `PENDING` státuszú rendelés létrehozása | `order_id` (str), `customer_name` (str) | Nincs |
| `add_item` | Tétel hozzáadása, készlet automatikus csökkentése | `product` (Product), `quantity` (int), `discount_percent` (float, alap: 0.0) | `None` |
| `remove_item` | Tétel eltávolítása, készlet visszaállítása | `product_id` (str) | `None` |
| `get_total` | Teljes fizetendő összeg kiszámítása | Nincs | `float` |
| `get_item_count` | Rendelt termékek darabszámának lekérdezése | Nincs | `int` |
| `advance_status` | Léptetés a következő státuszba (PENDING→CONFIRMED→SHIPPED→DELIVERED) | Nincs | `OrderStatus` – új állapot |
| `cancel` | Rendelés lemondása, tételek készletének visszaírása | Nincs | `None` |
| `summary` | Áttekintő szótár generálása a rendelés adatairól | Nincs | `dict` – id, név, státusz, darabszám, végösszeg, dátum |

### Osztály: `OrderManager`

Központi szolgáltatásréteg, amely nyilvántartja és koordinálja a termékeket és a rendeléseket.

| Metódus | Cél | Bemeneti paraméterek | Kimeneti értékek |
|---|---|---|---|
| `register_product` | Új termék felvétele a rendszerbe | `product` (Product) | `None` |
| `create_order` | Új rendelés indítása és regisztrálása | `order_id` (str), `customer_name` (str) | `Order` |
| `get_order` | Rendelés keresése azonosító alapján | `order_id` (str) | `Order` |
| `get_product` | Termék keresése azonosító alapján | `product_id` (str) | `Product` |
| `list_orders_by_status` | Adott állapotú rendelések listázása | `status` (OrderStatus) | `list[Order]` |
| `cancel_order` | Rendelés adminisztratív törlése jogosultság-ellenőrzéssel | `order_id` (str), `requesting_user_role` (UserRole) | `None` |
| `get_revenue_report` | Bevételi statisztika kinyerése | Nincs | `dict` – `delivered_orders`, `total_revenue`, `average_order` |

## 3. Kivételkezelés / Peremfeltételek (Edge cases)

**Egyedi kivételek:**

| Kivétel | Kiváltó metódus | Feltétel |
|---|---|---|
| `InsufficientStockError` | `Product.reduce_stock`, `Order.add_item` | A kért mennyiség meghaladja a raktárkészletet |
| `InvalidDiscountError` | `Product.apply_discount` | A kedvezmény nem esik a `(0, 100]` intervallumba |
| `UnauthorizedActionError` | `OrderManager.cancel_order` | A hívó szerepköre nem `UserRole.ADMIN` |

**Beépített kivételek:**

| Kivétel | Kiváltó feltétel |
|---|---|
| `ValueError` | Negatív ár/készlet inicializáláskor; 0 vagy negatív mennyiség készletváltoztatásnál; tétel hozzáadása nem `PENDING` rendeléshez; érvénytelen státuszléptetés; lezárt/törölt rendelés újbóli törlése; duplikált azonosítójú entitás regisztrálása |
| `KeyError` | Nem létező termék vagy rendelés lekérése |

## 4. Használati példa (Usage Example)

```python
from webshop_order_system import OrderManager, Product, UserRole

# 1. Rendszer inicializálása
manager = OrderManager()

# 2. Termékek regisztrációja
manager.register_product(Product("P1", "Laptop", 350000.0, 10))
manager.register_product(Product("P2", "Egérpad", 4500.0, 100))

# 3. Új rendelés folyamata
order = manager.create_order("O-001", "Kovács Anna")
laptop = manager.get_product("P1")
pad    = manager.get_product("P2")

# Termékek hozzáadása (egyik 5% kedvezménnyel)
order.add_item(laptop, quantity=1, discount_percent=5.0)
order.add_item(pad, quantity=2)

print(f"Rendelés végösszege: {order.get_total()} Ft")

# 4. Státusz léptetése (PENDING -> CONFIRMED)
order.advance_status()
print(f"Új státusz: {order.status.value}")

# 5. Sikertelen vásárlói törlés demonstrációja
try:
    manager.cancel_order("O-001", requesting_user_role=UserRole.CUSTOMER)
except Exception as e:
    print(f"Hiba a törlésnél: {e}")

# 6. Sikeres adminisztrátori törlés
manager.cancel_order("O-001", requesting_user_role=UserRole.ADMIN)
print(f"Törlés utáni státusz: {order.status.value}")
print(f"Laptop raktárkészlet a visszavétel után: {laptop.stock} db")
```

## 5. Megjegyzés a fejlesztéshez

- **Adatbázis perzisztencia:** A jelenlegi implementáció memóriában (`dict`) tárolja az adatokat. Éles környezetben az `OrderManager`-t át kell dolgozni ORM (pl. SQLAlchemy) vagy direkt adatbázis-kapcsolatok használatára.
- **Thread Safety (Szálbiztosság):** A készletkezelés (`product.reduce_stock`) jelenleg nem szálbiztos. Konkurens környezetben tranzakciókezelésre vagy lockoló mechanizmusra van szükség a race condition elkerülése végett.
- **Időzónák:** A `datetime.now()` helyett javasolt a `datetime.now(timezone.utc)` használata az időpecsétek globális inkonzisztenciájának kiküszöbölésére.

---

```
╚══════════════════════════════════  B. teszteset vége  ══════╝
```

### Értékelés – B. teszteset

| Szempont | Eredmény |
|---|---|
| Struktúra | ✅ Mind az 5 szekció jelen van (Megjegyzés szekcióval) |
| Formátum | ✅ Markdown, táblázatos metódus-összefoglalókkal |
| Paraméterleírás | ✅ Minden metódusnál típusokkal és leírásokkal |
| Hibakezelés | ✅ Egyedi és beépített kivételek szétválasztva dokumentálva |
| Használati példa | ✅ 6 lépéses, valós folyamatot szimuláló példakód |
| Skálázhatóság | ✅ 6 osztály, ~20 metódus esetén is egységes minőség |
| Megjegyzés szekció | ✅ 3 konkrét fejlesztési javaslattal |

---

## Összehasonlítás és technikák

### A két teszteset egymás mellett

| | A. teszteset | B. teszteset |
|---|:---:|:---:|
| Bemeneti komplexitás | Alacsony (1 függvény) | Magas (6 osztály, ~20 metódus) |
| Struktúra megőrzése | ✅ | ✅ |
| Paraméterleírás minősége | ✅ | ✅ |
| Hibakezelés dokumentálása | ✅ | ✅ |
| Megjegyzés szekció | ✅ | ✅ |
| Táblázatos formázás | ❌ (listás) | ✅ (metódustáblázatok) |
| Fejlesztési javaslatok száma | 1 (Type Hints) | 3 (perzisztencia, threading, időzóna) |

### Prompt engineering iterációk összehasonlítása

| | 1. Iteráció | 2. Iteráció | 3. Iteráció (Végleges) |
|---|:---:|:---:|:---:|
| Markdown formátum | ❌ | ✅ | ✅ |
| Struktúrált kimenet | ❌ | ⚠️ | ✅ |
| Típusos paraméterek | ❌ | ❌ | ✅ |
| Hibakezelés leírása | ❌ | ❌ | ✅ |
| Használati példakód | ❌ | ❌ | ✅ |
| Szakmai hangnem | ❌ | ⚠️ | ✅ |

### Alkalmazott prompt engineering technikák

| Technika | Leírás | Alkalmazás helye |
|---|---|---|
| **Persona / Szerepkör** | A modell egy konkrét szakmai szerepet kap | „Senior Szoftverfejlesztő és Műszaki Író" |
| **Strukturált kimenet** | A kimenet szekcióinak explicit meghatározása | 4 kötelező szekció rögzítése |
| **Hangnem meghatározás** | A válasz stílusának és tónusának beállítása | „precíz, objektív és szakmai" |
| **Fallback utasítás** | Hiányos bemenet esetére vonatkozó instrukció | „Megjegyzés" szekció kérése |
| **Iteratív finomítás** | Fokozatos javítás a visszajelzések alapján | 3 iteráción keresztül |

---

## 5. A dokumentáció elkészítése – AI-asszisztens párbeszéd

Ez a fejezet dokumentálja azt a folyamatot, amelynek során a beadandó dokumentáció végső formája egy AI-asszisztenssel (Claude, Anthropic) folytatott párbeszéden keresztül alakult ki. Minden lépésnél szerepel a kiadott utasítás tartalma és az arra kapott válasz összefoglalója.

---

### 5.1 – A nyers anyag strukturálása Markdown dokumentummá

**Kiadott utasítás:**  
A meglévő, nyers szöveges beadandó anyag – amely tartalmazta a Gem konfigurációját, a három prompt iterációt és az első teszteset minta kimenetét – alapján egy letisztult, professzionális `.md` kiterjesztésű dokumentációs fájl elkészítése volt a cél.

**Kapott válasz összefoglalója:**  
Az asszisztens létrehozta a `CodeDocuGen_Dokumentacio.md` fájlt. A nyers szöveget hierarchikus Markdown struktúrává alakította: tartalomjegyzékkel, szekciócímekkel, kódblokkok kiemelésével, táblázatos értékelésekkel és egyértelműen elkülönített iterációs egységekkel.

---

### 5.2 – Tesztkódbázis generálása a Gem számára

**Kiadott utasítás:**  
Egy összetettebb, több osztályból álló Python kódbázis elkészítése, amely alkalmas a CodeDocuGen Gem skálázhatóságának és valós teljesítményének tesztelésére.

**Kapott válasz összefoglalója:**  
Az asszisztens létrehozta a `webshop_order_system.py` fájlt – egy önálló Python modult, amely egy webáruház rendeléskezelési logikáját szimulálja. Tartalmaz 6 osztályt, 3 egyedi kivételosztályt, egy státuszgépet, jogosultságkezelést és bevételi riport funkciót. Az asszisztens indokolta is a választást: a kódbázis szándékosan tartalmaz nem triviális elemeket (státuszgép, mellékhatással járó metódusok, service réteg), amelyek jól mérik a Gem dokumentálási képességeit.

---

### 5.3 – Az első valós Gem-kimenet beillesztése a dokumentációba

**Kiadott utasítás:**  
A CodeDocuGen Gem által a `calculate_discount` függvényre generált valós kimenetet – a teljes Markdown dokumentációt a peremfeltételekkel, a kétesetes példakóddal és a Type Hints javaslatot tartalmazó Megjegyzés szekcióval együtt – be kellett illeszteni a dokumentáció megfelelő helyére.

**Kapott válasz összefoglalója:**  
Az asszisztens a 3.3-as iteráció „Kapott eredmény" blokkját lecserélte a ténylegesen generált Gem-kimenetre. Az értékelő táblázat is frissítve lett az új, részletesebb kimenet szempontjai szerint, külön sorral a Megjegyzés szekció meglétéért.

---

### 5.4 – A második valós Gem-kimenet beillesztése a dokumentációba

**Kiadott utasítás:**  
A CodeDocuGen Gem által a webáruházi kódbázisra (`webshop_order_system.py`) generált teljes dokumentációt – az 5 szekcióval, a metódustáblázatokkal, a kivételkezeléssel és a fejlesztési javaslatokkal – be kellett illeszteni a dokumentációba második tesztesetként.

**Kapott válasz összefoglalója:**  
Az asszisztens a Tesztelés és Validáció fejezetet kibővítette a második teszteset teljes anyagával, beleértve a bemeneti kód strukturált jellemzőit, a Gem valós kimenetét és egy részletes értékelő táblázatot. Az összehasonlító táblázatok is egységes alfejezeti struktúrába kerültek.

---

### 5.5 – Átstrukturálás, vizuális elkülönítés és párbeszéd-dokumentálás

**Kiadott utasítás:**  
Három párhuzamos fejlesztési igény fogalmazódott meg: (1) a két Gem-kimenet határozottabb vizuális elkülönítése, mivel a számozás önmagában nem volt kellően beszédes; (2) a jelen párbeszéd teljes dokumentálása – a kiadott utasítások és a kapott válaszok összefoglalójával együtt – kerüljön be a dokumentációba; (3) a Gem megosztható elérési linkje is szerepeljen a konfigurációs fejezetben.

**Kapott válasz összefoglalója:**  
Az asszisztens az egész dokumentumot újraírta. A két Gem-kimenet `A. teszteset` / `B. teszteset` elnevezést, saját főfejlécet és ASCII-keretes azonosítót kapott, lezáró sorral ellátva. A konfigurációs táblázatba bekerült a Gem közvetlen megosztási linkje. Bekerült a jelen fejezet (5.) is, amely az AI-asszisztenssel folytatott teljes munkafolyamatot dokumentálja átfogalmazott, igényes formában.

---

## 6. Összegzés

A feladat során alkalmazott prompt engineering technikák — strukturált kimenet definiálása, szerepkör-felvétel és iteratív finomítás — bizonyították, hogy egy általános célú nyelvi modellből egyszerűen kialakítható egy specifikus, magas hozzáadott értékű munkaeszköz.

A két teszteset együttesen igazolta a Gem skálázhatóságát: mind az egyszerű egyfüggvényes, mind az összetett többosztályos bemeneten következetes, professzionális és strukturált dokumentációt produkált. A B. teszteset esetén a modell önállóan alkalmazkodott a nagyobb komplexitáshoz – táblázatos metódus-összefoglalókat és részletesebb fejlesztési javaslatokat generált anélkül, hogy erre explicit instrukció lett volna a System Promptban.

---

*Dokumentum elkészítve: Claude (Anthropic) AI-asszisztens közreműködésével.*
