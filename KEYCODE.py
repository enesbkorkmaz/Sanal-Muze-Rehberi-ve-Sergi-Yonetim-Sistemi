"""
234210052 ENES BURAK KORKMAZ
234210024 YUSUF ÇANKIRLI
234210064 KADİR YAKŞI
"""
#PROJE: SANAL MÜZE REHBERİ VE SERGİ YÖNETİM SİSTEMİ
#PROJE EKİP ADI: KEYCODE


import getpass #şifrelerin gizlenmesi için
import textwrap #uzun metinlerin ekrana sığdırılması için
import time #bekleme süresi vs eklemek için
from os import name, system #hem EkranTemizle() fonksiyonunun kendisinin, hem de fonksiyonun farklı işletim sistemlerinde de çalışması için


#Konsol ekranına temizleme komutu gönderir. windows/macos uyumlu
def EkranTemizle():
    system("clear") if name == "posix" else system("cls")
    
 
#GENEL GEÇER DEĞİŞKENLER VE LİSTELER     Satır israfını önlemek için sürekli global kullanmak yerine en başa koyduk

#YÖNETİCİLERİN LİSTESİ
yonetici_listesi = [{'kullaniciadi': 'admin', 'sifre': 'root'},
                    {'kullaniciadi': 'enes', 'sifre': '1234'},
                    {'kullaniciadi': 'kadir', 'sifre': '2004'},
                    {'kullaniciadi': 'yusuf', 'sifre': '2024'}]

#ETKİNLİK LİSTESİ
etkinlik_listesi = [
    {'etkinlik_id': '1', 'etkinlik_adi': 'Ebru Sanatları ', 'etkinlik_turu': 'Eğitim Programı', 'etkinlik_tarihi': '12 Haziran Çarşamba 14.00'},
    {'etkinlik_id': '2', 'etkinlik_adi': 'Felsefe buluşmaları', 'etkinlik_turu': 'Söyleşi', 'etkinlik_tarihi': '22 Haziran Cumartesi 14.00'}
]

 #KATILIMCI LİSTESİ
katilimci_listesi = [{'isim_soyisim': "Cem Yılmaz",'kayit_etkinlik_id': 1},
                     {'isim_soyisim': "Gökhan Kartal",'kayit_etkinlik_id': 2}]

#--------------------------------------------SERGİLER---------------------------------------------------------------------------------------------------------------------------
tablolar = [{'eser_adi': 'Mona Lisa','sanatci': 'Leonardo da Vinci','eser_tarihi': '1503 ile 1519 yılları arası', 'eser_aciklamasi': "Mona Lisa, dünyanın en ünlü tablolarından biridir. Gizemli gülümsemesi ve büyüleyici bakışlarıyla tanınan bu tablo, Rönesans sanatının zirvesini temsil eder."},
            {'eser_adi': 'Yıldızlı Gece','sanatci': 'Vincent van Gogh','eser_tarihi': '1889', 'eser_aciklamasi': "Yıldızlı Gece, Van Gogh'un en ikonik eserlerinden biridir. Bu tablo, Saint-Rémy-de-Provence'daki bir akıl hastanesinin penceresinden gördüğü gece gökyüzünü tasvir etmektedir."},
            {'eser_adi': 'Özgürlük Çanı','sanatci': 'Eugène Delacroix','eser_tarihi': '1830', 'eser_aciklamasi': "Eugène Delacroix tarafından 1830 yılında yapılmış olan Özgürlük Çanı, Fransız Devrimi'nin en önemli sembollerinden biridir. Bu tablo, 1830 İhtilali sırasında Paris'te Notre Dame Katedrali'nin çan kulesinden halkı ayaklanmaya çağıran bir kadını tasvir etmektedir. Özgürlük Çanı, günümüzde Louvre Müzesi'nde sergilenmektedir."}]

savas_aletleri = [{'eser_adi': 'Osmanlı Topu','sanatci': 'Osmanlılar','eser_tarihi': '15. yüzyıl', 'eser_aciklamasi': " Osmanlı topu, Osmanlı İmparatorluğu'nun Avrupa'da ve Orta Doğu'da hakimiyet kurmasına ve güçlü bir askeri güç haline gelmesine katkıda bulunmuştur."},
                  {'eser_adi': " Kılıç Arslan'ın Kılıcı",'sanatci': 'Bilinmiyor','eser_tarihi': '12. yüzyıl', 'eser_aciklamasi': "Sultan Kılıç Arslan tarafından kullanılan bu kılıç, Türk-İslam sanatının en önemli eserlerinden biri olarak kabul edilir. Kılıcın kabzası ve kınında altın, gümüş ve fildişi işlemeler yer almaktadır."}]

heykeller = [{'eser_adi': 'Düşünen Adam Heykeli','sanatci': 'Heykeltıraş Auguste Rodin','eser_tarihi': '1880', 'eser_aciklamasi': 'Bronzdan yapılmış bu heykel, derin düşüncelere dalmış çıplak bir adamı tasvir ediyor.Heykel, varoluşçu felsefenin ve insan durumunun evrensel bir temsili olarak yorumlanmıştır. Düşünen Adam Heykeli, dünyanın en ikonik heykellerinden biridir ve birçok müze ve sanat galerisinde kopyaları bulunmaktadır.'},
             {'eser_adi': 'Laokoon ve Oğulları (Laocoön and His Sons)','sanatci': 'Hagesandros, Athendoros ve Polydoros','eser_tarihi': 'M.Ö. 2. yüzyıl', 'eser_aciklamasi': "Vatikan Müzeleri'nde bulunan bu mermer heykel, deniz yılanları tarafından sarılmış bir Truva rahibi ve oğullarını tasvir eder. Heykel, insan acısının ve çaresizliğinin güçlü bir tasviri olarak kabul edilir."}]

yazitlar = [{'eser_adi': 'Orhun Yazıtları','sanatci': 'Bilinmiyor','eser_tarihi': '8. yüzyıl', 'eser_aciklamasi': "Bilge Kağan, Tonyukuk ve Kül Tegin gibi Göktürk hükümdarlarının anısına dikilmiş bir dizi anıt mezardır. Orhun Yazıtları, Göktürk alfabesi olan Orhun Orhun alfabesini kullanan en eski Türk yazıtlarıdır. Yazıtlar, Göktürk tarihi, kültürü ve inançları hakkında değerli bilgiler içerir. UNESCO Dünya Mirası Listesi'nde de yer almaktadırlar."},
            {'eser_adi': 'Rosetta Taşı ','sanatci': 'Bilinmiyor','eser_tarihi': 'M.Ö. 196', 'eser_aciklamasi': "Açıklama: Kral V. Ptolemaios'un onuruna yazılmış bir metnin üç farklı dilde (Mısır Hiyeroglifleri, Demotic ve Antik Yunanca) yer aldığı bazalt bir taştır. Rosetta Taşı, Mısır Hiyerogliflerinin deşifre edilmesinde önemli rol oynamıştır."}]

lahitler = [{'eser_adi': 'İskender Lahdi','sanatci': 'Bilinmiyor', 'eser_tarihi': 'MÖ 4. yüzyılın sonları', 'eser_aciklamasi': 'Taş lahdin üzerinde Büyük İskender’in alçak kabartmalı tasviri yer alıyor. Eser oldukça iyi korunmuş ve yüksek estetik başarısı göze çarpıyor.İskender Lahdi olarak anılmasına rağmen, İskender tarafından göreve getirilen ve MÖ 311 yılında ölen Sidon kralı Abdalonymus’a ait olduğu düşünülüyor.'},
            {'eser_adi': 'Sidamara Lahdi','sanatci': 'Bilinmiyor', 'eser_tarihi': 'Roma dönemi, MS 3. yüzyılın 2. yarısı.', 'eser_aciklamasi': 'İsmini bulunduğu yerden alan ve bağımsız veya özgün bir grup olarak ele alınan Sidamara Lahdi, 1875 yılında bulundu. Anadolu’da sıklıkla görülmesi sebebiyle Anadolu kökenli bir lahit tipi olduğu düşünülmektedir. Sidamara Lahdi, 32 tonluk ağırlığı ile bilinen en ağır lahit olma özelliğini taşıyor.'}]

mozaikler = [{'eser_adi': 'İskender Mozaiği ','sanatci': 'Bilinmiyor','eser_tarihi': 'M.Ö. 4. yüzyıl', 'eser_aciklamasi': "Dünyanın en büyük ve en iyi korunmuş mozaiklerinden biri olan İskender Mozaığı, Makedonya Kralı Büyük İskender'in Granikos Savaşı'ndaki zaferini tasvir ediyor. Mozaik, canlı renkleri, karmaşık figürleri ve dinamik kompozisyonu ile Helenistik sanatın başyapıtlarından biri olarak kabul edilir."},
             {'eser_adi': ' Zeugma Mozaikleri','sanatci': 'Bilinmiyor','eser_tarihi': 'M.Ö. 2. yüzyıl - M.S. 3. yüzyıl', 'eser_aciklamasi': "Zeugma Antik Kenti'nden çıkarılan mozaikler, Roma Dönemi mozaik sanatının en önemli örneklerinden bazılarını oluşturmaktadır. Bu mozaikler, mitolojik sahneleri, portreleri, manzaraları ve geometrik desenleri tasvir etmektedir."}]

kiyafetler = [{'eser_adi': 'Girit Kadın Figürü','sanatci': 'Bilinmiyor','eser_tarihi': 'M.Ö. 1500 civarı', 'eser_aciklamasi': "Fresk üzerinde tasvir edilen bu kadın figürü, uzun, kabarık bir etek ve dar bir korse giymektedir. Eteğinde fırfırlar ve katlar bulunmakta ve saçları karmaşık bir şekilde toplanmıştır. Bu figür, Minoan uygarlığının moda anlayışı ve estetik anlayışı hakkında bilgi vermektedir."},
              {'eser_adi': 'Terracotta Ordusu','sanatci': 'Çinliler','eser_tarihi': 'M.Ö. 210-209', 'eser_aciklamasi': "Çin İmparatoru Birinci Qin'in mezarını korumak için gömülmüş olan Terracotta Ordusu, 8.000'den fazla gerçek boyutlu pişmiş toprak askerden oluşmaktadır. Askerler farklı rütbelere ve silahlara göre giyinmişlerdir ve bu da bize Qin Hanedanlığı'nın askeri yapısı hakkında bilgi vermektedir."}]

hazineler = [{'eser_adi': "Tutankhamun'un Mezarı",'sanatci': 'Bilinmiyor','eser_tarihi': 'M.Ö. 1300 civarı', 'eser_aciklamasi': "1922 yılında keşfedilen Tutankhamun'un mezarı, Mısır firavunlarının mezarları arasında en korunmuş ve en çok hazine içeren mezardır. Altın tabutlar, değerli taşlarla süslenmiş mücevherler, mobilyalar ve günlük eşyalar da dahil olmak üzere 5.000'den fazla eser bu mezarda bulunmuştur. Tutankhamun'un mezarı, Mısır uygarlığı ve Krallar Vadisi hakkında paha biçilemez bilgiler sunmaktadır."},
             {'eser_adi': 'Kraliyet Altın Maskesi','sanatci': 'Bilinmiyor','eser_tarihi': 'M.Ö. 1300 civarı', 'eser_aciklamasi': "Bu maske, Mısır'ın 18. hanedanından Firavun Tutankhamun'un mezarında bulundu. Katı altından yapılmış ve yaklaşık 11 kg ağırlığındadır. Maske, firavunun ölümden sonraki yaşamda tanrılar tarafından korunacağına olan inancı simgelemektedir."}]




#SİSTEME YENİ YÖNETİCİ EKLER
def yonetici_ekle():   
  print("YÖNETİCİ EKLE".center(120))
  while True:
    kullaniciadi = input("Kullanıcı adı: ")
    if len(kullaniciadi) == 0:
      print("Kullanıcı adı boş kalamaz.")
      continue

    for yonetici in yonetici_listesi:
      while True:
        if yonetici["kullaniciadi"] == kullaniciadi:
          print(f"{kullaniciadi} kullanımda. Farklı bir kullanıcı adı deneyin.")
          kullaniciadi = input("Kullanıcı adı: ")
        else:
          break

    while True:
      sifre = input("Şifre (en az 4 karakter): ")
      if len(sifre) < 4:
        print("Şifre en az 4 karakter olmalıdır.")
      else:
        break

    yonetici = {"kullaniciadi": kullaniciadi, "sifre": sifre}
    yonetici_listesi.append(yonetici)
    print("Yönetici başarıyla eklendi! Devam etmek için herhangi bir tuşa basın...")
    input()
    GenelYoneticiMenu()
    break
      
#YÖNETİCİLERİN ŞİFRELERİNİ DEĞİŞTİRME İMKANI TANIR
def SifreDegistir(yonetici_listesi):
  print("ŞİFRE DEĞİŞTİR".center(120))
  while True:
    kullaniciadi = input("Kullanıcı adınızı giriniz: ")
    mevcut_sifre = getpass.getpass("Mevcut şifrenizi giriniz(görünmeyecek): ")
    yeni_sifre = getpass.getpass("Yeni şifrenizi giriniz(görünmeyecek): ")
    yeni_sifre_tekrar = getpass.getpass("Yeni şifrenizi tekrar giriniz(görünmeyecek): ")

    if yeni_sifre != yeni_sifre_tekrar:
      print("Yeni şifreler eşleşmiyor. Lütfen tekrar deneyin.")
      continue
       
    if yeni_sifre == mevcut_sifre:
       print("Yeni şifreniz eski şifrenizle aynı olamaz.")
       time.sleep(2)
       EkranTemizle()
       continue
    
    for yönetici in yonetici_listesi:
      if yönetici["kullaniciadi"] == kullaniciadi and yönetici["sifre"] == mevcut_sifre:
        yönetici["sifre"] = yeni_sifre
        print(f"{kullaniciadi} adlı kullanıcının şifresi başarıyla değiştirildi. Ana menüye yönlendiriliyorsunuz.")
        time.sleep(2)
        EkranTemizle()
        AnaMenu()
        return True
    print(f"İşlem başarısız. Kullanıcı adınızı veya şifrenizi kontrol edin.")
    time.sleep(3)
    EkranTemizle()
    SifreDegistir(yonetici_listesi)
    return False


#ALT YÖNETİCİLER İÇİN YÖNETİCİ MENÜSÜ (YETKİSİ DAHA AZ)
def yoneticimenu():
    yoneticimenu_yazi="""Sergi Düzenleme Araçları:
1)Sergiye yeni eser ekle
2)Sergiden eser çıkar
3)Eser güncelle\n
Etkinlik ve Eğitim Programı Araçları:
4)Etkinlik / Eğitim Programı oluştur.
5)Etkinlik / Eğitim Programı katılımcılarını görüntüle\n
6)Şifre değiştir
7)Ana menüye dön
"""

    EkranTemizle()
    print("YÖNETİCİ ARAÇLARI".center(120))
    print(yoneticimenu_yazi)
    while True:
        try:
            secim = input("Girmek istediğiniz menünün numarasını giriniz:")
            secim = int(secim) #sonradan int yapıyorum ki ilk ÖNCE harf giriş yapılırsa program hata vermesin.
          
        except:
            print("Geçersiz seçim. Tekrar deneyiniz:")
            continue
        if secim >=1 and secim <= 7:
                if secim == 1:
                   EkranTemizle()
                   eser_ekle()
                   break 
                if secim == 2:
                   eser_sil(yoneticimenu)
                   EkranTemizle()
                   break 
                if secim == 3:
                   eser_duzenle(GenelYoneticiMenu)
                   EkranTemizle
                   break 
                if secim == 4:
                   EkranTemizle()
                   etkinlik_ekle()
                   break
                if secim == 5:
                   EkranTemizle()
                   etkinlik_katilimci_goruntule()
                   break
                if secim == 6:
                    EkranTemizle()
                    SifreDegistir(yonetici_listesi)
                    break
                if secim == 7:
                    EkranTemizle()
                    AnaMenu()
                    break   #inputun devam etmemesi için break kullan
        else:
           print("Lütfen geçerli bir değer girin:")
 
           
#GENEL YÖNETİCİNİN MENÜSÜ. KULLANICI ADI: admin ŞİFRE: root YETKİSİ DAHA FAZLA.
def GenelYoneticiMenu():
    genelyoneticimenu_yazi="""Sergi Düzenleme Araçları:
1)Sergiye yeni eser ekle
2)Sergiden eser çıkar
3)Eser güncelle\n
Etkinlik ve Eğitim Programı araçları:
4)Etkinlik / Eğitim Programı oluştur
5)Etkinlik / Eğitim Programı kaldır
6)Etkinlik / Eğitim Programı katılımcılarını görüntüle\n
Yönetici araçları:
7)Şifre değiştir
8)Yeni yönetici ekle
9)Yönetici sil\n
10)Ana menüye dön
"""

    EkranTemizle()
    print("GENEL YÖNETİCİ ARAÇLARI".center(120))
    print(genelyoneticimenu_yazi)
    while True:
        try:
            secim = input("Girmek istediğiniz menünün numarasını giriniz:")
            secim = int(secim) #sonradan int yapıyorum ki ilk ÖNCE harf giriş yapılırsa program hata vermesin.
          
        except:
            print("Geçersiz seçim. Tekrar deneyiniz:")
            continue
        if secim >=1 and secim <= 10:
                if secim == 1:
                   EkranTemizle()
                   eser_ekle()
                   break 
                if secim == 2:
                   eser_sil(GenelYoneticiMenu)
                   EkranTemizle()
                   break
                if secim == 3:
                   eser_duzenle(GenelYoneticiMenu)
                   EkranTemizle
                   break
                if secim == 4:
                   EkranTemizle()
                   etkinlik_ekle()
                   break
                if secim == 5:
                    EkranTemizle()
                    print("Mevcut etkinliklerin listesi:")
                    for etkinlik in etkinlik_listesi:
                      print("Etkinlik ID:",etkinlik['etkinlik_id'],"Etkinlik adı:",etkinlik['etkinlik_adi'],"Etkinlik Türü:",etkinlik['etkinlik_turu'],"Etkinlik Tarihi:",etkinlik["etkinlik_tarihi"])
                    etkinlik_id = input("Silinecek etkinliğin numarasını giriniz:")
                    etkinlik_sil(etkinlik_id)
                if secim == 6:
                   EkranTemizle()
                   etkinlik_katilimci_goruntule()
                   break
                if secim == 7:
                    EkranTemizle()
                    SifreDegistir(yonetici_listesi)
                    break
                if secim == 8:
                    EkranTemizle()
                    yonetici_ekle()
                    break
                if secim == 9:
                    if len(yonetici_listesi) == 1:
                        EkranTemizle()
                        print()
                        print("Tek yönetici kaldı silme yapılamaz.")
                        time.sleep(2)
                        EkranTemizle()
                        GenelYoneticiMenu()
                    else:
                        EkranTemizle()
                        print("Mevcut yöneticilerin listesi:")
                        for yonetici in yonetici_listesi:
                            print(yonetici['kullaniciadi'])
                        kullaniciadi = input("Silinecek yönetinin kullanıcı adı:")
                        yonetici_sil(kullaniciadi)
                if secim == 10:
                    EkranTemizle()
                    AnaMenu()
                    break   #inputun devam etmemesi için break kullan
        else:
           print("Lütfen geçerli bir değer girin:")

#SİSTEMDE OLAN YÖNETİCİYİ SİLER EĞER SİSTEMDE ÖYLE BİR YÖNETİCİ YOKSA BULUNAMADI MESAJI VERİR
def yonetici_sil(kullaniciadi): 
    for i, yonetici in enumerate(yonetici_listesi):
        if yonetici["kullaniciadi"] == kullaniciadi:
          if kullaniciadi == "admin":
            print("Ana yönetici silinemez!")
            time.sleep(1)
            break
            GenelYoneticiMenu() 
            return
          else:
            del yonetici_listesi[i]
            print(f"{kullaniciadi} kullanıcı adlı yönetici silindi!")
            time.sleep(2)
            GenelYoneticiMenu()
            return
    print(f"{kullaniciadi} adlı yönetici sistemde bulunamadı.")
    time.sleep(2)
    GenelYoneticiMenu()
    
#YÖNETİCİLERİN YÖNETİCİ ARAÇLARINI KULLANABİLMESİ İÇİN GİRİŞ EKRANI 
def yonetici_giris(): 
  print("-YÖNETİCİ GİRİŞ EKRANI-".center(120))
  kullanici_adi = input("Kullanıcı Adı: ")
  sifre = getpass.getpass("Şifre (girerken görünmeyecek): ") #getpass şifrelerin ekranda gözükmemesini sağlıyor

  for yonetici in yonetici_listesi:
    if kullanici_adi == yonetici["kullaniciadi"] and sifre == yonetici["sifre"]:
      EkranTemizle()
      print(f"Hoşgeldiniz, {yonetici['kullaniciadi'].title()}!")
      time.sleep(2)
      if kullanici_adi == "admin":  # genel yönetici için GenelYoneticiMenu
        print(14*"\n","Hoşgeldiniz Genel Yönetici".center(120))
        time.sleep(2)
        GenelYoneticiMenu()
      else:  # Diğer kullanıcılar için yoneticimenu()
        yoneticimenu()
      return
  print("Yanlış kullanıcı adı veya şifre! Tekrar deneyiniz.")
  time.sleep(2)
  EkranTemizle()
  yonetici_giris()  # Hatalı girişlerde tekrar dener
  

#PROGRAMDAN ÇIKIŞ KISMI
def cikis():
    cikis_onay =str(input("Sistemden kapatılsın mı? (E/H):")).lower()
    if cikis_onay == "e":
        print("Kapanıyor...")
        time.sleep(1)
        EkranTemizle()
        print(14*"\n","Sistem kapandı. Çıkmak için herhangi bir tuşa basın.".center(120))
        print(13*"\n")
        quit()
    elif cikis_onay =="h":
        print("Kapanma işlemi iptal edildi. Ana menüye yönlendiriliyorsunuz...")
        time.sleep(2)
        EkranTemizle()
        AnaMenu()  # "H" tuşuna basılırsa menüye dön
    else:
        print("Geçersiz seçim, tekrar deneyin.")
        cikis()
        

#PROGRAMIN BAŞLANGIÇ FONKSİYONU, HOŞGELDİNİZ YAZISI
def giris():
    #Program genişliğini 120 satır olacak şekilde ayarladık
    for i in range (14):
        print(i*"\n","-HOŞGELDİNİZ-".center(120))
        time.sleep(0.05)
        EkranTemizle()
    print(14*"\n","-HOŞGELDİNİZ-".center(120))
    time.sleep(2)
    EkranTemizle()
    AnaMenu()

#ANA MENÜ    
def AnaMenu(): 
    anamenu = """1)Sanal Tur Rehberi:
-Müze içinde gezinin ve müze eserleri hakkında bilgiler alın. \n
2)Sanal Müze Yorumları:
-Sanal Müze'deki eserlere yapılan yorumları ve ziyaretçilerin favori eserlerini görün.\n
3)Etkinlikler ve Eğitim Programları
-Mevcut etkinlik veya eğitim programlarına kayıt olun. \n
4)Yönetici Araçları:
-Yönetici girişi yaparak sergileri düzenleyin, yeni eserler ekleyin veya mevcut eserleri kaldırın. \n
5)Çıkış
-Sanal Müze Sistemi ve Sergi Yönetim Sistemini kapatın. \n
"""  

    print("SANAL MÜZE REHBERİ VE SERGİ YÖNETİM SİSTEMİ".center(120,"-"))
    print(anamenu)
    while True:
        try:
            secim = input("Girmek istediğiniz menünün numarasını giriniz:")
            secim = int(secim) #sonradan int yapıyorum ki ilk ÖNCE harf giriş yapılırsa program hata vermesin.
          
        except:
            print("Geçersiz seçim. Tekrar deneyiniz:")
            continue
        if secim >=1 and secim <= 5:
                if secim == 1:
                    EkranTemizle()
                    SanalTurRehberi()
                    break
                if secim == 2:
                    EkranTemizle()
                    yorum_goruntule()
                    break
                if secim == 3:
                   EkranTemizle()
                   etkinlik_goruntule()
                   break
                if secim == 4:
                    print("Yönetici ekranına yönlendiriliyorsunuz...")
                    time.sleep(1.5)
                    EkranTemizle()
                    yonetici_giris()
                    break 
                if secim == 5:
                    cikis()
                    break   #inputun devam etmemesi ve döngüden çıkmak için break kullan
        else:
           print("Lütfen geçerli bir değer girin:")   
 
#ETKİNLİK OLUŞTURMAK İÇİN FONKSİYON. PROGRAM ID NUMARASINI ETKİNLİK LİSTESİ ÖĞE SAYISINA GÖRE ATAR.  YÖNETİCİLER KULLANABİLİR.     
def etkinlik_ekle(): 
   print("ETKİNLİK / EĞİTİM PROGRAMI OLUŞTUR".center(120))
   etkinlik_id = len(etkinlik_listesi)
   etkinlik_id = str(etkinlik_id+2) #sonradan +2 ekliyorum çakışma olmasın diye !?
   while True:
    etkinlik_adi = input("Etkinlik adı: ")
    if len(etkinlik_adi) == 0:
      print("Lütfen etkinlik adını girin.")
      continue
    else:
       while True:
          etkinlik_turu = input("Türü (Eğitim Programı/Etkinlik vs.):")
          if len(etkinlik_turu) == 0:
            print("Etkinlik Türü boş kalmamalıdır.")
            continue
          else:  
              while True:
                  etkinlik_tarihi = input("Etkinliğin / Programın gerçekleşeceği tarih:")
                  if len(etkinlik_tarihi) == 0:
                    print("Etkinlik Tarihi boş kalmamalıdır.")
                  else:
                    etkinlik = {'etkinlik_id': etkinlik_id,'etkinlik_adi': etkinlik_adi, 'etkinlik_turu': etkinlik_turu, 'etkinlik_tarihi': etkinlik_tarihi}
                    etkinlik_listesi.append(etkinlik)
                    print("Kayıt başarılı! Ana menüye yönlendiriliyorsunuz...")
                    time.sleep(2)
                    AnaMenu()
                    break
 
#ETKİNLİK SİLMEK İÇİN FONKSİYON. YÖNETİCİLER SİLEBİLİR.
def etkinlik_sil(etkinlik_id):
    for i, etkinlik in enumerate(etkinlik_listesi):
        if etkinlik["etkinlik_id"] == etkinlik_id:
            del etkinlik_listesi[i]
            #katılımcıların da silinmesi gerekecek
            for j, katilimci in enumerate(katilimci_listesi):
               if katilimci['kayit_etkinlik_id'] == etkinlik_id:
                  del katilimci_listesi[j]
                    
            print(f"{etkinlik_id} numaralı etkinlik silindi!")
            time.sleep(2)
            EkranTemizle()
            GenelYoneticiMenu()
            return
    print(f"{etkinlik_id} numaralı etkinlik bulunamadı.")
    time.sleep(2)
    GenelYoneticiMenu()
    
 #KULLANICILARA SİSTEMDEKİ ETKİNLİKLERİ GÖSTERİR. HERKES KULLANABİLİR.    
def etkinlik_goruntule(): 
    print("ETKİNLİKLER VE EĞİTİM PROGRAMLARI".center(120))
    print("Mevcut etkinlikler ve eğitim programları:")
    if len(etkinlik_listesi) == 0:
        print("Yakın zamanda etkinlik yok. Ana menüye yönlendiriliyorsunuz...")
        time.sleep(3)
        EkranTemizle()
        AnaMenu()
    else:
        for etkinlik in etkinlik_listesi:
         print("Etkinlik ID:",etkinlik['etkinlik_id'],"Etkinlik adı:",etkinlik['etkinlik_adi'],"Etkinlik Türü:",etkinlik['etkinlik_turu'],"Etkinlik Tarihi:",etkinlik["etkinlik_tarihi"])
    print("1)Kayıt yap \n2)Ana menüye dön")
    while True:
        try:
                secim = input("Girmek istediğiniz menünün numarasını giriniz:")
                secim = int(secim) 
        except:
                print("Geçersiz seçim. Tekrar deneyiniz:")
                continue
        if secim >=1 and secim <= 2:
                    if secim == 1:
                        EkranTemizle()
                        etkinlik_kayit()
                        break
                    if secim == 2:
                        EkranTemizle()
                        AnaMenu()
                        break

#KULLANICILARA ETKİNLİKLERE KAYIT OLMA İMKANI VERİR 
def etkinlik_kayit():
   kayit_edilebilir_etkinlik_idleri = []
   for etkinlik in etkinlik_listesi:
     kayit_edilebilir_etkinlik_idleri.append(etkinlik["etkinlik_id"])

   print("ETKİNLİK / EĞİTİM PROGRAMINA KAYIT OL".center(120))
   while True:
      isim_soyisim = input("Adınız soyadınız: ")
      if len(isim_soyisim) == 0:
         print("Adınız soyadınız boş kalmamalı.")
         continue
      else:
         while True:
            kayit_etkinlik_id = input("Kayıt olunacak etkinliğin/programın ID'sini giriniz:")
            if len(kayit_etkinlik_id) == 0:
               print("Geçersiz giriş tekrar deneyin")
               continue
            while True:
                   if etkinlik["etkinlik_id"] in kayit_edilebilir_etkinlik_idleri:
                       katilimci = {'isim_soyisim': isim_soyisim,'kayit_etkinlik_id': kayit_etkinlik_id}
                       katilimci_listesi.append(katilimci)
                       print("Kayıt başarılı! Ana menüye yönlendiriliyorsunuz...")
                       time.sleep(2)
                       EkranTemizle()
                       AnaMenu()
                       break
                   else:
                       print("Geçersiz ID. Tekrar deneyin.")
                       time.sleep(1)
                       EkranTemizle()
                       etkinlik_goruntule()
                       break
                
#SİSTEMDEKİ ETKİNLİKLERE KATILAN (VARSA) KATILIMCILARI GÖSTERİR
def etkinlik_katilimci_goruntule():
   print("Mevcut etkinlikler/programlar:\n")
   for etkinlik in etkinlik_listesi:
    print("-ID:",etkinlik['etkinlik_id'],"Etkinlik adı:",etkinlik['etkinlik_adi'],"Etkinlik Türü:",etkinlik['etkinlik_turu'],"Etkinlik Tarihi:",etkinlik["etkinlik_tarihi"])
   print("\n\nKatılımcılar ve katıldıkları etkinliklerin programların ID'leri\n")
   for katilimci in katilimci_listesi:
     print("-İsim soyisim:", katilimci['isim_soyisim'], "ID:", katilimci['kayit_etkinlik_id'])
   input("Geri dönmek için herhangi bir tuşa basın:")
   yoneticimenu()
 
#İSTENEN SERGİYE YENİ ESER EKLER. YÖNETİCİLER KULLANABİLİR.   
def eser_ekle():
      print("SERGİYE ESER EKLE".center(120))  
      eser_adi = input("Eser adı: ")
      sanatci = input("Sanatçı:")
      eser_tarihi = input("Tarihi: ")
      eser_aciklamasi = input("Eser açıklaması(Tırnak işareti kullanmayın): ")

      eser = {"eser_adi": eser_adi, "sanatci": sanatci, "eser_tarihi": eser_tarihi, "eser_aciklamasi": eser_aciklamasi}
      sergiler = """1)Tablolar
2)Heykeller
3)Yazıtlar
4)Lahitler
5)Mozaikler
6)Hazineler
7)Kıyafetler
8)Savaş aletleri
    """
      print("Mevcut sergiler:")
      print(sergiler)
      while True: 
        try:
            secim = input("Eser hangi sergiye eklenecek? (Numarasını yazın):")
            secim = int(secim)   
        except:
            print("Geçersiz seçim. Tekrar deneyiniz:")
            continue
        if secim >=1 and secim <= 8:
                    if secim == 1:
                        tablolar.append(eser)
                        break
                    if secim == 2:
                        heykeller.append(eser)
                        break
                    if secim == 3:
                        yazitlar.append(eser) 
                    if secim == 4:
                        lahitler.append(lahitler)
                        break
                    if secim == 5:
                        mozaikler.append(eser)
                        break
                    if secim == 6:
                        hazineler.append(eser)
                        break
                    if secim == 7:
                        kiyafetler.append(eser)
                        break  
                    if secim == 8:
                        savas_aletleri.append(eser)
                        break
      print("Eser başarıyla veritabanına eklendi! Devam etmek için herhangi bir tuşa basın...")
      input()
      EkranTemizle()
      yoneticimenu()
      
         
zeminkat = """
                            ┌───────────────┬────────────────┬───────────────┬──────────────┐
                            │               │                │               │              │   
                            │    ┌───────┐  │                │               │              │   
                            │    │       │  │       (4)      │      (5)      │              │   
                            │    │  ┌─┐  │  │    HEYKELLER   │    YAZITLAR   │              │   
                            │    ▼  │ │  │  │                │               │              │   
                            │       │ │  │  │                │               │              │   
                            ├───────┘    │  ├──────    ──────┴─────    ──────┤              │   
                            │      (1)                                       │     (6)      │   
                            │  ÜST KATA ÇIK                                        ÇOK      │   
                            │                            KORİDOR                  AMAÇLI    │   
                            │                                                     SALON     │   
                            │                                                               │   
                            │               ├──────    ──────┬─────    ──────┤              │   
                            │               │                │               │              │   
                            │               │                │     (3)       │              │   
                            │               │      (2)       │    SAVAŞ      │              │   
                            │               │    TABLOLAR    │   ALETLERİ    │              │   
                            │      (7)      │                │               │              │   
                            │     ÇIKIŞ     │                │               │              │
                            │   ┌──   ──┐   │                │               │              │   
                            └───┴───────┴───┴────────────────┴───────────────┴──────────────┘"""
    
birincikat = """
                            ┌───────────────┬────────────────┬──────────────────────────────┐    
                            │               │                │                              │    
                            │   ┌────────┐  │                │                              │    
                            │   │        │  │      (3)       │             (4)              │    
                            │   │   ┌─┐  │  │   HAZİNELER    │         KIYAFETLER           │    
                            │   │   │ │  │  │                │                              │    
                            │   │   │ │     │                │                              │    
                            │   ▼     └─────┴──────    ──────┴─────────────     ────────────┤    
                            │     (1)                                                       │    
                            │  ALT KATA İN                                                  │    
                            │                              KORİDOR                          │    
                            │                                                               │    
                            │                                                               │    
                            ├────────────       ─────────────┬───────────       ────────────┤    
                            │                                │                              │    
                            │                                │                              │    
                            │               (2)              │            (5)               │    
                            │            LAHİTLER            │         MOZAİKLER            │    
                            │                                │                              │    
                            │                                │                              │    
                            │                                │                              │    
                            └────────────────────────────────┴──────────────────────────────┘    
    """

#SANAL MÜZENİN ZEMİN KAT PLANINI VE SERGİLERİNİ GÖSTERİR
def zemin_kat_rehber(): 
    print("Şu anda zemin kattasınız. Sergilerin üzerindeki numaraları tuşlayarak o sergiye gidebilirsiniz.")
    print(zeminkat)
    while True: 
        try:
            secim = input("Gitmek istediğiniz yerin numarasını tuşlayın:")
            secim = int(secim)   
        except:
            print("Geçersiz seçim. Tekrar deneyiniz:")
            continue
        if secim >=1 and secim <= 7:
                    if secim == 1:
                        print("Üst kata çıkıyorsunuz...")
                        time.sleep(1)
                        EkranTemizle()
                        print("SANAL TUR REHBERİ".center(120))
                        birinci_kat_rehber()
                        break
                    if secim == 2:
                        EkranTemizle()
                        sergi_goruntule(tablolar,"TABLOLAR",zemin_kat_rehber)
                        break
                    if secim == 3:
                        EkranTemizle()
                        sergi_goruntule(savas_aletleri,"SAVAŞ ALETLERİ",zemin_kat_rehber)
                        break
                    if secim == 4:
                        EkranTemizle()
                        sergi_goruntule(heykeller,"HEYKELLER",zemin_kat_rehber)
                        break
                    if secim == 5:
                        EkranTemizle()
                        sergi_goruntule(yazitlar,"YAZITLAR",zemin_kat_rehber)
                        break
                    if secim == 6:
                        EkranTemizle()
                        print("ÇOK AMAÇLI SALON".center(120))
                        print("Etkinlikler ve eğitim programları burada olur. Ana menüden kayıt yaptırabilirsiniz.")
                        print("Mevcut etkinlikler/programlar:")
                        for etkinlik in etkinlik_listesi:
                          if len(etkinlik_listesi) == 0:
                              print("Yakın zamanda etkinlik yok. Daha sonra tekrar uğrayın.")
                          else:
                              print("-ID:",etkinlik['etkinlik_id'],"Etkinlik adı:",etkinlik['etkinlik_adi'],"Etkinlik Türü:",etkinlik['etkinlik_turu'],"Etkinlik Tarihi:",etkinlik["etkinlik_tarihi"])
                        print("\nGeri dönmek için herhangi bir tuşa basın.")
                        input()
                        EkranTemizle()
                        zemin_kat_rehber()
                        break
                    if secim == 7:

                        while True: 
                               try:
                                secenek = input("Sanal müzeyi ziyaret ettiğiniz için teşekkür ederiz. Yorum yapmak ister misiniz? (E/H):").upper()
                               except:
                                    print("Geçersiz seçim. Tekrar deneyiniz:")
                                    continue
                               if secenek == "E":
                                   EkranTemizle()
                                   yorum_yap()
                                   break
                               if secenek == "H":
                                   print("Ana menüye yönlendiriliyorsunuz...")
                                   time.sleep(2)
                                   EkranTemizle()
                                   AnaMenu()
                                   break
                        
                        time.sleep(3)
                        EkranTemizle()
                        AnaMenu()

#SANAL MÜZENİN BİRİNCİ KAT PLANINI VE SERGİLERİNİ GÖSTERİR                    
def birinci_kat_rehber(): 
    print("Şu anda birinci kattasınız. Sergilerin üzerindeki numaraları tuşlayarak o sergiye gidebilirsiniz.")
    print(birincikat)
    while True: 
        try:
            secim = input("Gitmek istediğiniz yerin numarasını tuşlayın:")
            secim = int(secim)   
        except:
            print("Geçersiz seçim. Tekrar deneyiniz:")
            continue
        if secim >=1 and secim <= 5:
                    if secim == 1:
                        print("Alt kata iniyorsunuz...")
                        time.sleep(1)
                        EkranTemizle()
                        print("SANAL TUR REHBERİ".center(120))
                        zemin_kat_rehber()
                        break
                    if secim == 2:
                        EkranTemizle()
                        sergi_goruntule(lahitler,"LAHİTLER",birinci_kat_rehber)
                        break
                    if secim == 3:
                        EkranTemizle()
                        sergi_goruntule(hazineler,"HAZİNELER",birinci_kat_rehber)
                        break 
                    if secim == 4:
                        EkranTemizle()
                        sergi_goruntule(kiyafetler,"KIYAFETLER",birinci_kat_rehber)
                        break
                    if secim == 5:
                        EkranTemizle()
                        sergi_goruntule(mozaikler,"MOZAİKLER",birinci_kat_rehber)
                        break
 
#SANAL TUR REHBERİNİN BAŞLANGIÇ KISMI                    
def SanalTurRehberi():
    print("SANAL TUR REHBERİ".center(120))
    print("Sanal tur rehberine hoşgeldiniz! Sanal müzemizin sanal katlarında sergi sergi gezebilir, eserlere göz atabilirsiniz.")
    time.sleep(1)
    zemin_kat_rehber()
 
 #MÜZENİN SERGİ ESERLERİNİ GÖRÜNTÜLER.  parametreler: çağıralacak liste için sergi, onun başlığı için sergi_baslik, bulunduğu kata dönmesi için donus_kati    
def sergi_goruntule(sergi,sergi_baslik,donus_kati): 
    print(sergi_baslik.center(120))
    genislik = 120
    for i in range(len(sergi)):  # Her eseri işlemek için döngüden geçin
        eser = sergi[i]  # Her eseri ayrı bir değişkene atayın
        print(f"\n---{i+1}. Eser ---")
        print(f"Eser adı: {eser['eser_adi']}")
        print(f"Sanatçı: {eser['sanatci']}")
        print(f"Tarihi: {eser['eser_tarihi']}")
        eser_aciklama = (f"Açıklama: {eser['eser_aciklamasi']}")
        ekrana_sigan_aciklama = textwrap.fill(eser_aciklama,genislik)
        print(ekrana_sigan_aciklama)
    print("-Geri dönmek için herhangi bir tuşa basın-")
    input()
    EkranTemizle()
    donus_kati()
    return

     
yorumlar = [{"isim": "Metehan Kendirlioğlu","favorieserler":"İskender Mozaiği, Düşünen Adam Heykeli","yorum":"Müzeyi genel olarak çok beğendim. İhtişamlı eserler vardı. İskender  Mozaiği çok görkemliydi. Kesinlikle ziyaret etmelisiniz."},
            {"isim": "Ceren","favorieserler":"Mona Lisa","yorum":"Mona Lisa'nın karşısında saatlerce durabilirdim. Her seferinde yeni bir şey keşfediyordum. Bu tablo sadece bir sanat eseri değil, aynı zamanda bir gizem, bir duygu yoğunluğu."},
            {"isim": "Emre","favorieserler":"Terracotta ordusu","yorum": "Her askerin yüzünde farklı bir duygu var. Bazıları kararlı, bazıları korkmuş, bazıları ise sadece boş bakıyorlar. Bu askerler, imparator Qin'i korumak için sonsuza kadar bu mezarda duracaklar."}]

#KULLANICILARIN VARSA FAVORİ ESERLERİNİ VE YORUMLARINI BELİRTME OLANAĞI TANIR
def yorum_yap(): 
      print("YORUM YAP".center(120))
      while True:
        isim = input("Adınız (Zorunlu değildir. Boş geçebilirsiniz.):")
        if len(isim) == 0:
            isim = "Anonim"
        favorieserler = input("Favori eserleriniz var mı? Varsa yazınız:")
        if len(favorieserler) == 0:
            favorieserler = "Yok"
        while True:
          kullanici_yorum = input("Yorumlarınız ve görüşleriniz:")
          if len(kullanici_yorum) == 0:
            print("Yorum boş kalamaz.")
          else:
            yorum = {"isim": isim,"favorieserler": favorieserler,"yorum": kullanici_yorum}
            yorumlar.append(yorum)
            print(f"Yorumunuz kaydedildi. Ana menüye yönlendiriliyorsunuz...")
            time.sleep(2)
            EkranTemizle()
            AnaMenu()
            break

#YORUM YAPAN KULLANICILARIN YORUMLARI BURADA GÖRÜNTÜLENİR      
def yorum_goruntule(): 
    print("YORUMLAR".center(120))
    genislik = 120
    for yorum in yorumlar: 
        print(f"------Yorum------")
        print(f"Ziyaretçi: {yorum['isim']}")
        print(f"Favori eserleri: {yorum['favorieserler']}")
        yorum_ekrana_sigdirlacak = (f"Yorumu:{yorum['yorum']}")
        ekrana_sigan_yorum = textwrap.fill(yorum_ekrana_sigdirlacak, genislik)
        print(ekrana_sigan_yorum)
    print("------------------------------------\nGeri dönmek için enter tuşuna basın\n------------------------------------")
    input()
    EkranTemizle()
    AnaMenu()

#İSTENEN ESERİ SİLER. YÖNETİCİLER KULLANABİLİR
def eser_sil(donulecek_menu):
  eser_adi = input("Silmek istediğiniz eserin adını giriniz: ").lower()

  for eser in tablolar:
    if eser["eser_adi"].lower() == eser_adi:
      tablolar.remove(eser)
      print(f"{eser_adi.title()} adlı eser başarıyla silindi!")
      time.sleep(2)
      EkranTemizle()
      donulecek_menu()
      
  print(f"{eser_adi} adlı eser bulunamadı.")
  time.sleep(2)
  EkranTemizle()
  donulecek_menu()
 
#İSTENEN ESERİN İSTENEN DEĞERİNİ DÜZENLEMEYE YARAR. YÖNETİCİLER KULLANABİLİR 
def eser_duzenle(donulecek_menu): #istenen eser üzerinde değişiklik yapma olanağı verir
  EkranTemizle()
  print("ESER DÜZENLE".center(120))
  eser_adi = input("Düzenlemek istediğiniz eserin adını giriniz: ").lower()

  for i, eser in enumerate(tablolar):
    if eser["eser_adi"].lower() == eser_adi:
      print(f"---Eser Bilgileri---")
      print(f"Eser adı: {eser['eser_adi']}")
      print(f"Sanatçı: {eser['sanatci']}")
      print(f"Tarihi: {eser['eser_tarihi']}")
      print(f"Açıklama: {eser['eser_aciklamasi']}")

      secim = input("""
Hangi bilgileri değiştirmek istiyorsunuz?
1. Eser adı
2. Sanatçı
3. Tarihi
4. Açıklama
5. Yönetici menüsüne dön
Seçiminizi giriniz: """)

      if secim == "1":
        yeni_eser_adi = input("Yeni eser adını giriniz: ")
        eser["eser_adi"] = yeni_eser_adi
        print(f"{eser_adi.title()} adlı eserin adı başarıyla {yeni_eser_adi} olarak değiştirildi!")
        time.sleep(2)
        EkranTemizle()
        donulecek_menu()
      elif secim == "2":
        yeni_sanatci = input("Yeni sanatçı adını giriniz: ")
        eser["sanatci"] = yeni_sanatci
        print(f"{eser_adi.title()} adlı eserin sanatçısı başarıyla {yeni_sanatci} olarak değiştirildi!")
        time.sleep(2)
        EkranTemizle()
        donulecek_menu()
      elif secim == "3":
        yeni_tarih = input("Yeni tarihi giriniz: ")
        eser["eser_tarihi"] = yeni_tarih
        print(f"{eser_adi.title()} adlı eserin tarihi başarıyla {yeni_tarih} olarak değiştirildi!")
        time.sleep(2)
        EkranTemizle()
        donulecek_menu()
      elif secim == "4":
        yeni_aciklama = input("Yeni açıklamayı giriniz: ")
        eser["eser_aciklamasi"] = yeni_aciklama
        print(f"{eser_adi.title()} adlı eserin açıklaması başarıyla değiştirildi!")
        time.sleep(2)
        EkranTemizle()
        donulecek_menu()
      elif secim == "5":
        EkranTemizle()
        donulecek_menu()
        
      else:
        print("Geçersiz seçim.")
        time.sleep(1)
        EkranTemizle()
        donulecek_menu()

  print(f"{eser_adi} adlı eser bulunamadı.")


if __name__ == "__main__":
    giris()
#PROGRAM SONU
    