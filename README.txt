KULLANIM

1) EXE yapmak için:
   build_exe_windows.bat dosyasına çift tıkla.

2) Başarılı olursa exe burada oluşur:
   dist\FileTreeExporter.exe

3) Exe yapmadan çalıştırmak için:
   run_without_build.bat dosyasına çift tıkla.

HATA NOTU

'pyinstaller' is not recognized hatası için v2 batch dosyası artık pyinstaller komutunu doğrudan çağırmaz.
Bunun yerine:

py -3 -m PyInstaller ...

şeklinde çalışır. Bu yüzden PATH sorunu yaşamaz.

WARNING: Ignoring invalid distribution ~~p uyarısı genelde bozuk/yarım kalmış pip paketi kalıntısıdır.
Çoğu zaman exe üretimini engellemez. Engellerse şunu deneyebilirsin:

C:\Python312\Lib\site-packages klasörüne gir.
Adı ~~p, ~~ip, ~ip, ~pip gibi başlayan klasörleri sil.
Sonra build_exe_windows.bat dosyasını tekrar çalıştır.
