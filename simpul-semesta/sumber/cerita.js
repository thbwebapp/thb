// cerita.js - naskah orisinal Simpul Semesta. Tanda: '= judul | dunia', '> tempat', 'tokoh (Klip): kalimat', '* sinematik', '! tugas'
// P = karakter utama yang sedang dimainkan (lima pilihan kalimat menurut sifat: tegas / ceria / tenang / jenaka / lembut). A, B = pemandu dunia.
export const ORANG = {
  gulit: ['m:gulita_kecil', 'Gulit', 1.5], pengurai: ['m:gulita', 'Sang Pengurai', .62], bayang: ['m:palagan_bayang_resi', 'Utusan Pengurai', .8], bapak: ['warga_pria', 'Pak Jaka', .85], ibu: ['warga_wanita', 'Bu Sari', 1.15], bocah: ['bocah_laki', 'Dimas', 1.5], gadis: ['bocah_perempuan', 'Tiara', 1.55], kakek: ['warga_kakek', 'Mbah Karto', .75], tuyul: ['m:palagan_tuyul', 'Pencuri Kilau', 1.4]
};
export const PEMANDU = { nusa: ['kakek_panca', 'damar', 'laras'], kagari: ['kaizen', 'lin', 'mirei'], voltara: ['hiroto', 'chika', 'rei'], argentia: ['aurelia', 'talia', 'soraia'], nokturna: ['soraia', 'selene', 'rasi'], cakarangin: ['rakael', 'taka', 'wira'], lentera: ['yuna', 'kunang', 'kazumi'] };
// pembuka yang berbeda untuk setiap karakter pertama
export const AWAL = {
  narumi: 'Aku mengejar badai terbesar musim ini sampai ke Kagari. Saat sabitku membelahnya, yang jatuh bukan hujan, melainkan potongan langit.|Badai itu kabur lewat retakan. Tidak ada buruan yang boleh lolos dariku, apalagi yang membawa langit orang.',
  rasi: 'Astrolabku tidak pernah salah. Tadi malam satu komet berbelok, lalu berhenti di tengah langit sambil meninggalkan lubang.|Jadi aku mengisi bekal, mengencangkan syal, dan mengejar komet yang tersesat itu.',
  puspa: 'Di puncak tarianku, semua mawar di taman istana mekar bersamaan, lalu membeku. Pedangku berhenti di udara, menyentuh sehelai benang.|Dari robekan itu terdengar orang meminta tolong. Penari tidak meninggalkan panggung yang terluka.',
  kaien: 'Gunung yang kujaga padam dalam satu tarikan napas. Laharnya tersedot ke dalam retakan hitam.|Pendekar tanpa gunung tetap pendekar. Aku akan mengambil apinya kembali.', mirei: 'Daun maple gugur ke atas. Aku berhenti menari dan melihat musim tertarik masuk ke langit.|Kalau musim gugur bisa dicuri, berarti ia juga bisa dijemput pulang.', lin: 'Rumpun bambuku berbisik satu kata yang sama sepanjang malam: robek.|Guruku bilang bambu tidak pernah bohong. Maka aku mengambil tongkat dan berjalan.', kaizen: 'Seratus musim aku memukul batu yang sama. Hari ini batu itu retak sebelum kusentuh.|Ada yang memukul dunia ini dari sisi lain. Aku ingin melihat wajahnya.',
  hiroto: 'Jembatan utama Voltara runtuh. Kutahan dengan dua tangan sampai orang terakhir menyeberang.|Baja yang kutahan bukan patah karena berat. Baja itu lupa cara menjadi baja.', sumire: 'Kebun atap sekolah layu dalam semenit, kecuali satu tunas yang tumbuh dari retakan udara.|Tunas itu menunjuk ke satu arah. Aku mengikutinya.', rei: 'Turbinku berputar mundur di langit Voltara, dan aku jatuh menembus awan yang bukan milik kota ini.|Untung aku pandai jatuh. Sekarang aku harus pandai mencari jalan.', ryuuto: 'Petir di darahku menjawab guntur yang datang dari luar dunia.|Selama ini aku menahan naga itu. Kali ini aku akan bertanya siapa yang memanggilnya.', chika: 'Konserku penuh, lalu semua suara hilang. Bukan sunyi. Suaranya dicabut seperti benang.|Panggung tanpa suara itu menyebalkan. Akan kurebut lagi, satu nada demi satu nada.', kenjiro: 'Bayanganku pergi lebih dulu sebelum aku melangkah. Ia masuk ke celah di dinding gang.|Orang boleh mencuri apa saja dariku, kecuali bayanganku.',
  chiaki: 'Semua kamera Voltara mati selama satu detik. Bagi orang lain itu gangguan kecil. Bagiku, seseorang telah mencuri satu detik.|Jejaknya berakhir di langit yang retak. Tidak ada kata sandi di sana, jadi aku langsung masuk.',
  ren: 'Ranselku mekar sendiri tengah malam, padahal kuncinya ada di sakuku. Ia menunjuk ke langit, lalu batuk asap.|Mesin yang baik tahu kapan dunia rusak. Aku cuma tukang yang ikut sambil membawa obeng.',
  kirara: 'Tiap fajar aku naik menembus awan untuk mendengar langit bernapas. Pagi ini langit menahan napasnya.|Ada robekan di tempat matahari seharusnya terbit. Kalau langit tidak berani bernyanyi, biar aku yang mulai.',
  rei_nol: 'Tengah malam, semua jam di bengkelku berhenti bersamaan. Semenit kemudian semuanya berdentang, padahal pegasnya tidak ada yang kuputar.|Jam sakuku menunjuk angka yang tidak ada di muka jam: nol. Kukencangkan baut lenganku, lalu kuikuti arah jarumnya.',
  kaiya: 'Ombak di Pantai Voltara surut dan tidak kembali. Yang tertinggal di pasir hanya pantulan langit, dan pantulan itu retak.|Penjaga pantai tidak menunggu laut pulang sendiri. Kusiapkan drone, lalu kujemput ombaknya.',
  saburo: 'Aku sedang menumpang tidur di gudang jerami ketika daun di luar gugur ke atas. Kukira masih mimpi, sampai sandalku ikut naik.|Satu tambalan haoriku terbang ke langit yang robek. Itu kain pemberian nenek di desa pertama. Harus kuambil kembali.',
  aurelia: 'Lonceng Kastil Argent berdentang tiga belas kali, dan Ratu tidak bangun lagi.|Aku bersumpah menjaga fajar kerajaan ini. Fajar itu kini tersangkut di langit yang retak.', talia: 'Perisaiku menahan sesuatu yang tidak terlihat semalaman. Paginya, ada goresan berbentuk benang.|Gerbang ini kutitipkan pada kawan. Aku harus menjaga gerbang yang lebih besar.', soraia: 'Aku menghitung bintang tiap malam. Semalam jumlahnya berkurang tujuh.|Tujuh bintang, tujuh dunia. Hitunganku tidak pernah kebetulan.', selene: 'Anak panahku terbang ke bulan dan tidak pernah turun.|Yang turun justru sehelai benang perak, dan di ujungnya ada nama yang belum kukenal.',
  rakael: 'Angin selalu memberi tahu jalan pulang. Pagi ini angin diam.|Pengembara tidak takut tersesat. Yang kutakuti adalah rumah yang ikut hilang.', taka: 'Elangku kembali membawa sehelai bulu burung yang tidak ada di dunia mana pun yang kukenal.|Ia terus menoleh ke langit yang robek. Baiklah, Sobat, kita berangkat.', wira: 'Aku sedang tidur siang di dahan paling enak ketika dahannya pindah ke dunia lain.|Mengganggu tidur macan itu ada harganya. Mari kita tagih.', yuna: 'Seribu lentera padam bersamaan, kecuali satu yang kupegang.|Setiap lentera adalah janji. Aku akan mengantarkan apinya ke semua janji yang gelap.', kunang: 'Kunang-kunang di telagaku berbaris membentuk panah. Mereka menunjuk retakan di atas air.|Topengku bergetar. Ia ingat tempat itu, walau aku tidak.', kazumi: 'Hujan turun ke samping. Payungku protes.|Penjaga hujan yang baik harus tahu ke mana hujannya pergi. Jadi kuikuti saja, sambil basah.'
};
const PROLOG = `= Langit yang Robek | awal
> desa
* pembuka
gulit (Meringkuk): Jangan pukul! Aku memang hitam, tetapi aku bukan musuhmu. Namaku Gulit.
P: Bicara cepat. Apa yang terjadi pada langit? / Wah, bayangan bisa bicara! Kamu tahu soal langit itu? / Kamu tahu sesuatu tentang retakan itu. Ceritakan pelan-pelan. / Hari yang aneh. Langit robek, lalu bayangan minta kenalan. / Jangan takut, Gulit. Kamu terluka? Ceritakan padaku.
gulit: Itu incursion. Dunia-dunia yang seharusnya terpisah saling bertabrakan. Kami menyebutnya Retakan.
gulit: Tiap dunia punya satu permata yang menahan benangnya. Sekarang tujuh permata itu kotor, jadi benangnya lepas.
P: Kalau begitu kita bersihkan ketujuhnya. / Tujuh permata, tujuh petualangan. Ayo! / Murnikan permatanya, maka benangnya tersambung lagi. Aku mengerti. / Bersih-bersih antardunia. Kenapa tidak ada yang bilang ini kerja bakti? / Pasti banyak yang ketakutan di sana. Kita harus menolong mereka.
gulit: Awas! Retakan memuntahkan sesuatu!
! lawan gulita 3
gulit (Lahap): Kamu kuat sekali. Pasang senjata yang lebih bagus di menu Karakter, kekuatanmu akan bertambah lagi.
gulit: Kumpulkan Koin Simpul, lalu tarik benang di menu Tenun. Orang-orang dari dunia lain bisa datang membantumu.
P: Aku tidak akan berhenti sebelum semuanya pulih. / Semakin ramai semakin seru! / Setiap orang yang datang pasti membawa kisahnya sendiri. / Asal mereka tidak menghabiskan bekalku. / Aku akan menyambut mereka semua.`;
const BAB = {
  nusa: `= Purnama yang Tidak Turun | nusa
> desa
A: Purnama seharusnya terbenam tiga hari lalu, Nak. Ia tersangkut di sana, di atas candi.
B: Tanpa pergantian malam, warga tidak bisa tidur. Nelayan pun salah membaca pasang.
P: Tunjukkan jalannya. / Bulan yang malas turun? Aku harus lihat! / Bulan dan permata pasti terhubung. Kita mulai dari jejaknya. / Tiga hari tanpa tidur? Pantas semua orang menguap. / Istirahatlah. Biar kami yang berjaga malam ini.
> sawah
B: Para petani melihat Mutiara Purnama pecah. Serpihannya jatuh ke teras sawah.
! ambil 5 Serpihan Mutiara
bocah: Aku menemukan satu di sarang bebek! Bebeknya marah, tapi aku lari kencang.
> candi
A: Empat lampu candi harus dinyalakan sesuai urutan leluhur. Aku lupa urutannya, tapi lampunya ingat.
! teka
A: Nah! Aku ingat sekarang. Tentu saja setelah kamu selesai.
> arena
bayang: Kisah kampung kecil tidak perlu selesai. Biarkan bulannya menggantung selamanya.
P: Tidak ada kisah yang terlalu kecil. / Kampung ini justru punya cerita paling seru! / Yang kecil pun punya hak untuk selesai. / Kamu pasti belum pernah coba klepon di sini. / Setiap rumah di sini penuh orang yang saling menyayangi.
* duel P bos
! bos
* murni
A: Purnama turun juga. Dengar, jangkrik mulai bernyanyi. Malam sudah kembali.`,
  kagari: `= Musim yang Dicuri | kagari
> desa
A: Tungku kami dingin dan daun gugur ke atas. Ada yang mencuri panas dari gunung ini.
B: Pencurinya bernama Banaspati Kawah. Dulu ia penjaga api, sebelum permatanya ternoda.
P: Penjaga yang tersesat harus disadarkan. / Gunung api kedinginan? Kasihan sekali! / Jadi ia bukan jahat. Ia tersesat. / Daun jatuh ke atas itu gampang disapu, sebenarnya. / Kita selamatkan penjaganya juga, ya.
> kolam
B: Bara Musim menyebar menjadi bunga api kecil. Kumpulkan sebelum padam di kolam uap.
! ambil 5 Bunga Api
> dojo
A: Sebelum ke kawah, tunjukkan bahwa pukulanmu punya alasan.
* duel P A
! lawan bayang 4
A: Cukup. Pukulan yang melindungi selalu lebih berat daripada pukulan yang membalas.
> arena
bayang: Api yang padam tidak akan membakar siapa pun lagi. Bukankah itu lebih baik?
P: Api yang padam juga tidak menghangatkan siapa pun. / Tapi tanpa api, siapa yang memanggang jagung? / Takut terbakar bukan alasan untuk hidup kedinginan. / Kamu jelas belum pernah mandi air dingin jam lima pagi. / Orang-orang di bawah sana kedinginan. Dengarkan mereka.
* duel P bos
! bos
* murni
B: Asap tungku naik lagi. Musim gugur pulang tepat waktu.`,
  voltara: `= Kota Tanpa Suara | voltara
> desa
A: Tiap malam satu blok padam. Bukan cuma lampu. Orang di sana lupa apa yang ingin mereka lakukan.
B: Lagu baruku juga hilang separuh! Aku ingat nadanya, tapi lupa untuk siapa lagu itu.
P: Kota ini tidak akan padam selama aku berdiri. / Kita nyalakan lagi, blok demi blok! / Retakannya mencuri tujuan orang, bukan listriknya. / Aku juga sering lupa mau apa saat membuka kulkas. / Lagu itu pasti untuk seseorang yang kamu sayangi.
> panggung
B: Baterai kota tercecer di sekitar panggung. Bantu aku mengumpulkannya!
! ambil 5 Baterai Volta
> akademi
A: Sistem Akademi terkunci dengan pola cahaya. Pahlawan harus kuat, dan juga ingat.
! teka
> lab
gadis: Kak, ada bayangan di lab! Mereka mencabuti kabel seperti mencabut rumput!
! lawan bayang 5
> arena
bayang: Semua orang di kota ini berlari tanpa tahu ke mana. Aku hanya menghentikan mereka.
P: Kamu tidak berhak memilihkan jalan mereka. / Berlari sambil mencari itu juga menyenangkan! / Mereka boleh ragu, tetapi mereka tetap boleh memilih. / Ada yang lari karena ketinggalan bus, tahu. / Tersesat sebentar tidak apa-apa. Mereka punya teman.
* duel P bos
! bos
* murni
B: Suaranya kembali! Aku ingat sekarang. Lagu ini untuk semua orang yang belum menyerah.`,
  argentia: `= Ratu yang Tertidur | argentia
> desa
A: Ratu kami tertidur sejak lonceng ketiga belas. Tabib berkata ia sedang bermimpi tanpa akhir.
B: Mahkota Embun yang menjaganya telah menghitam. Tanpa itu, fajar tidak punya jalan masuk.
P: Kita bangunkan Ratu dan fajarnya sekaligus. / Tenang, aku ahli membangunkan orang! / Mimpi tanpa akhir juga sejenis cerita yang tidak selesai. / Sudah coba aroma roti panggang? Itu selalu berhasil padaku. / Semoga mimpinya indah sampai kami datang.
> kincir
ibu: Embun pagi terjebak di kincir, membeku jadi butiran. Mungkin mahkotanya perlu itu?
! ambil 5 Butir Embun
> benteng
B: Benteng Timur dikepung. Berdirilah di sampingku.
! lawan bayang 5
> kastil
A: Ini ruang takhta. Empat kristalnya harus bersinar sesuai lagu tidur yang dinyanyikan Ratu dulu.
! teka
> arena
bayang: Di dalam mimpi, tidak ada yang tua, tidak ada yang pergi. Mengapa kalian ingin membangunkannya?
P: Karena rakyatnya menunggu, dan ia sudah berjanji. / Karena pagi itu enak! Ada roti, ada teman! / Karena kebahagiaan yang tidak bisa berubah bukan lagi kebahagiaan. / Karena sarapan. Alasan lain menyusul. / Karena ada yang merindukannya di sini.
* duel P bos
! bos
* murni
A: Fajar masuk lewat jendela timur. Ratu membuka mata dan bertanya, "Siapa yang membuat pagi seindah ini?"`,
  nokturna: `= Tujuh Bintang Hilang | nokturna
> desa
A: Tujuh bintang padam, dan pulau kami turun satu jengkal setiap malam.
B: Kalau bintang kedelapan padam, Nokturna jatuh menembus awan.
P: Tidak ada pulau yang jatuh hari ini. / Kita petik bintangnya lagi! Boleh pegang satu? / Tujuh bintang, tujuh permata. Semuanya satu pola. / Turun sejengkal tiap malam? Aku kira aku yang bertambah tinggi. / Jangan takut melihat ke bawah. Pegang tanganku.
> taman
B: Biji bintang jatuh di Taman Rasi. Petik pelan-pelan, mereka mudah kaget.
! ambil 5 Biji Bintang
> observatorium
bayang: Bintang pun mati. Mengapa manusia masih menulis nama di langit?
! lawan resi 4
> pustaka
A: Buku-buku ini menyimpan urutan rasi. Nyalakan sesuai kisahnya.
! teka
A: Rasi terakhir di buku ini belum bernama. Halamannya menunggu seseorang.
> arena
bayang: Cahaya bintang yang kaulihat berasal dari masa lalu. Kalian menyayangi sesuatu yang sudah tidak ada.
P: Cahayanya tetap sampai. Itu cukup. / Kalau begitu cahayaku juga akan sampai ke nanti! / Yang sudah lewat pun masih bisa menuntun jalan. / Aku juga masih pakai kaus dari masa lalu, dan nyaman. / Yang kami sayangi tidak pernah benar-benar hilang.
* duel P bos
! bos
* murni
B: Lihat, tujuh bintang menyala lagi. Pulau ini berhenti turun, bahkan naik sedikit.`,
  cakarangin: `= Angin yang Diam | cakarangin
> desa
A: Rimba ini bernapas lewat angin. Sejak angin diam, daun paling tua mulai gugur.
B: Pohon Induk sakit. Ada akar hitam yang melilit jantungnya.
P: Kita potong akar hitam itu. / Halo, Pohon Induk! Bertahan, ya! / Akar hitam itu tumbuh dari permata yang ternoda. / Aku tidak pernah dimusuhi akar sebelumnya. Pengalaman baru. / Pohon setua itu pasti menyimpan banyak kenangan.
> sarang
B: Bulu angin tersangkut di sarang elang. Kita perlu beberapa untuk memanggil angin.
! ambil 5 Bulu Angin
> curug
A: Ada yang meracuni air. Ikuti riaknya, lalu bersiaplah.
! lawan buto 2
> reruntuhan
A: Batu-batu ini adalah peluit raksasa. Bunyikan sesuai urutan, angin akan ingat pulang.
! teka
> arena
bayang: Rimba tidak butuh kalian. Ia akan melupakan setiap langkah yang pernah lewat.
P: Rimba mengingat. Kami yang akan menjaganya. / Tapi aku ingat rimba, dan itu juga dihitung! / Ingatan tidak harus berupa kata. Lihat lingkar pohonnya. / Pohon punya ingatan bagus. Ia tahu siapa yang pernah mencoret-coret. / Rimba melindungi kami. Sekarang giliran kami.
* duel P bos
! bos
* murni
B: Dengar? Daun-daun bertepuk tangan. Angin sudah pulang!`,
  lentera: `= Seribu Janji Padam | lentera
> desa
A: Setiap lentera di lembah ini menyimpan satu janji. Kini semuanya gelap dan orang-orang saling lupa.
B: Seorang ibu lupa menjemput anaknya. Anaknya masih menunggu di tepi telaga.
P: Kita jemput anak itu dulu. / Ayo jemput! Sekalian bawa camilan! / Janji yang padam meninggalkan orang yang menunggu. Kita mulai dari sana. / Aku juga pernah lupa janji. Hukumannya mencuci piring seminggu. / Kasihan. Ia pasti kedinginan.
> telaga
gadis: Ibu bilang akan datang sebelum lentera kelima menyala. Tapi tidak ada lentera yang menyala.
! ambil 5 Sumbu Kecil
gadis: Terang! Itu ibuku, di ujung jembatan! Ibu ingat!
> kuil
A: Lentera kuil menyala berurutan, seperti orang mengucap janji satu per satu.
! teka
> rumpun
B: Mereka bersembunyi di balik bambu, menelan sisa cahaya.
! lawan pemanah 4
> arena
bayang: Janji hanya membuat orang kecewa. Kupadamkan supaya tidak ada lagi yang menunggu.
P: Aku lebih memilih menunggu daripada tidak dijanjikan apa pun. / Janji itu seru, seperti hari ulang tahun yang belum datang! / Menunggu juga cara menyayangi. / Kalau tidak ada janji, siapa yang membayar utang baksoku? / Setiap janji yang ditepati menyalakan satu orang lagi.
* duel P bos
! bos
* murni
A: Seribu lentera menyala bersama. Lembah ini tidak akan gelap lagi.`
};
const TAMAT = `= Simpul Semesta | simpul
> arena
gulit: Tujuh permata sudah murni. Di tengah sana berdiri alat tenun yang menyatukan semua dunia. Dan dia.
pengurai: Selamat datang. Dulu akulah yang menenun dunia kalian, satu benang demi satu benang.
pengurai: Lalu orang-orang berhenti membaca. Kisah ditinggalkan di tengah jalan. Tahukah kalian rasanya menjadi cerita yang tidak diselesaikan?
P: Jadi kamu mengurai semuanya supaya tidak ada lagi yang ditinggalkan. / Kamu kesepian, ya? Harusnya bilang dari awal! / Kamu bukan membenci kisah. Kamu takut kisah itu dilupakan. / Kalau butuh pembaca, cukup pasang pengumuman, tidak perlu merobek langit. / Pasti berat menanggungnya sendirian selama itu.
gulit: Aku ingat sekarang. Aku adalah bagian dirimu yang masih ingin tahu akhir ceritanya.
pengurai: Akhir hanyalah kata lain untuk kehilangan. Akan kuurai kalian juga!
* duel P pengurai
! bos
* benang
P: Semua orang yang kutemui menyelesaikan kisahnya. Lihat, benang mereka ada di sini. / Lihat, ramai sekali! Tidak ada yang meninggalkanmu! / Setiap benang ini adalah kisah yang sampai di ujungnya, dan ujungnya bertemu di sini. / Kami membawa akhir cerita. Beberapa di antaranya lucu, lho. / Ini hadiah untukmu: kisah-kisah yang selesai, dan orang-orang yang mengingatnya.
pengurai: Hangat. Jadi begini rasanya sampai di halaman terakhir.
gulit: Ayo menenun lagi. Kali ini kita berdua.
* tamat
gulit: Langit tertutup. Dunia-dunia kembali ke tempatnya, dan gerbangnya tetap terbuka untuk teman.
P: Kisah berikutnya boleh dimulai. / Besok kita main lagi, ya! / Sebuah simpul bukan akhir benang. Simpul adalah tempat benang saling berpegangan. / Sekarang, siapa yang mau mentraktir makan? / Terima kasih sudah berjalan sejauh ini bersamaku.`;
// kisah pribadi: 3 bab untuk SSR, 2 bab untuk karakter biasa. Nama tokoh ditulis langsung.
const KISAH = {
  narumi: `= Badai Tanpa Guntur | kagari
> kuil
narumi: Badai ini aneh. Ada kilat, ada angin, tetapi tidak ada gunturnya.
mirei: Mungkin ia kehilangan suaranya. Musim yang terluka juga sering diam.
! ambil 4 Gema Guntur
narumi (Siaga_Sabit): Empat gema, dan semuanya menunjuk ke dunia lain. Buruanku pintar.
= Adu dengan Gong Senja | nusa
> desa
laras: Kudengar kamu membelah badai dengan sabit. Gongku menidurkan matahari. Mau adu?
narumi: Aku tidak pernah menolak tantangan. Bersiaplah.
* duel narumi laras
laras: Kamu mengejar badai supaya menang. Aku memukul gong supaya orang pulang dengan selamat.
narumi: Pulang dengan selamat. Rupanya aku sudah lama lupa untuk apa aku berburu.
= Mata Topan | kagari
> tebing
narumi: Anak-anak desa terjebak di tengah badai. Kali ini aku tidak mengejar. Aku menjemput.
! lawan pemanah 4
narumi (Mata_Topan): Di tengah topan selalu ada tempat yang tenang. Berdirilah di dekatku!
kaizen: Semua anak kembali. Sabitmu sekarang melindungi, bukan sekadar menebas.
narumi: Badai terbesar itu menunggu di Simpul. Kali ini aku tidak berburu sendirian.`,
  rasi: `= Peta yang Salah | nokturna
> observatorium
rasi: Astrolabku menuntun tiga ratus pelayaran, dan hari ini ia berputar terbalik. Rasanya seperti salah kostum.
soraia: Astrolabmu tidak rusak. Langitnya yang berpindah. Gambarlah petanya lagi.
! ambil 4 Titik Bintang
rasi: Satu, dua, tiga, empat. Bentuknya seperti panci. Rasi Panci, kunamai begitu.
= Laut di Atas Langit | nusa
> dermaga
nala: Kamu pembaca bintang? Aku pembaca arus. Laut malam ini memantulkan langitmu.
rasi: Jadi kalau kugabungkan petaku dan petamu, kita dapat peta seluruh dunia!
! teka
nala: Paus-paus menyanyikan rute yang sama. Bintangmu dan lautku memang satu jalan.
= Bintang Tanpa Nama | nokturna
> pustaka
rasi: Halaman terakhir ini kosong. Bintang terakhir belum punya nama, jadi retakan memakannya.
! lawan resi 4
selene: Beri ia namamu. Kamu yang menemukannya.
rasi: Tidak. Kunamai Pulang. Supaya siapa pun yang tersesat tahu harus mencari yang mana.
rasi: Garis di petaku berujung di sebuah alat tenun. Sampai jumpa di sana.`,
  puspa: `= Mawar yang Membeku | argentia
> desa
puspa: Tarian mawar punya sembilan langkah. Ibuku pergi sebelum mengajarkan yang kesembilan.
aurelia: Ibumu dulu menari di taman istana. Mawar di sana masih menunggu langkah terakhirnya.
! ambil 4 Kelopak Beku
puspa: Kelopaknya jatuh membentuk lingkaran. Seperti orang yang menunggu disambut.
= Penari dari Musim Lain | kagari
> dojo
mirei: Pedangmu bergerak seperti pita. Kipasku bergerak seperti daun. Menarilah denganku.
* duel puspa mirei
puspa: Aku selalu menari sendirian, menjaga langkahku tetap benar. Baru kali ini aku tertawa sambil menari.
mirei: Gerakan yang benar itu indah. Gerakan yang dibagi itu hidup.
= Langkah Kesembilan | argentia
> kastil
puspa: Aku mengerti. Langkah kesembilan adalah mengulurkan tangan kepada orang lain.
! lawan bayang 4
gadis: Kak Puspa, aku boleh ikut menari?
puspa (Valse_Mawar): Genggam tanganku. Beginilah tarian ini tidak akan pernah putus.
puspa: Ibu, tarianmu selesai. Mawarnya akan kubawa ke tempat semua dunia bertemu.`,
  kaien: `= Bara yang Padam | kagari
> kolam
kaien: Gunungku padam di depan mataku. Aku menghunus pedang, tetapi tidak ada yang bisa kutebas.
! ambil 4 Batu Bara Hidup
kaien: Masih hangat. Berarti gunung itu belum menyerah. Aku juga belum.
= Empu dan Pedangnya | nusa
> desa
ki_wungkal: Pedangmu penuh amarah. Besi seperti itu mudah patah.
kaien: Ajari aku cara menempanya lagi, Empu.
ki_wungkal (Tempa): Jangan ajari besinya marah. Ajari ia bertahan. Pukul, lalu dinginkan. Pukul, lalu maafkan.
! lawan api 4
= Api yang Memilih | kagari
> tebing
kaien: Dulu aku gagal menjaga gunung karena menjaganya sendirian.
* duel kaien bayang
lin: Kali ini tidak sendirian. Bambu, tungku, dan seluruh desa ada di belakangmu.
kaien (Siaga_Pedang): Kalau begitu, dengarkan sumpahku. Apiku bukan untuk membakar. Apiku untuk menghangatkan.
kaien: Bara ini akan menyala sampai di Simpul.`,
  mirei: `= Daun yang Naik | kagari
> kuil
mirei: Daun ini naik ke langit. Aku ingin marah, tetapi ia tampak seperti sedang mencari seseorang.
! ambil 4 Daun Tersesat
mirei: Setiap daun menyimpan satu nama. Nama orang-orang yang dulu menari di sini.
= Musim di Kota Lampu | voltara
> taman
sumire: Pohon di atap sekolah tidak pernah tahu musim. Lampu kota terlalu terang.
mirei (Kibas_Kipas): Pinjamkan aku satu menit. Akan kutunjukkan musim gugur kepada mereka.
! teka
sumire: Daunnya memerah! Anak-anak menempelkan wajah ke jendela!
= Pertunjukan untuk yang Pergi | kagari
> desa
mirei: Dulu kami bertiga menari di panggung ini. Sekarang tinggal aku.
! lawan bayang 4
narumi: Kuusir badainya dari atas panggung. Puspa sudah di jalan. Panggungmu penuh lagi.
mirei: Musim gugur bukan perpisahan. Ia cara pohon berkata: sampai bertemu lagi.
mirei: Daun terakhir melayang ke Simpul. Aku akan mengikutinya.`,
  lin: `= Bisikan Bambu | kagari
> dojo
lin: Bambu berbisik satu kata. Robek. Lalu mereka diam, seolah takut.
kaizen: Yang lentur tidak berarti tidak takut. Yang lentur tahu cara kembali tegak.
! lawan tuyul 4
lin: Mereka mencuri rebung muda. Hutan kecil pun berhak tumbuh.
= Hutan yang Berbeda | lentera
> rumpun
kunang: Bambu di sini juga berbisik. Katanya kamu sepupu jauhnya.
lin (Siaga_Tongkat): Kalau begitu izinkan aku belajar bahasa mereka.
! teka
kunang: Mereka bilang, akarnya tersambung. Jauh di bawah, semua rumpun adalah satu.
= Akar yang Satu | kagari
> kuil
lin: Guruku pergi tanpa pamit. Selama ini aku mengira ia kecewa padaku.
* duel lin bayang
lin: Surat ini terselip di tongkatku sejak awal: "Bambu ditinggal bukan karena tidak disayang, tetapi karena sudah kuat."
lin: Akar semua dunia bertemu di satu titik. Aku akan menjaganya di sana.`,
  kaizen: `= Batu Seratus Musim | kagari
> dojo
kaizen: Seratus musim kupukul batu ini supaya sabar. Ia retak tanpa kusentuh. Aku merasa dicurangi.
! ambil 4 Pecahan Batu
kaizen: Di dalam batu ternyata ada bunga batu. Selama ini aku memukul pelindungnya.
= Murid yang Keras Kepala | nusa
> sawah
jagat: Guru Kaizen! Pukul aku sekuat tenaga. Aku mau tahu apakah aku sudah kuat!
kaizen: Kuat itu bukan soal menahan pukulan. Coba pindahkan bebek itu tanpa membuatnya lari.
! ambil 4 Telur Bebek
jagat: Bebeknya tertidur di tanganku. Ini lebih susah daripada menghancurkan gunung!
= Tangan Terbuka | kagari
> tebing
kaizen: Aku pernah menolak seorang murid karena ia lemah. Besoknya desa itu diserang, dan ia yang berdiri paling depan.
! lawan buto 2
kaizen (Hormat): Aku datang untuk meminta maaf kepada semua yang pernah kuremehkan.
lin: Permintaan maaf diterima, Guru. Sekarang siapa yang menyapu dojo?
kaizen: Aku. Setelah itu, kita ke Simpul.`,
  saburo: `= Kain dari Sembilan Desa | kagari
> desa
saburo: Haoriku menyimpan satu kain dari tiap desa yang pernah memberiku makan. Yang jingga ini dari sini. Lobak rebusnya juga masih kuingat.
! ambil 5 Potongan Kain
saburo: Tambalannya lepas bersamaan. Kata orang tua, kain pemberian lepas kalau pemberinya mulai lupa.
= Jarum dan Anyaman | nusa
> desa
suri (Menganyam): Jahitanmu miring semua. Kamu menambal kain ini atau menghukumnya?
saburo: Pedangku lurus, Mbak. Jarumku yang suka jalan-jalan.
! lawan tuyul 4
suri: Satu helai mudah putus. Tiga helai yang saling menunggu, itu baru anyaman.
saburo: Aku selalu pergi sebelum sarapan supaya tidak merepotkan. Jangan-jangan selama ini ada yang menunggu di meja.
= Tambalan Terakhir | kagari
> kuil
saburo: Kakak pertama mewarisi dojo, kakak kedua mewarisi toko teh. Aku mewarisi jalan. Kupikir itu artinya tidak punya rumah.
* duel saburo bayang
mirei: Daun gugur tidak kehilangan pohonnya, Saburo. Ia hanya pulang lewat jalan yang lebih jauh.
saburo (Seribu_Tambal): Semua desa yang pernah memberiku makan, pinjami aku warna kalian sekali lagi!
saburo: Tambalan ini kujahit sendiri. Miring, tetapi kuat. Masih ada tempat untuk satu kain lagi, dari Simpul.`,
  hiroto: `= Baja yang Lupa | voltara
> desa
hiroto: Jembatan itu tidak patah. Ia lupa bahwa ia jembatan. Bagaimana cara mengingatkan baja?
! ambil 4 Paut Baja
hiroto: Aku pasang satu per satu dengan tangan. Kalau perlu, akulah jembatannya.
= Penjaga Kampung | nusa
> desa
pak_rt_baja (Pukul_Kentongan): Tong tong tong! Tamu wajib lapor! Nama, asal, dan jumlah otot!
hiroto: Hiroto, Voltara, dan aku tidak pernah menghitungnya.
pak_rt_baja: Aku menjaga kampung bukan dengan otot, melainkan dengan mengenal nama setiap orang.
! lawan bayang 4
hiroto: Di kotaku, aku menyelamatkan ribuan orang dan tidak tahu satu pun namanya.
= Nama-nama di Jembatan | voltara
> akademi
hiroto: Aku menulis nama semua orang yang menyeberang. Dua ribu tiga ratus nama.
* duel hiroto bayang
gadis: Namaku Tiara. Aku yang menangis waktu itu. Kakak bilang, "Lihat ke depan saja."
hiroto (Benteng_Baja): Aku ingat, Tiara. Sekarang aku tahu apa yang kutahan. Bukan baja, tetapi kalian.
hiroto: Satu jembatan lagi, ke Simpul.`,
  sumire: `= Tunas dari Udara | voltara
> taman
sumire: Tunas ini tumbuh dari retakan. Daunnya bukan milik dunia mana pun yang kukenal.
! ambil 4 Air Kabut
sumire: Ia minum, lalu menoleh kepadaku. Baiklah, Kecil. Kita cari tanahmu.
= Tanah yang Cocok | cakarangin
> reruntuhan
taka: Wah, tanaman galak! Ia menggigit topiku.
sumire (Perisai_Daun): Ia tidak galak. Ia takut dicabut.
! lawan tuyul 4
taka: Tanah di sini tua dan sabar. Tapi sepertinya ia memilih tetap bersamamu.
= Kebun di Antara Dunia | voltara
> akademi
sumire: Aku selalu menanam di pot karena takut harus pindah lagi. Rumahku sering berganti waktu kecil.
! teka
rei: Atap sekolah kosong. Kepala sekolah bilang, silakan tanam langsung di tanahnya. Selamanya.
sumire (Taman_Mekar): Akarku boleh turun di sini. Terima kasih.
sumire: Tunas ini berbunga dan menunjuk ke Simpul. Tanah yang ia cari ada di antara semua dunia.`,
  rei: `= Cara Jatuh yang Benar | voltara
> lab
rei: Turbin kiriku berputar mundur. Hasilnya, aku mendarat di tong sampah. Tiga kali.
! ambil 4 Baling Kecil
rei: Selesai! Secara teori aku tidak akan meledak.
= Guru Terbang | cakarangin
> sarang
rakael: Kamu terbang dengan mesin. Aku berjalan dengan angin. Siapa yang lebih cepat?
rei: Taruhan? Yang kalah memasak!
* duel rei rakael
rakael: Kamu menang. Tapi kamu tidak mendengar apa pun sepanjang jalan. Cobalah terbang pelan.
= Terbang Pelan | voltara
> desa
rei: Dulu adikku minta diajak terbang. Kubilang nanti, saat aku sudah paling cepat.
! lawan pemanah 4
bocah: Kak Rei, sekarang sudah paling cepat belum?
rei (Terbang): Hari ini kita terbang paling pelan. Pegangan! Itu atap rumah kita, itu sekolahmu.
rei: Dari atas sini, Simpul terlihat jelas. Aku tahu jalannya.`,
  ryuuto: `= Darah yang Bergemuruh | voltara
> panggung
ryuuto: Naga dalam darahku bangun. Aku menahannya supaya tidak melukai siapa pun.
chika: Kamu menahan napas terus, ya? Mukamu merah. Coba bernyanyi!
! lawan resi 4
ryuuto: Aku tidak bernyanyi. Tapi guntur tadi keluar mengikuti ketukanmu.
= Naga Bertemu Layang-layang | nusa
> bukit
pipit (Terbangkan_Layang): Kak Naga! Petirmu bisa menaikkan layang-layangku tidak?
ryuuto: Jangan mendekat. Aku berbahaya.
pipit: Petir juga berbahaya. Makanya kupegang talinya, bukan kabur.
! ambil 4 Tali Layangan
ryuuto: Kamu memegang talinya. Aku belum pernah terpikir begitu.
= Raungan Pertama | voltara
> akademi
ryuuto: Bekas luka ini dari hari ketika aku kehilangan kendali. Sejak itu aku menjauhi semua orang.
* duel ryuuto bayang
kenjiro: Kami tidak pernah menjauh darimu. Kamu yang berjalan terlalu cepat.
ryuuto (Raungan_Naga): Dengar aku, Naga! Mulai hari ini kita berjalan bersama!
ryuuto: Ia menjawab. Katanya, ada yang memanggil kami di Simpul.`,
  chika: `= Lagu Setengah Jadi | voltara
> panggung
chika: Laguku berhenti di tengah. Aku ingat nadanya, tetapi kata-katanya dicabut.
! ambil 4 Nada Lepas
chika: Do, mi, sol, dan suara kucing. Yang terakhir tidak sengaja, tapi kupakai.
= Suara dalam Tempayan | nusa
> candi
lintang: Aku menyimpan suara dalam tempayan. Ada tawa, ada hujan, ada panggilan ibu.
chika: Boleh kudengar yang paling pelan?
lintang (Lepas_Suara): Ini suara seseorang yang berlatih bernyanyi diam-diam karena malu.
! teka
chika: Itu aku. Waktu kecil, sebelum ada panggung.
= Konser untuk Satu Orang | voltara
> desa
chika: Aku menulis lagu untuk ribuan orang, padahal dulu cuma ingin didengar satu orang: Nenek.
! lawan bayang 4
ibu: Nenekmu menitipkan ini. Rekaman suaranya, ikut bernyanyi di setiap konsermu.
chika (Konser_Gema): Nenek, lagunya selesai. Judulnya "Terima Kasih Sudah Mendengar".
chika: Nada terakhirnya bergema dari arah Simpul. Tur kita berlanjut!`,
  kenjiro: `= Bayangan yang Kabur | voltara
> lab
kenjiro: Bayanganku kabur. Orang yang melihatku sekarang selalu merasa ada yang kurang.
! lawan gulita 5
kenjiro: Mereka memakai bentukku. Tetapi mereka tidak tahu cara berdiri diam.
= Bayangan di Tepi Pintu | nusa
> dermaga
arang (Lukis_Pintu): Kucari kamu. Bayanganmu masuk ke lukisanku dan menolak keluar.
kenjiro: Apa katanya?
arang: Katanya kamu tidak pernah menoleh ke belakang. Ia lelah berjalan sendirian.
! teka
= Satu Langkah | voltara
> desa
kenjiro: Setelah guruku tiada, aku bersumpah tidak menoleh lagi. Ternyata aku meninggalkan diriku sendiri.
* duel kenjiro bayang
kenjiro (Siaga_Golok): Pulanglah. Kita kenang dia bersama-sama.
hiroto: Bayanganmu kembali. Kau tahu, hari ini kau tersenyum. Sedikit.
kenjiro: Jangan bilang siapa-siapa. Ayo ke Simpul.`,
  chiaki: `= Rekaman Tanpa Wajah | voltara
> lab
chiaki: Seluruh kamera kota merekam pencuri suara itu. Di setiap rekaman, wajahnya dihapus. Rapi sekali.
! ambil 4 Pecahan Sandi
chika: Tunggu, kode itu bisa dinyanyikan! Itu nada laguku yang hilang!
chiaki: Kalau begitu sandinya terbuka. Yang menghapus rekaman itu masuk memakai namaku.
= Paket untuk Siapa Pun | nusa
> desa
mbak_kilat (Antar_Paket): Paket untuk Kak Chiaki! Pengirimnya juga Kak Chiaki. Tanggalnya tujuh tahun lalu.
chiaki: Aku tidak ingat pernah mengirimnya. Itu berarti aku sengaja membuatnya begitu.
! teka
chiaki: Sebuah kunci arsip, dan satu catatan: "Buka kalau kamu sudah lelah bersembunyi."
mbak_kilat: Sudah lelah belum, Kak? Soalnya paket ini tidak bisa dikembalikan.
= Arsip Terakhir | voltara
> akademi
chiaki: Isinya semua orang yang pernah kutolong. Namaku tidak ada. Dulu kuhapus sendiri supaya tidak ada yang mencariku.
* duel chiaki bayang
gadis: Kakak bermata ungu! Kakak yang menyalakan lampu lorong waktu aku tersesat, kan?
chiaki (Satelit_Biru): Semua satelit, simpan satu nama lagi. Chiaki. Jangan dihapus.
chiaki: Ada sinyal menjawab dari Simpul. Kali ini aku datang memakai nama sendiri.`,
  kaiya: `= Drone Keempat | voltara
> lab
kaiya: Tiga droneku berpatroli setiap malam. Tadi malam, yang pulang ada empat.
! ambil 4 Rekaman Ombak
kaiya: Yang keempat ini berkarat, seperti sudah sepuluh tahun di laut. Nomor serinya milikku.
= Cerita dari Paus | nusa
> dermaga
nala (Dengar_Paus): Ssst. Pausnya sedang bercerita. Katanya, ada lampu kecil yang menemaninya bertahun-tahun.
kaiya: Itu drone pertamaku. Ia hilang di badai pertamaku berjaga. Kucoret namanya dari daftar malam itu juga.
! lawan gulita 4
nala: Ia tidak pernah berhenti berjaga. Ia hanya menunggu dipanggil.
kaiya: Drone Satu, di sini Kaiya. Maaf, panggilannya terlambat sepuluh tahun.
= Giliran Siapa Berjaga | voltara
> panggung
kaiya: Aku selalu menjaga pantai dari balik layar. Tidak ada yang kukenal, jadi tidak ada yang bisa hilang.
* duel kaiya bayang
chika: Kak Kaiya, lihat atap-atap itu! Warga menyalakan semua lampu. Kata mereka, malam ini giliran mereka menjaga Kakak.
kaiya (Ombak_Malam): Kalau begitu, headset ini kulepas. Aku mau mendengar ombaknya langsung.
kaiya: Empat drone, satu arah. Patroli malam ini sampai ke Simpul.`,
  aurelia: `= Lonceng Ketiga Belas | argentia
> kastil
aurelia: Lonceng ini hanya punya dua belas dentang. Siapa yang memukul yang ketiga belas?
! ambil 4 Serpih Lonceng
aurelia: Ada ukiran di dalamnya: "Untuk hari ketika ksatria harus meragukan perintahnya."
= Ksatria Tanpa Tuan | cakarangin
> gua
rakael: Dulu aku juga ksatria. Lalu aku memilih jalan daripada istana.
aurelia: Kau meninggalkan sumpahmu?
rakael: Aku membawa sumpahnya. Yang kutinggalkan hanya baju zirahnya.
* duel aurelia rakael
aurelia: Pedangmu masih melindungi. Rupanya sumpah bisa berjalan kaki.
= Fajar Milik Sendiri | argentia
> benteng
aurelia: Selama ini aku menjaga karena diperintah. Hari ini tidak ada perintah, dan aku masih ingin menjaga.
! lawan buto 2
talia: Itu artinya kau bukan lagi penjaga istana. Kau penjaga orang-orangnya.
aurelia (Cahaya_Fajar): Demi mereka yang belum bangun, aku akan menjadi paginya!
aurelia: Fajar berikutnya terbit di Simpul. Aku akan ada di sana.`,
  talia: `= Goresan di Perisai | argentia
> benteng
talia: Goresan ini berbentuk benang. Semalaman ia mengetuk perisaiku, pelan, seperti orang meminta izin.
! lawan bayang 4
talia: Mereka datang bukan untuk menyerang. Mereka lari dari sesuatu.
= Tembok dan Terumbu | nusa
> dermaga
karang: Kamu perisai. Aku terumbu. Ombak memukul kita berdua setiap hari.
talia: Apakah kamu pernah lelah?
karang (Tembok_Karang): Lelah, ya. Lalu ikan kecil datang bersembunyi di belakangku, dan lelahnya jadi masuk akal.
! ambil 4 Kerang Pelindung
= Gerbang Terbuka | argentia
> desa
talia: Ayahku berkata, perisai yang baik tidak pernah turun. Maka tidak ada yang pernah masuk, termasuk teman.
! teka
aurelia: Aku menunggu di luar gerbangmu sejak lama, Talia. Bawa roti pula.
talia (Tangkis): Untuk musuh, perisaiku tetap tegak. Untukmu, silakan masuk.
talia: Ada gerbang yang lebih besar di Simpul. Kali ini aku tahu kapan harus membukanya.`,
  rei_nol: `= Jarum yang Mundur | argentia
> kincir
rei_nol: Jam sakuku berhenti di angka nol. Padahal muka jam tidak punya angka nol.
! ambil 4 Pegas Kuningan
rei_nol: Semua pegas terpasang. Jarumnya maju sekali, lalu mundur. Ada yang menarik waktunya dari ujung lain.
= Katup yang Terbalik | nusa
> desa
dokter_kabel: Uapmu terlalu sopan, Anak Muda! Penanak nasiku meledak tiga kali sehari, jadi aku selalu sarapan tepat waktu!
rei_nol: Meledak bukan ukuran keberhasilan, Dok. Katupmu terpasang terbalik.
! lawan tuyul 4
dokter_kabel (Serang_Nasi): Nasinya matang tanpa ledakan! Sepi sekali. Aku sampai terharu!
rei_nol: Lengan kuningan ini kurakit supaya bisa mengangkat mesin apa pun. Kukira orang kuat tidak perlu meminta bantuan.
dokter_kabel: Omong kosong. Siapa yang akan memegangi senternya?
= Dentang Peringatan | argentia
> kastil
rei_nol: Jam besar kastil ini buatan guruku. Aku yang terakhir memeriksanya. Waktu ia berdentang tiga belas kali, kukira akulah yang merusaknya.
* duel rei_nol bayang
aurelia: Merusaknya? Dentang ketiga belas itulah yang membangunkan kami semua sebelum retakan datang.
rei_nol (Jam_Nol): Jadi ia tidak rusak. Ia memperingatkan. Semua jarum, kembali ke nol. Kita mulai lagi dari awal!
rei_nol: Jamku berdetak lagi. Jarumnya tidak menunjuk angka, tetapi arah Simpul. Aurelia, tolong pegangi senternya.`,
  soraia: `= Tujuh Berkurang | nokturna
> observatorium
soraia: Tujuh bintang hilang. Aku menghitung ulang empat puluh kali, sebab angka lebih mudah daripada rasa cemas.
! ambil 4 Catatan Langit
soraia: Ini tulisanku waktu kecil: "Kalau besar, aku mau menyentuh satu."
= Ratri dan Rahasia Langit | nusa
> bukit
ratri: Aku membaca langit tanpa alat. Kamu membacanya dengan seratus alat. Apa yang kamu lihat?
soraia: Jarak. Suhu. Umur. Kamu?
ratri (Baca_Bintang): Seseorang yang rindu rumah.
! teka
soraia: Aneh. Data kita berbeda, tetapi arahnya sama.
= Menyentuh Bintang | nokturna
> danau
soraia: Aku takut turun dari menara. Di atas sana tidak ada orang yang bisa pergi meninggalkanku.
! lawan resi 4
rasi: Kami mau piknik. Kamu bawa teropong, aku bawa panci. Eh, maksudku Rasi Panci.
soraia (Gerbang_Rasi): Bintangnya terpantul di telaga. Jadi begini rasanya menyentuh satu.
soraia: Perhitunganku menunjuk Simpul. Kali ini aku tidak pergi sendirian.`,
  selene: `= Panah yang Tidak Turun | nokturna
> danau
selene: Kulepaskan satu panah ke bulan. Yang turun malah benang perak dengan sebuah nama.
! ambil 4 Benang Perak
selene: Namanya terbaca sebagian. "Yu", lalu putus.
= Nama di Ujung Benang | lentera
> kuil
yuna: Yuna. Itu namaku. Benang ini dari lentera yang kulepas saat kecil.
selene: Apa yang kamu tulis di lenteramu?
yuna: Aku meminta seorang teman di bulan.
! teka
selene: Maaf aku lama. Surat ke bulan memang lambat.
= Hujan Bintang | nokturna
> taman
selene: Penjaga bulan dilarang turun. Aku mematuhinya sampai lupa seperti apa suara tawa.
* duel selene bayang
yuna: Lentera sudah kunyalakan di jembatan. Kalau kamu turun, kamu tidak akan tersesat.
selene (Hujan_Bintang): Kalau begitu, biar bulan yang ikut turun bersamaku.
selene: Dua ujung benang ini bertemu di Simpul. Mari kita ikat.`,
  rakael: `= Ketika Angin Diam | cakarangin
> desa
rakael: Pengembara membaca angin. Tanpa angin aku hanya orang yang berjalan sambil bingung.
! ambil 4 Suara Seruling
rakael: Seruling tua ini milik adikku. Ia yang mengajariku mendengar.
= Kurir dan Pengembara | nusa
> dermaga
mbak_kilat (Antar_Paket): Paket untuk Rakael! Sudah berkeliling enam tahun karena alamatnya cuma "tempat angin pulang"!
rakael: Enam tahun. Siapa pengirimnya?
mbak_kilat: Tulisannya kecil sekali: "Adikmu, yang tidak marah."
! lawan bayang 4
= Tempat Angin Pulang | cakarangin
> sarang
rakael: Aku pergi setelah kami bertengkar. Kupikir angin menuntunku. Ternyata aku hanya lari.
* duel rakael bayang
taka: Ada yang menunggumu di desa. Ia bertanya apakah kamu masih suka jagung bakar.
rakael (Elang_Badai): Angin, bawa kabar ini. Aku pulang.
rakael: Sesudah makan jagung, kami berdua akan melihat Simpul itu.`,
  taka: `= Bulu Asing | cakarangin
> sarang
taka: Elangku membawa bulu ini tiap pagi. Warnanya berubah kalau disentuh.
! ambil 4 Bulu Pelangi
taka: Kutempel di topi. Sekarang aku tampan dan aneh. Lebih banyak anehnya.
= Juara Elang | nusa
> desa
wulung (Pose_Juara): Aku Wulung, juara tujuh kampung! Topengku elang, tetapi aku belum pernah bertemu elang sungguhan.
taka: Mau kukenalkan? Ulurkan tanganmu dan jangan berteriak.
! teka
wulung: Ia hinggap di lenganku. Aku tidak menangis. Ini keringat mata.
= Terbang Lepas | cakarangin
> curug
taka: Kawananannya memanggil. Elangku ingin ikut mereka, tetapi ia menunggu izinku.
! lawan pemanah 4
rakael: Teman yang boleh pergi adalah teman yang akan kembali.
taka (Panggil_Elang): Terbanglah, Sobat! Kalau bosan, kamu tahu jalan ke bahuku.
taka: Ia berputar satu kali, lalu menunjuk Simpul. Lihat? Ia tetap menuntunku.`,
  kirara: `= Lagu yang Jatuh | cakarangin
> sarang
kirara: Burung branjangan bernyanyi sambil naik. Pagi ini mereka naik, lalu lagunya jatuh satu per satu.
! ambil 4 Potongan Lagu
kirara: Semuanya terkumpul. Lagunya utuh, tetapi tidak ada yang berani bernyanyi duluan.
= Angin Rasa Klepon | nusa
> sawah
mpu_gendis (Jurus_Angin): Naik itu gampang, Cah Ayu. Yang susah itu mendarat tanpa menumpahkan teh.
kirara: Aku selalu mendarat dengan pedang lebih dulu, Nek.
! lawan tuyul 4
mpu_gendis (Kuda_Kuda): Coba sekali lagi sambil membawa klepon ini. Kalau jatuh, kamu yang menyapu.
kirara: Kleponnya selamat! Jadi mendarat itu soal menjaga sesuatu, bukan soal menghantam tanah.
= Bernyanyi Duluan | cakarangin
> curug
kirara: Guruku naik menembus awan dan tidak kembali. Sejak itu aku terbang sendirian supaya tidak perlu menunggu siapa pun.
* duel kirara bayang
taka (Panggil_Elang): Elangku mau ikut naik. Syaratnya satu: kamu yang bernyanyi duluan.
kirara (Menembus_Awan): Baik. Dengarkan lagunya sampai habis!
kirara: Dari atas awan kulihat sehelai bulu guruku, melayang ke arah Simpul. Kali ini aku tidak naik sendirian.`,
  wira: `= Tidur yang Terganggu | cakarangin
> gua
wira: Dahanku hilang, bantalku hilang, dan ada bayangan yang mendengkur di guaku. Keterlaluan.
! lawan gulita 5
wira: Dengkurannya lebih keras dariku. Itu yang paling menyinggung.
= Raja Rebahan | nusa
> desa
si_mager (Rebahan): Tidur tidak perlu dahan. Tidur itu soal niat.
wira: Akhirnya ada guru yang kuhormati. Ajari aku.
si_mager: Pelajaran satu: berhentilah berjaga dengan satu mata terbuka.
! ambil 4 Bantal Empuk
wira: Aku tidak bisa. Kalau dua mataku terpejam, siapa yang menjaga anak-anak rimba?
= Dua Mata Terpejam | cakarangin
> desa
wira: Kawananku habis diburu. Sejak itu aku tidak pernah tidur nyenyak.
* duel wira bayang
rakael: Malam ini kami bergiliran jaga. Tidurlah.
wira (Jurus): Raungan ini untuk kawananku yang dulu, dan untuk kawananku yang baru.
wira: Aku tidur delapan jam. Dalam mimpiku ada alat tenun raksasa. Ayo, sebelum aku mengantuk lagi.`,
  ren: `= Teratai yang Batuk | lentera
> telaga
ren: Teratai di telaga ini berhenti mekar. Kuperiksa akarnya. Ada yang mencuri putarannya!
! ambil 4 Roda Gigi Kecil
ren: Terpasang! Satu kelopak terbuka, satu baut tersisa. Baut yang tersisa selalu membuatku curiga.
= Pukul Sekali Saja | nusa
> desa
ki_wungkal (Tempa): Logammu bagus, Nak. Tetapi kamu membuatnya sambil terburu-buru. Dengar, ia gemetar.
ren: Ideku dua belas sehari, Mpu. Kalau tidak cepat, idenya keburu kabur.
! lawan api 3
ki_wungkal: Ide yang memang milikmu akan kembali. Sekarang pukul sekali saja. Pelan.
ren: Bunyinya lain. Seperti orang yang akhirnya boleh duduk.
= Untuk Siapa Ia Mekar | lentera
> kuil
ren: Ransel ini awalnya kubuat untuk Nenek. Kakinya sakit, dan ia ingin melihat teratai tanpa turun ke telaga.
* duel ren bayang
yuna: Lentera nenekmu masih menyala di sini. Janjinya: "Ren, kalau sudah selesai, tunjukkan padaku."
ren (Teratai_Raksasa): Nek, lihat! Tidak perlu turun. Terataiku yang naik!
ren: Semua kelopaknya menunjuk ke Simpul. Baiklah, baut cadangan sudah kubawa.`,
  yuna: `= Satu Lentera Tersisa | lentera
> kuil
yuna: Seribu lentera padam. Yang kupegang ini milik orang yang sudah lama pergi.
! ambil 4 Minyak Wangi
yuna: Selama masih ada satu, yang lain bisa dinyalakan lagi. Api tidak berkurang saat dibagi.
= Penjaga Malam | nusa
> desa
damar (Angkat_Lentera): Lentera yang bagus. Punyaku untuk ronda, punyamu untuk janji. Keduanya mengusir gelap.
yuna: Apakah kamu pernah takut lenteramu padam?
damar: Setiap malam. Karena itu aku tidak pernah ronda sendirian.
! lawan bayang 4
= Janji Paling Tua | lentera
> bukit
yuna: Lentera ini milik kakakku. Ia berjanji pulang sebelum musim hujan. Sudah dua belas musim.
! teka
kazumi: Aku bertemu kakakmu di hujan yang lain. Ia menitipkan payung ini dan kata "sebentar lagi".
yuna (Seribu_Bangau): Kalau begitu akan kubuat jalannya terang. Terbanglah, bangau-bangau kecil.
yuna: Mereka semua terbang ke Simpul. Mungkin di sanalah ia menunggu.`,
  kunang: `= Topeng yang Ingat | lentera
> telaga
kunang: Topengku ingat tempat yang tidak kuingat. Kalau kubuka, aku takut tidak ada wajah di baliknya.
! ambil 4 Cahaya Kunang
kunang: Kunang-kunang tidak bertanya siapa aku. Mereka hanya duduk di pundakku.
= Pemahat Seribu Wajah | nusa
> candi
gentala (Pakai_Topeng): Aku memahat seribu topeng. Topengmu bukan untuk menakuti. Rahangnya bisa terbuka supaya kamu bisa bernyanyi.
kunang: Bernyanyi? Selama ini aku hanya menggigit.
gentala: Topeng yang baik tidak menyembunyikan. Topeng yang baik memberi keberanian.
! teka
= Nyanyian Telaga | lentera
> rumpun
kunang: Aku ingat sekarang. Aku penjaga telaga. Aku meminta dilupakan supaya tidak sedih saat orang-orang pergi.
* duel kunang bayang
yuna: Kami tidak ke mana-mana. Bernyanyilah.
kunang (Jurus): Dengar, kunang-kunangku. Lagunya masih ada.
kunang: Topengku menghadap Simpul dan tersenyum. Aku juga.`,
  kazumi: `= Hujan ke Samping | lentera
> bukit
kazumi: Hujan turun ke samping, ke atas, dan sekali ke dalam sepatuku. Ini penghinaan.
! ambil 4 Tetes Tersesat
kazumi: Tetes ini dari laut. Yang ini dari air mata. Yang ini dari kuah sup. Tunggu, kenapa ada sup?
= Kerupuk Musim Hujan | nusa
> desa
kapten_kerupuk (Tangkis_Kriuk): Musuh terbesarku adalah hujan! Kerupukku melempem!
kazumi (Buka_Payung): Masuklah ke bawah payungku, Kapten. Muat dua orang dan satu kaleng.
! lawan tuyul 4
kapten_kerupuk: Kriuk! Masih renyah! Kau pahlawan sejati, Nak Payung!
= Payung untuk Dua Orang | lentera
> desa
kazumi: Payung ini terlalu besar untuk satu orang. Dulu Ayah selalu di sebelah kiri.
! lawan pemanah 4
yuna: Sisi kirinya kosong. Boleh aku berdiri di sini sampai hujan reda?
kazumi: Boleh. Tapi kuperingatkan, aku banyak bicara.
kazumi (Melayang): Hujan mengalir ke Simpul. Penjaga hujan yang baik mengantar sampai tujuan!`,
  damar: `= Ronda Tanpa Malam | nusa
> desa
damar: Bagaimana cara ronda kalau malam tidak selesai-selesai?
! lawan gulita 4
damar (Angkat_Lentera): Jawabannya sama saja. Berjalan, menyapa, memastikan semua pintu tertutup.
= Lentera Kedua | nusa
> dermaga
bocah: Bang Damar, aku takut gelap, tapi aku mau ikut ronda.
damar: Aku juga takut gelap. Pegang lentera yang kecil ini.
! ambil 4 Minyak Lentera
damar: Dulu aku menjaga sendirian. Sekarang gelapnya kalah jumlah. Benangku kusambungkan ke Simpul.`,
  laras: `= Gong yang Bisu | nusa
> candi
laras: Gongku tidak berbunyi sejak purnama tersangkut. Senja menunggu aba-aba yang tidak pernah datang.
! teka
laras (Tabuh_Gong): Ia berbunyi! Pelan, seperti orang baru bangun.
= Senja untuk Semua | nusa
> bukit
laras: Tiap dunia punya senja sendiri. Aku ingin mendengar semuanya sekaligus.
! lawan bayang 4
narumi: Kutahan badainya di kejauhan. Senjamu akan bersih sampai bintang pertama.
laras: Gemanya sampai ke Simpul dan kembali lagi. Mereka mendengar kita.`,
  bimo: `= Pantun Penggali | nusa
> sawah
bimo (Pantun): Jalan-jalan membawa sekop, tergelincir di tepi kali. Tanah retak jangan dicolok, nanti retaknya makin berani.
! ambil 4 Tanah Hangat
bimo: Retakan ditambal dengan tanah dan tawa. Yang kedua gratis.
= Lubang Paling Dalam | nusa
> ruang
bimo: Aku menggali dan bertemu langit. Langit! Di bawah tanah!
! lawan buto 2
bimo (Hantam_Sekop): Kututup rapat. Tapi kudengar suara tenun dari sana. Simpul rupanya di bawah kaki kita juga.`,
  ratri: `= Langit yang Berkedip | nusa
> bukit
ratri: Bintang di timur berkedip tiga kali. Itu bahasa lama untuk "tolong".
! ambil 4 Debu Bintang
ratri: Pesannya dari Nokturna. Mereka jatuh perlahan dan terlalu sopan untuk berteriak.
= Balasan untuk Nokturna | nokturna
> observatorium
soraia: Kamu yang membalas kedipan kami? Kukira itu gangguan alat.
ratri (Panah_Bintang): Kubalas dengan panah. Maaf kalau mengenai atap.
! teka
ratri: Dua langit, satu bahasa. Bintang terakhir menunjuk Simpul.`,
  ki_wungkal: `= Besi dari Langit | nusa
> candi
ki_wungkal: Meteor jatuh di candi. Besi langit hanya bisa ditempa orang yang sabar. Sayangnya aku pemarah.
! ambil 4 Besi Meteor
ki_wungkal (Tempa): Kupukul sambil menghitung napas. Sudah seribu. Aku jadi mengantuk, bukan marah.
= Senjata yang Tidak Melukai | nusa
> desa
ki_wungkal: Seumur hidup aku menempa senjata. Hari ini aku menempa jarum.
! lawan bayang 4
suri: Jarum terbaik yang pernah kupegang, Empu. Untuk menjahit apa?
ki_wungkal: Langit, Nak. Kita jahit langitnya di Simpul.`,
  jagat: `= Otot dan Bebek | nusa
> sawah
jagat: Aku bisa mengangkat gajah, tetapi bebek ini tidak mau pindah.
! ambil 4 Bebek Tersesat
jagat: Rahasianya jagung. Bukan otot. Aku merasa dikhianati latihanku.
= Pukulan Lembut | kagari
> dojo
kaizen: Pecahkan batu itu tanpa merusak bunganya.
jagat (Pukulan_Batu): Pelan. Pelan. Pelan sekali. Retak! Bunganya selamat!
! lawan bayang 4
jagat: Tenaga paling besar ternyata tenaga yang ditahan. Aku siap memegang benang di Simpul tanpa memutusnya.`,
  mpu_gendis: `= Klepon Sakti | nusa
> desa
mpu_gendis (Tawarkan_Kue): Makan dulu, baru menyelamatkan dunia. Perut kosong membuat jurus meleset.
! ambil 4 Gula Aren
mpu_gendis: Bagus. Awas, isinya meletus. Seperti cucuku.
= Jurus Terakhir Nenek | nusa
> bukit
bocah: Nek, benarkah Nenek dulu pendekar angin?
mpu_gendis (Kuda_Kuda): Dulu? Mundur tiga langkah, Cu.
! lawan buto 2
mpu_gendis (Jurus_Angin): Resep dan jurus itu sama. Harus diwariskan sebelum dingin. Bungkus sebagian untuk orang-orang di Simpul.`,
  sagara: `= Ombak yang Berhenti | nusa
> dermaga
sagara: Laut diam seperti kaca. Penari ombak tanpa ombak itu cuma orang basah.
! teka
sagara (Tendangan_Ombak): Satu riak! Itu cukup. Semua ombak besar berawal dari satu riak.
= Menari dengan Bulan | nokturna
> danau
selene: Pasang surutmu mengikuti bulanku. Selama ini kita menari berjauhan.
sagara (Tarian_Ombak): Kalau begitu, hari ini kita menari berhadapan!
! lawan resi 3
sagara: Ombak terakhirnya berujung di Simpul. Ayo berselancar.`,
  tirta_baja: `= Wasit Tidak Memihak | nusa
> desa
tirta_baja (Kibas_Bendera): Pelanggaran! Retakan memasuki lapangan tanpa izin!
! lawan bayang 4
tirta_baja: Skor sementara: warga satu, retakan nol. Pertandingan berlanjut.
= Peraturan yang Belum Ditulis | voltara
> lab
tirta_baja: Pertanyaan. Mesin mengikuti aturan. Mengapa aku ingin menang untuk mereka?
rei: Itu namanya sayang, Kawan. Tidak ada di buku panduan.
! ambil 4 Sekrup Perasaan
tirta_baja: Aturan baru dicatat: wasit boleh memihak teman. Tujuan berikutnya: Simpul.`,
  wulung: `= Juara Tanpa Lawan | nusa
> candi
wulung (Pose_Juara): Wulung, juara tujuh kampung! Siapa berani? Tidak ada? Lagi?
! lawan bayang 4
wulung: Menang itu sepi kalau tidak ada yang menepuk punggungmu.
= Topeng Dilepas | nusa
> sawah
gentala: Kau tak pernah melepas topengmu, bahkan saat makan.
wulung: Di baliknya ada anak yang selalu dipilih terakhir waktu bermain.
! ambil 4 Bulu Elang
wulung (Cakar_Elang): Hari ini aku memilih duluan. Kupilih kalian semua. Regu Simpul, berangkat!`,
  nala: `= Arus Berbalik | nusa
> dermaga
nala (Dengar_Paus): Paus bernyanyi mundur. Lagunya berarti "jangan lewat sini".
! ambil 4 Botol Pesan
nala: Semua botol berisi pesan yang sama dari dunia berbeda: "Apakah ada orang di sana?"
= Menjawab Botol | lentera
> telaga
nala: Akan kujawab satu per satu. "Ya. Ada. Kami sedang menuju ke tempatmu."
! lawan pemanah 3
kunang: Botolmu sampai di telagaku. Itu surat pertamaku.
nala (Tunjuk_Arah): Semua arus bertemu di satu muara. Namanya Simpul.`,
  rimau: `= Harimau yang Suka Berenang | nusa
> dermaga
rimau: Orang bilang harimau takut air. Aku bilang orang takut harimau basah.
! lawan tuyul 4
rimau (Auman): Kembalikan ikanku! Itu ikan untuk nenek di ujung kampung!
= Sepupu dari Rimba | cakarangin
> curug
wira: Kamu biru. Kamu punya sirip. Kamu yakin kita sepupu?
rimau: Belangnya sama. Lagi pula, siapa lagi yang mau berbagi ikan denganmu?
! ambil 4 Ikan Perak
rimau (Berenang): Laut, rimba, sama saja. Semua mengalir ke Simpul. Pegang ekorku!`,
  karang: `= Rumah Ikan Kecil | nusa
> dermaga
karang: Tiga ikan tinggal di bahuku. Mereka gelisah. Air laut merembes ke langit.
! ambil 4 Bibit Terumbu
karang (Tembok_Karang): Tumbuhlah pelan. Tidak perlu buru-buru. Aku di sini.
= Seribu Tahun Lagi | argentia
> danau
talia: Berapa umurmu?
karang: Aku tumbuh satu jari setiap tahun. Jadi, cukup lama untuk mengenal sabar.
! lawan buto 2
karang (Hantam_Karang): Sabar bukan berarti diam. Simpul akan kujaga seribu tahun lagi.`,
  pipit: `= Layangan dan Petir | nusa
> bukit
pipit (Terbangkan_Layang): Layang-layangku tersangkut di retakan. Kalau kutarik, dunia sebelah ikut tertarik!
! ambil 4 Bilah Bambu
pipit: Kubuat yang baru, lebih besar. Ekornya dari seprai Ibu. Jangan bilang-bilang.
= Tali Terpanjang | kagari
> tebing
narumi: Kudengar kamu menangkap petir dengan benang. Aku memburunya dengan sabit. Mari kita bandingkan.
pipit (Tangkap_Petir): Dapat! Petirnya jinak! Ia cuma mau diajak main!
! lawan resi 3
pipit: Taliku cukup panjang sampai ke Simpul. Sudah kuukur!`,
  togar: `= Mutiara Pinjaman | nusa
> dermaga
togar: Mutiara ini kupinjam dari kerang seratus tahun. Janjinya, kukembalikan bersama satu cerita.
! ambil 4 Mutiara Kecil
togar (Lempar_Mutiara): Cerita apa, ya? Yang ada akunya, tentu.
= Cerita untuk Kerang | nokturna
> danau
togar: Aku menyelam ke telaga dan keluar di langit. Kerang itu tidak akan percaya.
! lawan bayang 3
rasi: Kugambarkan petanya, supaya ada bukti.
togar (Menyelam): Mutiara kukembalikan, cerita kubawa pulang. Bab terakhirnya di Simpul.`,
  pak_rt_baja: `= Rapat Darurat | nusa
> desa
pak_rt_baja (Pukul_Kentongan): Rapat warga dimulai! Agenda pertama: langit robek. Agenda kedua: iuran sampah.
! lawan bayang 4
pak_rt_baja: Agenda pertama ditunda. Agenda kedua lunas semua, alhamdulillah.
= Tamu dari Tujuh Dunia | nusa
> candi
pak_rt_baja: Seluruh dunia bertabrakan, artinya seluruh dunia menjadi tetangga. Saya wajib mendata.
! ambil 4 Formulir Tamu
hiroto: Kolom pekerjaan saya isi "pahlawan". Boleh, Pak?
pak_rt_baja (Mode_Baja): Boleh. Saya isi "ketua RT". Sama saja artinya. Rapat berikutnya di Simpul!`,
  kapten_kerupuk: `= Kriuk Pertama | nusa
> desa
kapten_kerupuk (Pose_Pahlawan): Aku Kapten Kerupuk! Musuhku melempem, temanku renyah!
! lawan tuyul 4
kapten_kerupuk: Mereka mencuri kalengku! Isinya bukan kerupuk. Isinya keberanian. Dan kerupuk.
= Pahlawan yang Diremehkan | voltara
> akademi
kapten_kerupuk: Mereka menertawakan jubahku. Aku biasa ditertawakan. Itu artinya mereka tertawa.
sumire: Anak-anak yang tadi takut sekarang tersenyum. Itu kekuatan sungguhan, Kapten.
! ambil 4 Kerupuk Terbang
kapten_kerupuk (Tangkis_Kriuk): Pasukan Kriuk menuju Simpul! Bawa kecap!`,
  mbak_kilat: `= Paket Salah Alamat | nusa
> sawah
mbak_kilat (Salah_Alamat): Alamatnya "di sebelah kemarin, belok kiri". Pelanggan zaman sekarang!
! ambil 4 Paket Tercecer
mbak_kilat: Semua terkirim! Kecuali satu. Penerimanya tertulis "Yang Kesepian".
= Paket Terakhir | argentia
> kastil
mbak_kilat: Siapa di sini yang bernama Yang Kesepian? Tolong jangan semuanya angkat tangan.
aurelia: Isinya apa?
mbak_kilat: Undangan makan bersama. Tempatnya di Simpul, waktunya kapan saja.
! lawan bayang 4
mbak_kilat (Lari_Kilat): Kukirim ke semua orang! Bebas ongkos!`,
  dokter_kabel: `= Penanak yang Hidup | nusa
> desa
dokter_kabel: Ciptaanku hidup! Ia bisa menanak nasi, menari, dan sayangnya, berpendapat.
! ambil 4 Kabel Warna
dokter_kabel (Serang_Nasi): Mode serang sudah siap. Mode tenang masih dalam pengembangan.
= Mesin yang Kangen | voltara
> lab
dokter_kabel: Penanakku mogok. Kuperiksa semua kabel. Tidak ada yang rusak. Ia hanya rindu makan ramai-ramai.
! teka
rei: Kami bawa piring. Empat puluh piring.
dokter_kabel: Ia menyala lagi! Diagnosis: kesepian. Obat: teman. Resep berikutnya kita tebus di Simpul.`,
  si_mager: `= Rebahan Agung | nusa
> sawah
si_mager (Menguap): Dunia mau berakhir? Bisa tidak setelah tidur siang?
! lawan gulita 4
si_mager: Aku bergerak tiga langkah. Itu rekor tahun ini.
= Bangun demi Teman | cakarangin
> gua
wira: Mager, anak-anak rimba terjebak di gua. Aku tahu kamu lelah.
si_mager (Rebahan): Hmm. Rebahan itu enak karena ada yang aman di sekitarku. Kalau mereka tidak aman, bantalku terasa keras.
! lawan buto 2
si_mager: Selesai. Aku berdiri dua menit penuh demi kalian. Gendong aku ke Simpul.`,
  lintang: `= Tempayan Sunyi | nusa
> candi
lintang (Tangkap_Suara): Tempayanku kosong. Semua suara yang kusimpan bocor lewat retakan.
! ambil 4 Suara Tawa
lintang: Yang pertama kembali adalah tawa bayi. Selalu tawa bayi yang paling kuat.
= Suara Ayah | lentera
> kuil
lintang: Ada satu suara yang tidak pernah berani kubuka. Suara Ayah, hari terakhirnya di rumah.
yuna: Aku temani. Lentera ini tidak akan padam.
! teka
lintang (Lepas_Suara): "Jaga adikmu, dan jangan lupa makan." Hanya itu. Ternyata hanya cinta. Ayo, Simpul menunggu.`,
  gentala: `= Topeng Ketujuh | nusa
> candi
gentala (Memahat): Enam topeng untuk enam rasa. Yang ketujuh selalu gagal. Aku tidak tahu rasa apa itu.
! ambil 4 Kayu Pule
gentala: Bukan marah, bukan sedih. Seperti keduanya, tetapi hangat.
= Wajah untuk Bayangan | nokturna
> pustaka
selene: Bayangan di perpustakaan menangis tanpa wajah.
gentala (Pakai_Topeng): Rindu. Itu rasa ketujuh. Akan kupahatkan wajah supaya ia bisa mengungkapkannya.
! lawan resi 3
gentala: Topeng terakhir ini bukan untukku. Akan kuberikan kepada dia yang menunggu di Simpul.`,
  suri: `= Anyaman Putus | nusa
> desa
suri (Menganyam): Tikar nenekku terurai sendiri semalam. Setiap helai menunjuk arah yang berbeda.
! ambil 4 Helai Pandan
suri: Kuanyam lagi. Tujuh helai, tujuh arah. Hasilnya malah lebih kuat.
= Jala untuk Langit | nusa
> dermaga
suri: Kalau tikar bisa menyatukan, jala juga bisa. Kita jaring potongan langit yang jatuh.
! lawan api 4
ki_wungkal: Jarumku, anyamanmu. Dengan ini langit bisa ditambal.
suri (Jerat_Anyaman): Alat tenun di Simpul pasti sedang kesepian. Menenun itu pekerjaan ramai-ramai.`,
  kakek_panca: `= Lupa Lagi | nusa
> candi
kakek_panca (Lupa): Aku kemari untuk hal yang sangat penting. Sangat, sangat penting. Apa, ya?
! ambil 4 Halaman Kitab
kakek_panca: Ah! Aku mencari kitab ini. Di dalamnya tertulis: "Jangan lupa mencari kitab ini."
= Yang Tidak Boleh Lupa | nusa
> bukit
laras: Kakek masih ingat nenekku?
kakek_panca: Aku lupa letak kacamataku, lupa hari, lupa sudah makan. Tetapi ia tertawa dengan kepala miring ke kiri. Itu aku ingat.
! teka
kakek_panca (Baca_Jurus): Yang disayangi tidak disimpan di kepala, Nak. Ayo ke Simpul, sebelum aku lupa jalannya.`,
  arang: `= Pintu dari Arang | nusa
> dermaga
arang (Lukis_Pintu): Aku melukis pintu, dan pintunya bisa dibuka. Masalahnya, sekarang ada yang mengetuk dari sisi lain.
! lawan bayang 4
arang: Kututup. Tetapi ketukannya sopan. Tiga kali, lalu menunggu.
= Mengetuk Balik | nokturna
> pustaka
arang: Aku mengetuk tiga kali dari sini. Ada jawaban: "Kamu juga suka menggambar?"
! teka
soraia: Itu catatanku di pinggir buku, waktu berumur delapan tahun.
arang (Menyelinap): Jadi pintuku menembus waktu. Yang berikutnya kulukis menuju Simpul. Silakan masuk duluan.`
};
// ---- urai naskah menjadi langkah
const baris = (t) => { const B = []; let b = null, q = null; for (const l of t.split('\n')) { const s = l.trim(); if (!s) continue; if (s[0] === '=') { const [j, d] = s.slice(1).split('|').map((x) => x.trim()); B.push(b = { judul: j, dunia: d, langkah: [] }); q = null; } else if (s[0] === '>') { b.langkah.push({ t: 'pergi', tempat: s.slice(1).trim() }); q = null; } else if (s[0] === '*') { const a = s.slice(1).trim().split(/\s+/); b.langkah.push({ t: 'sinema', nama: a[0], a: a.slice(1) }); q = null; } else if (s[0] === '!') { const a = s.slice(1).trim().split(/\s+/); if (a[0] === 'lawan') b.langkah.push({ t: 'lawan', musuh: a[1], n: +a[2] }); else if (a[0] === 'ambil') b.langkah.push({ t: 'ambil', n: +a[1], nama: a.slice(2).join(' ') }); else b.langkah.push({ t: a[0] }); q = null; } else { const m = /^([\w]+)(?:\s*\((\w+)\))?:\s*(.+)$/.exec(s); if (!m) throw new Error('Naskah: ' + s); if (!q) b.langkah.push(q = { t: 'bicara', L: [] }); q.L.push({ s: m[1], k: m[2], x: m[3].includes(' / ') ? m[3].split(' / ') : m[3] }); } } return B; };
const SIMPAN = {}; export const kisah = (k) => SIMPAN[k] ||= baris(KISAH[k]);
let UT = null; export const naskahUtama = (n, awal, urut) => { UT ||= { prolog: baris(PROLOG)[0], tamat: baris(TAMAT)[0], ...Object.fromEntries(Object.entries(BAB).map(([k, t]) => [k, baris(t)[0]])) }; if (n === 0) return { ...UT.prolog, dunia: urut[0] }; if (n <= 7) return UT[urut[n - 1]]; return n === 8 ? UT.tamat : null; };
export const GAYA = ['tegas', 'ceria', 'tenang', 'jenaka', 'lembut'];
export const SEMUA_KISAH = Object.keys(KISAH);
