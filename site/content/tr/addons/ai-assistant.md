---
title: SAP Business One için XEI Yapay Zekâya Sor – Verilerinizle ilgili soruları doğal dille sorun
description: SAP Business One içinde, şirket verileriyle ilgili soruları metin, tablo ve Excel dosyalarıyla yanıtlayan, onaylanmak üzere değişiklikler ve taslaklar hazırlayan bir yapay zekâ asistanı.
lang: tr
prodotto: XEI.AIAssistant
stato: approvato
---

# SAP Business One için XEI Yapay Zekâya Sor

**SAP Business One verileriyle ilgili sorular, konuşur gibi yazılır.** SAP Business One içindeki bir pencereye soru
yazılır; asistan şirket verilerini kullanıcının yetkileriyle okur ve metin ve tablolarla yanıt verir.

## Tanım

Hazır bir raporda olmayan bir bilgiyi almak için bir sorgu yazmak ya da birinden istemek gerekir. XEI Yapay Zekâya Sor
ile bir soru yeterlidir, örneğin «Bu yıl en yüksek cirolu 5 müşteri hangileri?»:

- **belgeleri, ana verileri ve kullanıcı tablolarını** kullanıcının SAP yetkileriyle okur; toplam, ortalama,
  gruplama ve ortalama teslimat ya da ödeme süresi gibi tarihler arası hesaplar yapar;
- yanıt tablolarında belgeler, iş ortakları ve kalemler SAP'nin **sarı okuna** sahiptir: bir tıklama nesneyi açar;
- eklenen **PDF, Excel ve CSV dosyalarını** okur ve sonuçlarla **Excel** ya da CSV dosyaları oluşturur;
- **SAP Business One'ın nasıl kullanıldığına** dair sorulara da yanıt verir ve **bilgi arşivinde** toplanan şirket
  kılavuzlarını ve prosedürlerini kullanır;
- **ana verilerde değişiklikler** ve **taslak teklifler ve siparişler** önerir; bunlar SAP'ye yalnızca kullanıcı
  onayladıktan sonra ve yalnızca süper kullanıcı etkinleştirmişse yazılır;
- kullanımın **aylık bir üst sınırı** vardır; süper kullanıcılar bunu kullanıcı grupları ve tek tek kullanıcılar
  arasında paylaştırır.

Yapay zekâ hizmetini XEI, XEI yapay zekâ hizmetiyle sağlar. Sorular ve yanıt için okunan veriler, hizmete, ancak bir
süper kullanıcı şirketi etkinleştirdikten sonra gönderilir; hizmet bunları Avrupa Birliği dışında da işleyebilir; yapılandırmada hariç tutulan tablolar ve alanlar hiçbir
zaman dışarı çıkmaz.

## Gereksinimler

| | |
|---|---|
| SAP Business One | 10.0 veya üzeri |
| Veritabanı | Microsoft SQL Server veya SAP HANA (SAP HANA'da kurulum sırasında bir test yapılması önerilir) |
| Sistem | SAP istemcisinin bulunduğu bilgisayarda Microsoft .NET Framework 4.8 |
| Ağ | XEI yapay zekâ hizmetine internet erişimi |
| Programın dilleri | İtalyanca, İngilizce, Almanca, Fransızca, İspanyolca, Türkçe |
| Kurulum | SAP Business One Extension Manager |
| Lisans | XEI lisans kodu |

XEI Yapay Zekâya Sor yakında kullanıma sunulacak: bilgi almak için «Bilgi iste» düğmesini kullanın.
