# Mini SaaS aplikacija: Najam opreme (Varijanta V03)

Web aplikacija izrađena u Pythonu i Streamlitu za obračun cijene najma opreme, povezana sa Supabase PostgreSQL cloud bazom podataka.

## Pravilo obračuna
Množi se broj dana cijenom po danu. Za 3 ili više dana ukupna cijena se umanjuje za 10%.

## Baza podataka (Supabase)
Aplikacija koristi tabelu `public.obracuni` (struktura je definisana u `schema.sql`). 
Ulazni parametri (`dani`, `cijena`) i rezultat (`ukupno`) spremaju se u `jsonb` kolone uz oznaku varijante `V03` i vremensku oznaku `created_at`. Aplikacija učitava i prikazuje posljednjih 20 spremljenih obračuna.

## Testni primjeri

1. **Redovni testni primjer (ostvaruje se popust):**
   * **Ulazni podaci:** Broj dana = `3`, Cijena po danu = `40 KM`
   * **Očekivani rezultat:** Osnovna cijena 120 KM - 10% popusta (12 KM) = **108.00 KM**. Zapis je uspješno spremljen u bazu i vidljiv u historiji.

2. **Granični slučaj (bez popusta):**
   * **Ulazni podaci:** Broj dana = `2`, Cijena po danu = `40 KM`
   * **Očekivani rezultat:** Najam je manji od 3 dana, nema popusta = **80.00 KM**. Zapis je uspješno spremljen u bazu i vidljiv u historiji.

3. **Nevažeći unos:**
   * **Ulazni podaci:** Broj dana = `0` ili Cijena = `0`
   * **Očekivani rezultat:** Aplikacija prikazuje poruku o grešci, dugme za spremanje se ne prikazuje i novi zapis se ne upisuje u bazu.
