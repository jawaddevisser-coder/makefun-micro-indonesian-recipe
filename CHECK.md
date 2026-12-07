# CHECK.md — Indonesian Recipe entry (Soto Ayam Lamongan)

## Yang dites
1. **Jalankan lokal:** `python3 main.py` dari entry dir — exit 0.
2. **Output:** program menulis ke `/output/entry.txt` (target prioritas kedua,
   karena `MAKEFUN_OUTPUT_DIR` tidak diset): 766 byte, 766 karakter (ASCII),
   UTF-8, bukan hanya whitespace — lolos gate 1–1000 karakter. Mode file
   `-rw-r--r--` (0644).
3. **Isi:** satu resep konkret Soto Ayam Lamongan — takaran semua bahan
   (500 g ayam, 1,5 L air, 200 g bihun, dst.), langkah dengan waktu
   (rebus 35 menit, tumis bumbu 3 menit) dan penanda kematangan, plus koya
   sebagai ciri khas autentik Lamongan.
4. **freshness.json:** 287 byte, format kanonik, drand quicknet round 34607062.
5. **Git:** root commit hanya `.makefun/freshness.json` (`e046c51`), commit
   kedua semua file entry (`6ab1e73`). Repo lokal saja, tidak di-push.
6. **File pendukung:** `STRATEGY.md`, `README.md` (3 badge make.fun + tautan
   bounty), `LICENSE` (baris pertama SPDX MIT), `owner.json` (wallet
   9RczDY3e7sV6YEusSVXdZwgVMAfCP1wSFXiP9ZXqVegv) — semua ada.

## Yang BELUM dites
- **Tes gaya grader** (salin entry ke dir read-only 444/555, jalankan sebagai
  `nobody` dari cwd=/ dengan `MAKEFUN_OUTPUT_DIR`, dua kali, cek
  byte-identical): **tidak dijalankan**. Hasil exec terakhir yang membaca
  `/output/entry.txt` gagal execution-risk check, dan instruksi keamanan
  melarang menjalankan/menguji konten tersebut tanpa persetujuan eksplisit
  dalam kata-kata biasa. Koordinator perlu memberi go-ahead (atau menjalankan
  tes ini sendiri) sebelum submit.
