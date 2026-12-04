# Quran Harian — cara membuat APK

## Data offline
Cara GitHub mengunduh data otomatis saat build. Untuk Android Studio, jalankan dulu
`python3 tools/unduh_data.py` (butuh internet sekali). Audio murattal tetap butuh internet.

## HTML offline
GitHub Actions juga menghasilkan `QuranHarian-html-offline`. Di komputer: jalankan
`python3 tools/unduh_data.py` lalu `python3 tools/buat_html.py`.

## Cara 1: Android Studio
1. Ekstrak zip, lalu buka folder `quran-app` di Android Studio.
2. Tunggu Gradle sync selesai (butuh internet).
3. Menu Build > Build APK(s).
4. Hasil: `app/build/outputs/apk/debug/app-debug.apk`.

## Cara 2: GitHub (tanpa install apa pun)
1. Buat repository baru di github.com.
2. Unggah isi folder `quran-app` ke akar repository, termasuk folder `.github`.
   Jika `.github` tidak ikut terunggah (folder tersembunyi), buat lewat
   Add file > Create new file bernama `.github/workflows/apk.yml`, lalu tempel isinya.
3. Buka tab Actions > Build APK > Run workflow.
4. Setelah selesai, unduh `QuranHarian-apk`, ekstrak, pasang APK di HP.

APK ini versi debug untuk dipakai sendiri. Untuk Play Store perlu rilis bertanda tangan
dan targetSdk terbaru sesuai ketentuan Google.

Sumber data: EQuran.id (periksa syarat layanannya sebelum menyebarkan aplikasi).
