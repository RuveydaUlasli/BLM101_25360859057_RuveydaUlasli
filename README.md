Öğrenci Bilgileri:RUVEYDA ULAŞLI,25360859057
# BİLGİSAYAR MİMARİSİ VE BİT DÜZEYİNDE İŞLEMLER
 1. Projenin Konusu

Bu projenin amacı, bilgisayar mimarisinde kullanılan bit düzeyindeki işlemleri Python programlama dili ile uygulamalı olarak göstermektir. Projede 8 bitlik bir durum sözcüğü (Status Word) kullanılarak çeşitli cihazların açık veya kapalı durumları simüle edilmektedir.
Programda her bit bir cihazı temsil etmektedir. Bir bitin 1 olması ilgili cihazın açık, 0 olması ise kapalı olduğu anlamına gelmektedir. Sekiz bitin her biri farklı bir cihazın durumunu belirtir. En sağdaki 0. bit güç durumunu, 1. bit Wi-Fi durumunu, 2. bit Bluetooth durumunu, 3. bit kamera durumunu, 4. bit mikrofon durumunu, 5. bit GPS durumunu, 6. bit ekran durumunu ve 7. bit hoparlör durumunu temsil etmektedir.
Program sayesinde kullanıcı cihazların mevcut durumlarını görüntüleyebilir, istediği cihazı açabilir, kapatabilir veya cihazın mevcut durumunu tersine çevirebilir.

 2. Kurulum ve Çalıştırma
Projenin çalıştırılabilmesi için bilgisayarda Python programlama dilinin kurulu olması gerekmektedir.
Projede Python 3.x sürümü kullanılmaktadır. Kodları yazmak ve çalıştırmak için Visual Studio Code, PyCharm veya Python destekleyen başka bir kod düzenleyici kullanılabilir. Projenin çalışması için harici bir Python kütüphanesine ihtiyaç duyulmamaktadır.

Programı çalıştırmak için öncelikle Python kodu `python.py` adıyla kaydedilir. Daha sonra terminal veya komut satırı açılarak dosyanın bulunduğu klasöre gidilir. Aşağıdaki komut yazılarak program çalıştırılır:
 Python python.py
Program çalıştığında kullanıcıya işlem yapabileceği bir menü gösterilir.

3. Projenin Açıklanması ve Kullanılan Algoritmalar
Programın temelinde 8 bitlik bir durum değişkeni bulunmaktadır. Program başlangıcında `durum = 0` olarak tanımlanır. Bu değer, bütün bitlerin 0 olduğu ve tüm cihazların kapalı durumda bulunduğu anlamına gelir.

 3.1. Durum Sözcüğünün Oluşturulması
Programda cihazların isimleri `cihazlar` adlı bir liste içerisinde tutulmaktadır. Bu listede sırasıyla güç, Wi-Fi, Bluetooth, kamera, mikrofon, GPS, ekran ve hoparlör bulunmaktadır.
Her cihazın durumu, durum değişkenindeki kendisine karşılık gelen bit üzerinden kontrol edilmektedir. Böylece sekiz farklı cihazın durumu tek bir değişken içerisinde saklanabilmektedir.

 3.2. Bit Kaydırma İşlemi
Programda `1 << ozellik` ifadesi kullanılarak maske oluşturulmaktadır. Bu işlem, 1 değerini seçilen bit konumuna sola kaydırır.
Örneğin kullanıcı 2 numaralı biti seçerse `1 << 2` işleminin sonucu ikilik sistemde `00000100` olur. Böylece yalnızca 2 numaralı bit seçilmiş olur. Bu işleme sola bit kaydırma işlemi denir.

3.3. OR İşlemi ile Cihaz Açma
Bir cihazı açmak için bit düzeyinde OR (`|`) işlemi kullanılır.
durum = durum | maske
OR işleminde bitlerden en az biri 1 ise sonuç 1 olur. Bu nedenle seçilen bit 1 yapılır ve ilgili cihaz açılır. Diğer bitlerin durumları değişmez.

3.4. AND ve NOT İşlemleri ile Cihaz Kapatma
Bir cihazı kapatmak için AND (`&`) ve NOT (`~`) işlemleri birlikte kullanılır.
durum = durum & ~maske
NOT işlemi maske içerisindeki bitleri tersine çevirir. Ardından AND işlemi uygulanarak seçilen bit 0 yapılır. Böylece ilgili cihaz kapatılır ve diğer bitlerin durumları korunur.

 3.5. XOR İşlemi ile Durumu Değiştirme
Programda bir cihazın mevcut durumunu tersine çevirmek için XOR (`^`) işlemi kullanılır.
durum = durum ^ maske
XOR işleminde iki bit birbirinden farklıysa sonuç 1, aynıysa sonuç 0 olur. Bu sayede seçilen bit 0 ise 1, 1 ise 0 yapılır. Böylece cihazın mevcut durumu tersine çevrilmiş olur.

3.6. AND İşlemi ile Cihaz Durumlarını Kontrol Etme
Program, cihazların açık veya kapalı olduğunu kontrol etmek için AND işlemini kullanır.
if durum & (1 << i):
Bu işlem, kontrol edilen bitin 1 olup olmadığını belirler. Sonuç sıfırdan farklıysa ilgili cihaz açık, sonuç sıfırsa kapalı olarak gösterilir.

3.7. İkilik Sayı Sisteminde Görüntüleme
Durum değişkeninin 8 bitlik ikilik sistemde gösterilmesi için aşağıdaki ifade kullanılır:
format(durum, "08b")
Bu ifade, sayıyı 8 basamaklı ikilik sayı biçiminde ekrana yazdırır. Sayı 8 basamaktan kısa olduğunda eksik basamaklar sıfırlarla tamamlanır.

3.8. Programın Menü Yapısı
Programda kullanıcıya beş farklı seçenek sunulmaktadır. İlk seçenek cihazların mevcut durumlarını görüntülemek, ikinci seçenek bir cihazı açmak, üçüncü seçenek bir cihazı kapatmak, dördüncü seçenek bir cihazın durumunu tersine çevirmek ve beşinci seçenek programdan çıkış yapmak için kullanılır.
Menü işlemleri while True döngüsü içerisinde sürekli tekrarlanır. Kullanıcı 5 numaralı seçeneği girdiğinde `break` komutu çalışır ve program sonlandırılır. Kullanıcının geçersiz bir seçim yapması durumunda ekrana hata mesajı yazdırılır.

3.9. Programda Kullanılan Fonksiyonlar
Programda işlemleri daha düzenli gerçekleştirmek amacıyla farklı fonksiyonlar kullanılmıştır.
menu_goster() fonksiyonu kullanıcıya işlem menüsünü gösterir.
durum_goster(durum) fonksiyonu sekiz bitin durumunu kontrol ederek cihazların açık veya kapalı olduğunu ekrana yazdırır. Ayrıca durum sözcüğünün 8 bitlik ikilik gösterimini de sunar.
ozellik_ac(durum) fonksiyonu kullanıcının seçtiği cihazı OR işlemi yardımıyla açar.
ozellik_kapat(durum) fonksiyonu seçilen cihazı AND ve NOT işlemlerini kullanarak kapatır.
ozellik_degistir(durum) fonksiyonu ise XOR işlemi yardımıyla seçilen cihazın durumunu tersine çevirir.

3.10. Programın Örnek Çalışması
Program ilk çalıştırıldığında bütün cihazlar kapalıdır. Bu durumda 8 bitlik durum sözcüğü `00000000` şeklindedir.
Kullanıcı Wi-Fi özelliğini açmak için 1 numaralı biti, Bluetooth özelliğini açmak için ise 2 numaralı biti seçtiğinde bu iki bit 1 yapılır. Böylece durum sözcüğü `00000110` hâline gelir. Bu durumda Wi-Fi ve Bluetooth açık, diğer cihazlar kapalıdır.
Kullanıcı daha sonra Wi-Fi özelliğini kapatırsa 1 numaralı bit tekrar 0 yapılır. Yeni durum sözcüğü `00000100` olur. Böylece yalnızca Bluetooth açık kalır.

 4. Sonuç
Bu proje ile bilgisayar mimarisinde önemli bir yere sahip olan bit düzeyindeki işlemler Python programlama dili kullanılarak uygulamalı biçimde gösterilmiştir. AND, OR, XOR, NOT ve sola kaydırma işlemlerinin kullanım amaçları incelenmiştir.
Ayrıca 8 bitlik durum sözcüğü kullanılarak cihazların durumlarının nasıl saklanabileceği, değiştirilebileceği ve kontrol edilebileceği açıklanmıştır.
Proje sayesinde bit düzeyindeki işlemlerin çalışma mantığı daha iyi anlaşılmış ve bu işlemlerin programlama içerisindeki kullanımına yönelik uygulamalı bir örnek hazırlanmıştır.
