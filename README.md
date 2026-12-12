# V03 – Najam opreme (Mini SaaS aplikacija)

Web aplikacija izrađena u Pythonu i Streamlitu za obračun cijene najma opreme uz automatski popust od 10% za najam od 3 ili više dana.

## Testni primjeri

### 1. Redovni slučaj (iz tabele zadatka)
* **Ulazni podaci:** Broj dana = 3 dana, Cijena po danu = 40.00 KM
* **Očekivani rezultat:** 108.00 KM (uračunat popust od 10%, odnosno 12.00 KM na osnovnu cijenu od 120.00 KM)

### 2. Granični slučaj (ispod granice popusta)
* **Ulazni podaci:** Broj dana = 2 dana, Cijena po danu = 40.00 KM
* **Očekivani rezultat:** 80.00 KM (bez popusta jer je najam kraći od 3 dana)
* 
### 3. Nevažeći unos (provjera greške)
* **Ulazni podaci:** Broj dana = 0 dana (ili manje od 0), Cijena po danu = 40.00 KM
* **Očekivani rezultat:** Aplikacija blokira obračun i prikazuje poruku o grešci da vrijednosti moraju biti veće od 0.
