# GenLayer Portal — Builder submission #4 (siap salin, Bagus tinggal submit + captcha)

## Title (salin persis)
RentalDepositJudge — on-chain rental-deposit dispute verdict Intelligent Contract

## Category
Builder / Intelligent Contract

## Description (994/1000 karakter, dihitung programatis 15 Des 23:35 WIB, salin persis)
```
RentalDepositJudge is a GenLayer Intelligent Contract recording on-chain rental-deposit verdicts. Anyone opens a case: property/item label, a public https rental agreement page stating deposit and deduction rules, and one dispute type (damage, cleaning, unpaid_rent, missing_items, late_return); a move-out inspection page with documented costs may be attached once while open. Resolving makes validators fetch the page(s), compare charges against the agreement with an LLM under consensus, and record refund_full / refund_partial / forfeit / inconclusive on-chain; the creator can cancel instead. Lifecycle: open -> evidence_added -> resolved | cancelled, resolves at most once. Studionet (61999) 0xfb8BB5C4b6C56b2B5715AAF331f5e80289C9C5C4, verified live: clean inspection refund_full, 120 USD cleaning vs 1000 USD deposit refund_partial, 1550 USD charges forfeit, agreement-only inconclusive, creator cancel. Repo has contract, JSON evidence, deploy and test scripts. AI assistance disclosed.
```

## Evidence (tambahkan SEMUA, tiap URL unik)
1. GitHub (subfolder unik; BELUM repo root unik — lihat catatan verifikasi 15 Des 23:35 WIB di bawah):
```
https://github.com/Pras454/Pras454.github.io/tree/main/rental-deposit-judge
```
2. GenLayer Explorer contract:
```
https://explorer-studio.genlayer.com/address/0xfb8BB5C4b6C56b2B5715AAF331f5e80289C9C5C4
```
3. Studio contract:
```
https://studio.genlayer.com/?import-contract=0xfb8BB5C4b6C56b2B5715AAF331f5e80289C9C5C4
```

## Contract address (baris sendiri)
0xfb8BB5C4b6C56b2B5715AAF331f5e80289C9C5C4

## Detail pendukung (bila form minta contract / tx)
Contract (Studionet 61999): 0xfb8BB5C4b6C56b2B5715AAF331f5e80289C9C5C4
Deploy tx: 0x50a21649600b459d5fababf33632b18b534021a6329cf2d5cfa39fc23b045e77
Resolve refund_full tx (clean inspection, 0 USD charges): 0xe18c6c015725f80e70dac63f787aed941255014bd6f181ed3c7fbc096c0f920d
Resolve refund_partial tx (120 USD of 1000 USD deposit): 0x024bbbb3e719fe9ec453099e08e8a52ca15357f4b452491f779bf3be8cd89a58
Resolve forfeit tx (1550 USD documented charges): 0x95956347876548164236b787afe6dc182457bb121568ff87963b58e7ebf855c0
Resolve inconclusive tx (agreement only, no inspection): 0xdef003f9b57a6a2a360614fa0a85fa6ce3862a575549c956f410da302c697f72
Cancel tx: 0x8d87b2098c734d8e6f52b78eb393677ee823fcde43e4d3b6f6a7a50ed078cf06
Agent wallet: 0x7938801e593FFfab846179728591fcaaAE546fc6

Catatan: GLP/Builder Points adalah poin program yang dikonversi berkala, bukan tunai, dan penerimaan/poin tidak terjamin. File dipublikasikan di subfolder repo publik Pras454.github.io karena PAT tidak bisa membuat repo khusus (403 create-repo), pola sama seperti AllergenMenuJudge. Submit Portal + captcha langkah Bagus, sekalian PriceGuard + AllergenMenuJudge; jangan submit ulang bila sudah terkirim.

## Update Manajer 15 Des 2026 03:05 WIB
PriceGuard + AllergenMenuJudge sudah tersubmit Portal 15 Des ~02:57-03:01 WIB (My submissions 5, 4 in review) — catatan "sekalian" di atas basi, jangan submit ulang keduanya. Slot Intelligent Contracts minggu ini 2/2 habis, jadi RentalDepositJudge (Builder ke-4) menunggu slot minggu depan; paket ini tetap siap salin, langkah Bagus hanya captcha submit saat slot buka. Kontrak/paket tidak berubah run ini.

## Verifikasi Builder 15 Des 2026 23:35 WIB (reset 21 Des 06:59 WIB)
Description lama 1.385 karakter melebihi batas 1.000 — dipadatkan jadi 994 karakter (isi/fakta sama) dan evidence explorer+studio ditambahkan, pola TravelRefundJudge. SISA RISIKO: evidence GitHub masih subfolder Pras454.github.io, belum repo root unik seperti travel-refund-judge/appeal-desk/permit-desk (terverifikasi live 15 Des). URL subfolder ini sendiri unik (beda dari allergen-menu-judge yang lolos review) dan tidak tumpang tindih URL submission tersubmit, tetapi pelajaran MilestoneDesk = root duplikat ditolak. Rekomendasi parent sebelum 21 Des: buat repo unik Pras454/rental-deposit-judge via browser, push isi builder4 ke root-nya, lalu ganti evidence #1. Jangan submit sebelum slot reset; cek My submissions dulu.
