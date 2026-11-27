"""Machine (AI) translations of all 250 synthetic questions into isiZulu, Sesotho and Setswana.

This file holds the first ten questions of each category (ids hm-sa-0001 to -0010, -0026 to
-0035, ...); synthetic_translations_b.py holds questions 11 to 25, merged in at the end.
Translated by an AI model for the HarvestMind prototype (Nov 2026) and NOT checked by fluent
speakers: they may contain errors in grammar, vocabulary and tone. Sesotho uses the South
African orthography. Technical terms without a common local word (El Niño, Faidherbia albida,
push-pull, Newcastle) are kept in English, as farmers often do.
Format: id -> (isiZulu, Sesotho, Setswana)
"""

TRANSLATIONS = {
    # ---- Climate-resilient farming practices ----
    "hm-sa-0001": (
        "Ingabe ukulima kokulondoloza ngemigodi yokutshala kuyasiza ensimini yami encane onyakeni owomile?",
        "Na temo ya paballo ka mekoti ya ho jala e na le molemo tshimong ya ka e nyane selemong se omileng?",
        "A temo ya tshomarelo ka mesima ya go jala e na le mosola mo tshimong ya me e nnye mo ngwageng o o omeletseng?"),
    "hm-sa-0002": (
        "Ngabe kufanele ngishintshe ingxenye yensimu yami yommbila ngitshale amabele noma unyawothi ngenxa ye-El Niño?",
        "Na ke lokela ho fetola karolo ya tshimo ya ka ya poone ke jale mabele kapa leotsa ka lebaka la El Niño?",
        "A ke tshwanetse go fetola karolo ya tshimo ya me ya mmidi ke jale mabele kgotsa lebelebele ka ntlha ya El Niño?"),
    "hm-sa-0003": (
        "Ukutshala ummbila uhlanganiswe nembumba kungawusiza kanjani umndeni wami uma izimvula zehluleka?",
        "Ho jala poone hammoho le dinawa ho ka thusa lelapa la ka jwang ha dipula di sa ne?",
        "Go jala mmidi mmogo le dinawa go ka thusa lelapa la me jang fa dipula di sa na?"),
    "hm-sa-0004": (
        "Yini ukulima okuhlakaniphile ngesimo sezulu, futhi umlimi omncane angaqala kanjani?",
        "Temo e bohlale ya maemo a lehodimo ke eng, mme sehwai se senyane se ka qala jwang?",
        "Temo e e botlhale ya tlelaemete ke eng, mme molemi yo monnye a ka simolola jang?"),
    "hm-sa-0005": (
        "Zikhona yini izinhlobo zikabhontshisi ezibekezelela isomiso engingazitshala kule sizini?",
        "Na ho na le mefuta ya dinawa e mamellang komello eo nka e jalang sehleng sena?",
        "A go na le mefuta ya dinawa e e itshokelang leuba e ke ka e jalang mo pakeng eno?"),
    "hm-sa-0006": (
        "Ngingazigcina kanjani izinsalela zezitshalo ensimini yami esikhundleni sokuba izinkomo zizidle zonke?",
        "Nka boloka masalla a dijalo tshimong ya ka jwang ho ena le hore dikgomo di a je kaofela?",
        "Ke ka boloka masalela a dijwalo mo tshimong ya me jang go na le gore dikgomo di a je otlhe?"),
    "hm-sa-0007": (
        "Ingabe kufanele ngitshale ngezinsuku ezahlukene ukuze nginciphise ingozi yesikhathi esomile?",
        "Na ke lokela ho jala ka matsatsi a fapaneng ho fokotsa kotsi ya nako e omileng?",
        "A ke tshwanetse go jala ka malatsi a a farologaneng go fokotsa kotsi ya paka e e omeletseng?"),
    "hm-sa-0008": (
        "Yiziphi izinhlobo zomdumbula noma zikabhatata okufanele ngizengeze ukuze ngivikele ukudla komndeni wami onyakeni wesomiso?",
        "Ke mefuta efe ya kasava kapa ya ditapole tse monate eo ke lokelang ho e eketsa ho sireletsa dijo tsa lelapa la ka selemong sa komello?",
        "Ke mefuta efe ya kasava kgotsa ya ditapole tse di monate e ke tshwanetseng go e oketsa go sireletsa dijo tsa lelapa la me mo ngwageng wa leuba?"),
    "hm-sa-0009": (
        "Izihlahla zokulima ngokuhlanganisa njenge-Faidherbia albida zingayisiza kanjani insimu yami yommbila?",
        "Difate tsa temo ya meru jwalo ka Faidherbia albida di ka thusa tshimo ya ka ya poone jwang?",
        "Ditlhare tsa temo-dikgwa jaaka Faidherbia albida di ka thusa tshimo ya me ya mmidi jang?"),
    "hm-sa-0010": (
        "Kungcono yini ukutshala ummbila ovuthwa masinyane noma ovuthwa sekwephuzile esizinini enemvula engaphansi kokujwayelekile?",
        "Na ho molemo ho jala poone e butswang kapele kapa e butswang morao sehleng sa pula e ka tlase ho e tlwaelehileng?",
        "A go botoka go jala mmidi o o butswang ka bonako kgotsa o o butswang morago mo pakeng ya pula e e kwa tlase ga e e tlwaelegileng?"),
    # ---- Crop pests and diseases ----
    "hm-sa-0026": (
        "Isibungu sasempini (fall armyworm) sidla amaqabunga ommbila wami omncane. Ngingasilawula kanjani ngokuphepha?",
        "Seboko sa fall armyworm se ja makgasi a poone ya ka e nyane. Nka se laola jwang ka polokeho?",
        "Seboko sa fall armyworm se ja matlhare a mmidi wa me o mmotlana. Ke ka se laola jang ka polokesego?"),
    "hm-sa-0027": (
        "Izibungu ze-stalk borer zimba imigudu ngaphakathi eziqwini zommbila wami. Ngingenzani?",
        "Diboko tsa stalk borer di cheka diphaephe ka hare ho dikutu tsa poone ya ka. Nka etsang?",
        "Diboko tsa stalk borer di epa mesima mo teng ga dikutu tsa mmidi wa me. Ke ka dira eng?"),
    "hm-sa-0028": (
        "Amaqabunga katamatisi wami anamachashazi amnyama anezindingilizi ngemuva kwezimvula. Ngingakuvimba kanjani ukuthi kungasakazeki?",
        "Makgasi a tamati ya ka a na le matheba a matsho a nang le mesele ka mora dipula. Nka thibela jwang hore e se ke ya ata?",
        "Matlhare a tamati ya me a na le matheba a mantsho a a nang le mesele morago ga dipula. Ke ka thibela jang gore e se ka ya anama?"),
    "hm-sa-0029": (
        "Ngiwuvikela kanjani ummbila wami ogciniwe ezimbungwaneni nase-larger grain borer?",
        "Nka sireletsa poone ya ka e bolokilweng jwang ho dikokonyana le larger grain borer?",
        "Ke ka sireletsa mmidi wa me o o bolokilweng jang mo dikokonyaneng le larger grain borer?"),
    "hm-sa-0030": (
        "Izintwala zezitshalo zimboze amaklabishi ami. Zikhona yini izindlela zemvelo zokuzilawula?",
        "Dinta tsa dimela di koahetse dikhabeche tsa ka. Na ho na le mekgwa ya tlhaho ya ho di laola?",
        "Dintsi tsa dimela di khupeditse dikhabetshe tsa me. A go na le mekgwa ya tlholego ya go di laola?"),
    "hm-sa-0031": (
        "Ngingakuvimba kanjani ukugula kwe-maize streak virus esivunweni sami esilandelayo?",
        "Nka thibela jwang maize streak virus kotulong ya ka e latelang?",
        "Ke ka thibela jang maize streak virus mo thobong ya me e e latelang?"),
    "hm-sa-0032": (
        "Izibungwane ezibomvu (red spider mites) zilimaza utamatisi wami kulesi simo sezulu esishisayo. Kufanele ngenzeni?",
        "Dikokwanyana tse kgubedu (red spider mites) di senya tamati ya ka maemong ana a mocheso. Ke lokela ho etsang?",
        "Ditshenekegi tse dikhibidu (red spider mites) di senya tamati ya me mo bosweng jo bo mogote. Ke tshwanetse go dira eng?"),
    "hm-sa-0033": (
        "Kubikwe izintethe eduze. Ngingazivikela kanjani izitshalo zami?",
        "Ho tlalehilwe tsie haufi. Nka sireletsa dijalo tsa ka jwang?",
        "Go begilwe tsie gaufi. Ke ka sireletsa dijwalo tsa me jang?"),
    "hm-sa-0034": (
        "Amazambane ami ayabola ensimini. Ngingakuvimba kanjani lokhu esizinini esizayo?",
        "Ditapole tsa ka di bola tshimong. Nka thibela see jwang sehleng se tlang?",
        "Ditapole tsa me di bola mo tshimong. Ke ka thibela seno jang mo pakeng e e tlang?"),
    "hm-sa-0035": (
        "Ngiyisebenzisa kanjani indlela ye-push-pull ukugcina izibungu zeziqu zingangeni emmbileni wami?",
        "Nka sebedisa jwang mokgwa wa push-pull ho thibela diboko tsa dikutu poone ya ka?",
        "Ke ka dirisa jang mokgwa wa push-pull go thibela diboko tsa dikutu mo mmidong wa me?"),
    # ---- Crop production and planting decisions ----
    "hm-sa-0051": (
        "Isiphi isikhathi esingcono sokutshala ummbila eFree State?",
        "Nako e loketseng ka ho fetisisa ya ho jala poone Freistata ke efe?",
        "Nako e e siameng thata ya go jala mmidi kwa Foreisetata ke efe?"),
    "hm-sa-0052": (
        "Yisiphi isikhala phakathi kwezitshalo okufanele ngisisebenzise kumabele ensimini encane?",
        "Ke sebaka se kae pakeng tsa dimela seo ke lokelang ho se sebedisa bakeng sa mabele tshimong e nyane?",
        "Ke sekgala se kae magareng ga dimela se ke tshwanetseng go se dirisa mo mabeleng mo tshimong e nnye?"),
    "hm-sa-0053": (
        "Mangaki amantongomane okufanele ngiwatshale emgodini ngamunye?",
        "Ke dipeo tse kae tsa matokomane tseo ke lokelang ho di jala mokoting ka mong?",
        "Ke dipeo di le kae tsa manoko tse ke tshwanetseng go di jala mo mosimeng mongwe le mongwe?"),
    "hm-sa-0054": (
        "Kufanele ngithenge imbewu yommbila eyi-hybrid noma evundiswa ngokuvulekile kulo nyaka?",
        "Na ke lokela ho reka peo ya poone ya hybrid kapa e tswalwang ka ho bulehileng selemong sena?",
        "A ke tshwanetse go reka peo ya mmidi ya hybrid kgotsa e e tsalwang ka go bulega mo ngwageng ono?"),
    "hm-sa-0055": (
        "Ngazi kanjani ukuthi inhlabathi yami inomswakama owanele ukuqala ukutshala?",
        "Nka tseba jwang hore mobu wa ka o na le mongobo o lekaneng ho qala ho jala?",
        "Ke ka itse jang gore mmu wa me o na le bongola jo bo lekaneng go simolola go jala?"),
    "hm-sa-0056": (
        "Yiluphi uhlobo lukabhontshisi olunikeza isivuno esihle eHighveld?",
        "Ke mofuta ofe wa dinawa o fanang ka kotulo e ntle Highveld?",
        "Ke mofuta ofe wa dinawa o o nayang thobo e e siameng kwa Highveld?"),
    "hm-sa-0057": (
        "Kufanele ngiwufake nini umanyolo wokwengeza emmbileni wami?",
        "Ke lokela ho tshela monontsha wa top-dressing poone ya ka neng?",
        "Ke tshwanetse go tshela monontsha wa top-dressing mo mmidong wa me leng?"),
    "hm-sa-0058": (
        "Ngingakuthuthukisa kanjani ukumila kwezihlahla zikabhatata wami?",
        "Nka ntlafatsa jwang ho mela ha dikala tsa ditapole tse monate tsa ka?",
        "Ke ka tokafatsa jang go mela ga dikala tsa ditapole tse di monate tsa me?"),
    "hm-sa-0059": (
        "Yisiphi isikhathi esifanele sokuvuna ubhekilanga wami?",
        "Nako e nepahetseng ya ho kotula sonobolomo sa ka ke efe?",
        "Nako e e siameng ya go roba sonobolomo sa me ke efe?"),
    "hm-sa-0060": (
        "Ngingatshala yini isivuno sesibili sikabhontshisi ngemuva kokuvuna ummbila wami?",
        "Na nka jala kotulo ya bobedi ya dinawa ka mora ho kotula poone ya ka?",
        "A nka jala thobo ya bobedi ya dinawa morago ga go roba mmidi wa me?"),
    # ---- Cyclones and extreme weather ----
    "hm-sa-0076": (
        "Kubikezelwa isishingishane esizofika ogwini ngesonto elizayo. Ngingazivikela kanjani izitshalo zami nokudla okusanhlamvu engikugcinile?",
        "Ho bolela esale pele hore sefefo se seholo se tla fihla lebopong bekeng e tlang. Nka sireletsa dijalo tsa ka le lijo-thollo tse bolokilweng jwang?",
        "Go bolelelwa pele gore sefefo se segolo se tla goroga kwa lotshitshing mo bekeng e e tlang. Ke ka sireletsa dijwalo tsa me le dithoro tse di bolokilweng jang?"),
    "hm-sa-0077": (
        "Ngingayiqinisa kanjani indlu yezinkukhu zami ngaphambi kokuba kufike imimoya enamandla?",
        "Nka tiisa ntlo ya dikgoho tsa ka jwang pele ho fihla meya e matla?",
        "Ke ka nonotsha ntlo ya dikoko tsa me jang pele ga diphefo tse di maatla di goroga?"),
    "hm-sa-0078": (
        "Kufanele ngenzeni ngensimu yami yommbila ngemuva kokuba isichotho silimaze amaqabunga?",
        "Ke lokela ho etsang ka tshimo ya ka ya poone ka mora hore sefako se senye makgasi?",
        "Ke tshwanetse go dira eng ka tshimo ya me ya mmidi morago ga sefako se sentse matlhare?"),
    "hm-sa-0079": (
        "Ngingayivikela kanjani imfuyo yami ngesikhathi seziphepho ezinamandla ezinombani?",
        "Nka sireletsa mehlape ya ka jwang nakong ya dipula tsa sefefo tse nang le lehadima?",
        "Ke ka sireletsa leruo la me jang mo nakong ya dipula tsa matsubutsubu tse di nang le legadima?"),
    "hm-sa-0080": (
        "Imimoya yesishingishane iwise ubhanana wami. Ingabe izitshalo zingalulama?",
        "Meya ya sefefo e oketse dipanana tsa ka fatshe. Na dimela di ka hlaphoheloa?",
        "Diphefo tsa sefefo di wetse dipanana tsa me fa fatshe. A dimela di ka fola?"),
    "hm-sa-0081": (
        "Ngiyilungiselela kanjani ipulazi lami isizini yeziphepho phakathi kukaJanuwari noMashi?",
        "Nka lokisetsa polasi ya ka jwang sehla sa difefo pakeng tsa Pherekgong le Hlakubele?",
        "Ke ka baakanyetsa polase ya me jang paka ya matsubutsubu magareng ga Ferikgong le Mopitlwe?"),
    "hm-sa-0082": (
        "Amaza okushisa asevame kakhulu manje. Ngingayivikela kanjani imifino yami ngesikhathi sokushisa okukhulu?",
        "Maqhubu a mocheso a se a atile haholo hona jwale. Nka sireletsa meroho ya ka jwang nakong ya mocheso o feteletseng?",
        "Maqhubu a mogote a setse a atile thata jaanong. Ke ka sireletsa merogo ya me jang mo nakong ya mogote o o feteletseng?"),
    "hm-sa-0083": (
        "Isithwathwa silimaze amazambane ami izolo ebusuku. Ngingenzani manje?",
        "Serame se sentse ditapole tsa ka maobane bosiu. Nka etsang hona jwale?",
        "Segagane se sentse ditapole tsa me maabane bosigo. Ke ka dira eng jaanong?"),
    "hm-sa-0084": (
        "Ngingazivikela kanjani izithombo zami esithwathweni esifika ngaphambi kwesikhathi?",
        "Nka sireletsa dimelana tsa ka jwang serameng se tlang pele ho nako?",
        "Ke ka sireletsa dimelwana tsa me jang mo segaganeng se se tlang pele ga nako?"),
    "hm-sa-0085": (
        "Imimoya enamandla isuse uphahla lwesiphala sami. Ngikusindisa kanjani ukudla okusanhlamvu okumanzi?",
        "Meya e matla e hlobotse marulelo a polokelo ya ka ya lijo-thollo. Nka pholosa jwang lijo-thollo tse kolobileng?",
        "Diphefo tse di maatla di tlositse marulelo a sefalana sa me. Ke ka boloka jang dithoro tse di kolobileng?"),
    # ---- Drought and water scarcity ----
    "hm-sa-0101": (
        "Isibikezelo sithi le sizini izoma kakhulu. Ngingawonga kanjani amanzi engadi yami yemifino?",
        "Ponelopele e re sehla sena se tla omella haholo. Nka boloka metsi jwang bakeng sa serapa sa ka sa meroho?",
        "Ponelopele e re paka eno e tla omelela thata. Ke ka boloka metsi jang mo tshingwaneng ya me ya merogo?"),
    "hm-sa-0102": (
        "Ngingawaqoqa kanjani amanzi emvula ophahleni lwami ngiwasebenzisele imifino ezinyangeni ezomile?",
        "Nka bokella metsi a pula jwang marulelong a ka bakeng sa meroho dikgweding tse omileng?",
        "Ke ka kgobokanya metsi a pula jang mo marulelong a me go nosetsa merogo mo dikgweding tse di omeletseng?"),
    "hm-sa-0103": (
        "Umthombo wethu wamanzi (ibhorehole) uyoma. Singawahlukanisa kanjani amanzi ngobulungiswa phakathi kwabantu nemfuyo?",
        "Sediba sa rona se a psha. Re ka arolelana metsi jwang ka toka pakeng tsa batho le mehlape?",
        "Sediba sa rona se a kgala. Re ka abelana metsi jang ka tekatekano magareng ga batho le leruo?"),
    "hm-sa-0104": (
        "Ummbila wami uyabuna ngenxa yesikhathi eside sokoma. Usengakwazi yini ukukhiqiza isivuno?",
        "Poone ya ka e a pona ka lebaka la nako e telele e omileng. Na e sa ntse e ka hlahisa kotulo?",
        "Mmidi wa me o a swabelela ka ntlha ya paka e telele e e omeletseng. A o sa ntse o ka ntsha thobo?"),
    "hm-sa-0105": (
        "Izinkomo zami ziyonda ngoba amadlelo omile. Ngingazigcina kanjani ziphila?",
        "Dikgomo tsa ka di a ota hobane makgulo a omme. Nka di boloka di phela jwang?",
        "Dikgomo tsa me di a ota ka gonne mafulo a omeletse. Ke ka di boloka di tshela jang?"),
    "hm-sa-0106": (
        "Yiziphi izitshalo ezidinga amanzi amancane kakhulu onyakeni wesomiso?",
        "Ke dijalo dife tse hlokang metsi a fokolang ka ho fetisisa selemong sa komello?",
        "Ke dijwalo dife tse di tlhokang metsi a mannye thata mo ngwageng wa leuba?"),
    "hm-sa-0107": (
        "Kufanele ngiwunisele kangaki utamatisi wami uma amanzi eyindlala?",
        "Ke lokela ho nosetsa tamati ya ka hangata hakae ha metsi a fokola?",
        "Ke tshwanetse go nosetsa tamati ya me ga kae fa metsi a le seemo?"),
    "hm-sa-0108": (
        "Ingabe ukunisela ngokuconsa kufanelekile epulazini elincane elinamanzi amancane?",
        "Na nosetso ya marothodi e na le molemo polasing e nyane e nang le metsi a fokolang?",
        "A nosetso ya marothodi e na le mosola mo polaseng e nnye e e nang le metsi a mannye?"),
    "hm-sa-0109": (
        "Ngingakugcina kanjani ukudla kwemfuyo okwanele ukuze izimbuzi zami zidlule esomisweni?",
        "Nka boloka furu e lekaneng jwang hore dipudi tsa ka di fete komello?",
        "Ke ka boloka furu e e lekaneng jang gore dipodi tsa me di fete mo leubeng?"),
    "hm-sa-0110": (
        "Idamu lasesigodini sethu selicishe lingabi namanzi. Abalimi kufanele benzeni manje?",
        "Letamo la motse wa rona le batla le se na metsi. Dihwai di lokela ho etsang hona jwale?",
        "Letamo la motse wa rona le batla le sena metsi. Balemi ba tshwanetse go dira eng jaanong?"),
    # ---- Floods and excessive rainfall ----
    "hm-sa-0126": (
        "Izimvula ezinkulu zigcwalise insimu yami yommbila ngamanzi. Kufanele ngenzeni?",
        "Dipula tse matla di tletse tshimo ya ka ya poone ka metsi. Ke lokela ho etsang?",
        "Dipula tse di maatla di tladitse tshimo ya me ya mmidi ka metsi. Ke tshwanetse go dira eng?"),
    "hm-sa-0127": (
        "Umfula ugcwale wangena engadini yami yemifino. Ngingaphinda ngitshale khona manje?",
        "Noka e tletse ya kena serapeng sa ka sa meroho. Na nka jala hape hang hang?",
        "Noka e tletse ya tsena mo tshingwaneng ya me ya merogo. A nka jala gape ka bonako?"),
    "hm-sa-0128": (
        "Ngingakugcina kanjani ukudla kwami okusanhlamvu kome ngesikhathi sezimvula ezinkulu?",
        "Nka boloka lijo-thollo tsa ka di omile jwang nakong ya dipula tse matla?",
        "Ke ka boloka dithoro tsa me di omile jang mo nakong ya dipula tse di maatla?"),
    "hm-sa-0129": (
        "Ngiwakhipha kanjani amanzi ensimini yami ngemuva kwesikhukhula?",
        "Nka ntsha metsi jwang tshimong ya ka ka mora moroallo?",
        "Ke ka ntsha metsi jang mo tshimong ya me morago ga morwalela?"),
    "hm-sa-0130": (
        "Insimu yami yerayisi ibigcwele amanzi isikhathi eside kakhulu. Ingabe isivuno sizosinda?",
        "Tshimo ya ka ya raese e bile ka tlasa metsi nako e telele haholo. Na kotulo e tla phela?",
        "Tshimo ya me ya raese e ntse e le ka fa tlase ga metsi lobaka lo lo leele thata. A thobo e tla tshela?"),
    "hm-sa-0131": (
        "Yiziphi izitshalo engingazitshala ngemuva kokuba amanzi esikhukhula ehlile?",
        "Ke dijalo dife tseo nka di jalang ka mora hore metsi a moroallo a theohe?",
        "Ke dijwalo dife tse nka di jalang morago ga metsi a morwalela a fokotsegile?"),
    "hm-sa-0132": (
        "Ngingayivikela kanjani imfuyo yami ezifweni ezisakazwa amanzi ezikhukhula?",
        "Nka sireletsa mehlape ya ka jwang mafung a jalwang ke metsi a moroallo?",
        "Ke ka sireletsa leruo la me jang mo malwetseng a a anamisiwang ke metsi a morwalela?"),
    "hm-sa-0133": (
        "Imvula enkulu ikhukhule umanyolo wami. Kufanele ngiphinde ngiwufake?",
        "Pula e matla e hohotse monontsha wa ka. Na ke lokela ho o tshela hape?",
        "Pula e e maatla e gogotse monontsha wa me. A ke tshwanetse go o tshela gape?"),
    "hm-sa-0134": (
        "Imibhede ephakanyisiwe ingayisiza kanjani imifino yami esizinini esinamanzi amaningi?",
        "Mebete e phahamisitsweng e ka thusa meroho ya ka jwang sehleng se metsi haholo?",
        "Mebete e e godisitsweng e ka thusa merogo ya me jang mo pakeng e e metsi thata?"),
    "hm-sa-0135": (
        "Amasimu ethu asesigodini esigcwala izikhukhula. Singakunciphisa kanjani ukulahlekelwa kwethu minyaka yonke?",
        "Masimo a rona a sebakeng se kenwang ke meroallo. Re ka fokotsa tahlehelo ya rona jwang selemo se seng le se seng?",
        "Masimo a rona a mo lefelong le le tsenwang ke merwalela. Re ka fokotsa tatlhegelo ya rona jang ngwaga le ngwaga?"),
    # ---- Livestock management ----
    "hm-sa-0151": (
        "Ngingasithuthukisa kanjani isimo sezinkomo zami ngaphambi kobusika?",
        "Nka ntlafatsa jwang boemo ba dikgomo tsa ka pele ho mariha?",
        "Ke ka tokafatsa jang seemo sa dikgomo tsa me pele ga mariga?"),
    "hm-sa-0152": (
        "Izimbuzi zami kufanele zihlolwe kangaki ukuthi azinazo yini izikelemu?",
        "Dipudi tsa ka di lokela ho hlahlojwa diboko hangata hakae?",
        "Dipodi tsa me di tshwanetse go tlhatlhobelwa diboko ga kae?"),
    "hm-sa-0153": (
        "Kufanele ngiyiphe ini inkomo yami yobisi ukuze ikhiqize ubisi oluningi?",
        "Ke lokela ho fepa kgomo ya ka ya lebese ka eng hore e hlahise lebese le lengata?",
        "Ke tshwanetse go fepa kgomo ya me ya mashi ka eng gore e ntshe mashi a mantsi?"),
    "hm-sa-0154": (
        "Ngiyakha kanjani indlu enhle yezinkukhu ezizalela amaqanda ezingama-50?",
        "Nka aha jwang ntlo e ntle ya dikgoho tse 50 tse behelang mahe?",
        "Ke ka aga jang ntlo e e siameng ya dikoko di le 50 tse di beelang mae?"),
    "hm-sa-0155": (
        "Ngingazi kanjani ukuthi isithole sami sesilungele ukukhwelwa yinkunzi?",
        "Nka tseba jwang hore sethole sa ka se loketse ho tswaliswa?",
        "Ke ka itse jang gore moroba wa me o siametse go tlhatlhelwa ke poo?"),
    "hm-sa-0156": (
        "Iyiphi indlela engcono yokulumula amazinyane ezingulube?",
        "Ke mokgwa ofe o motle ka ho fetisisa wa ho kgwesa makgulong a dikolobe?",
        "Ke mokgwa ofe o o siameng thata wa go kgwisa dinamane tsa dikolobe?"),
    "hm-sa-0157": (
        "Ngingalenza kanjani utshani obomisiwe noma i-silage ukuze ngondle izilwane zami ngesikhathi sokoma?",
        "Nka etsa jwang furu e omisitsweng kapa silage ho fepa diphoofolo tsa ka nakong ya komello?",
        "Ke ka dira jang furu e e omisitsweng kgotsa silage go fepa diruiwa tsa me mo nakong ya leuba?"),
    "hm-sa-0158": (
        "Zingaki izimbuzi ezingadla ehektheni elilodwa ngaphandle kokulimaza idlelo?",
        "Ke dipudi tse kae tse ka fulang heketareng e le nngwe ntle le ho senya makgulo?",
        "Ke dipodi di le kae tse di ka fulang mo hekthareng e le nngwe kwa ntle ga go senya mafulo?"),
    "hm-sa-0159": (
        "Ngingayilawula kanjani imikhaza ezinkomeni zami?",
        "Nka laola dikgofa ho dikgomo tsa ka jwang?",
        "Ke ka laola dikgofa mo dikgomong tsa me jang?"),
    "hm-sa-0160": (
        "Izinkukhu zami kufanele zigonywe nini ngesifo seNewcastle?",
        "Dikgoho tsa ka di lokela ho entwa kgahlanong le lefu la Newcastle neng?",
        "Dikoko tsa me di tshwanetse go entelwa bolwetse jwa Newcastle leng?"),
    # ---- Soil and water conservation ----
    "hm-sa-0176": (
        "Insimu yami inemisele ejulile (izindonga) ngemuva kwezimvula. Ngingakuvimba kanjani ukuthi inhlabathi ikhukhuleke?",
        "Tshimo ya ka e na le dikgohlo tse tebileng ka mora dipula. Nka thibela jwang hore mobu o hoholwe?",
        "Tshimo ya me e na le dikgogola tse di boteng morago ga dipula. Ke ka thibela jang gore mmu o gogolwe?"),
    "hm-sa-0177": (
        "Ngiyakha kanjani imigwaqo yenhlabathi elandela umumo womhlaba ensimini ethambekile?",
        "Nka aha jwang mekoloko ya mobu e latelang sebopeho sa lefatshe tshimong e sekameng?",
        "Ke ka aga jang mesele ya mmu e e latelang sebopego sa lefatshe mo tshimong e e sekameng?"),
    "hm-sa-0178": (
        "Ngingayithuthukisa kanjani inhlabathi enesihlabathi engawagcini amanzi?",
        "Nka ntlafatsa jwang mobu wa lehlabathe o sa boloke metsi?",
        "Ke ka tokafatsa jang mmu wa motlhaba o o sa bolokeng metsi?"),
    "hm-sa-0179": (
        "Yiziphi izinzuzo zokumboza inhlabathi engadini yami yemifino?",
        "Melemo ya ho kwahela mobu serapeng sa ka sa meroho ke efe?",
        "Mesola ya go khurumetsa mmu mo tshingwaneng ya me ya merogo ke efe?"),
    "hm-sa-0180": (
        "Ngiwenza kanjani umquba ngezinsalela zezitshalo nomquba wezilwane?",
        "Nka etsa kompose jwang ka masalla a dijalo le moitedi?",
        "Ke ka dira motswakwa jang ka masalela a dijwalo le motshotelo?"),
    "hm-sa-0181": (
        "Kufanele ngihlole inhlabathi yami ngaphambi kokutshala, futhi ngingakwenza kuphi?",
        "Na ke lokela ho hlahloba mobu wa ka pele ke jala, mme nka e etsa kae?",
        "A ke tshwanetse go tlhatlhoba mmu wa me pele ke jala, mme nka go dira kae?"),
    "hm-sa-0182": (
        "Utshani be-vetiver bungakuvimba kanjani ukuguguleka kwenhlabathi epulazini lami?",
        "Jwang ba vetiver bo ka thibela kgoholeho ya mobu polasing ya ka jwang?",
        "Bojang jwa vetiver bo ka thibela kgogolego ya mmu mo polaseng ya me jang?"),
    "hm-sa-0183": (
        "Inhlabathi yami ine-asidi. Ukufaka umcako kungasiza kanjani?",
        "Mobu wa ka o na le asiti. Kalaka e ka thusa jwang?",
        "Mmu wa me o na le esiti. Kalaka e ka thusa jang?"),
    "hm-sa-0184": (
        "Ngiyakha kanjani imigqa yamatshe ensimini esentabeni?",
        "Nka aha jwang mela ya majwe tshimong e thabeng?",
        "Ke ka aga jang mela ya majwe mo tshimong e e mo thabeng?"),
    "hm-sa-0185": (
        "Izitshalo zokumboza zingayivikela yini inhlabathi yami ngesikhathi sokoma?",
        "Na dijalo tsa ho kwahela di ka sireletsa mobu wa ka nakong e omileng?",
        "A dijwalo tsa go khurumetsa di ka sireletsa mmu wa me mo nakong e e omeletseng?"),
    # ---- Weather, rainfall and seasonal conditions ----
    "hm-sa-0201": (
        "Izimvula zokuqala azikafiki nangoNovemba. Kufanele ngitshaleni manje?",
        "Dipula tsa pele di so ka di fihla le ka Pudungwana. Ke lokela ho jala eng hona jwale?",
        "Dipula tsa ntlha ga di ise di gorose le ka Ngwanatsele. Ke tshwanetse go jala eng jaanong?"),
    "hm-sa-0202": (
        "Isibikezelo semvula engaphansi kokujwayelekile sisho ukuthini epulazini lami kule sizini?",
        "Ponelopele ya pula e ka tlase ho e tlwaelehileng e bolelang polasing ya ka sehleng sena?",
        "Ponelopele ya pula e e kwa tlase ga e e tlwaelegileng e kaya eng mo polaseng ya me mo pakeng eno?"),
    "hm-sa-0203": (
        "Ngingasithola kuphi isibikezelo semvula sesizini sesifunda sami?",
        "Nka fumana kae ponelopele ya pula ya sehla bakeng sa setereke sa ka?",
        "Nka bona kae ponelopele ya pula ya paka ya kgaolo ya me?"),
    "hm-sa-0204": (
        "Izimvula zokuqala ezisebenzayo zilindeleke nini kule sizini?",
        "Dipula tsa pele tse nang le thuso di lebelletswe neng sehleng sena?",
        "Dipula tsa ntlha tse di nang le mosola di lebeletswe leng mo pakeng eno?"),
    "hm-sa-0205": (
        "Ngazi kanjani ukuthi izimvula seziqalile ngempela futhi sekuphephile ukutshala?",
        "Nka tseba jwang hore dipula di qadile ka nnete mme ho bolokehile ho jala?",
        "Ke ka itse jang gore dipula di simolotse tota mme go babalesegile go jala?"),
    "hm-sa-0206": (
        "Yini i-El Niño futhi izokuthinta kanjani ukulima eNingizimu Afrika?",
        "El Niño ke eng mme e tla ama temo jwang Borwa ba Afrika?",
        "El Niño ke eng mme e tla ama temo jang kwa Borwa jwa Aforika?"),
    "hm-sa-0207": (
        "Isibikezelo sithi uJanuwari kuya kuMashi kuzoma. Kufanele ngihlele kanjani?",
        "Ponelopele e re Pherekgong ho isa Hlakubele ho tla omella. Ke lokela ho rera jwang?",
        "Ponelopele e re Ferikgong go fitlha Mopitlwe go tla omelela. Ke tshwanetse go rulaganya jang?"),
    "hm-sa-0208": (
        "Izibikezelo zesizini zethembeke kangakanani kubalimi abancane?",
        "Diponelopele tsa sehla di tshepahala hakae ho dihwai tse nyane?",
        "Diponelopele tsa paka di ikanyega go le kae mo balemi ba bannye?"),
    "hm-sa-0209": (
        "Ingabe amazinga okushisa azoba phezulu kunokujwayelekile kulobu busika?",
        "Na mocheso o tla ba hodimo ho o tlwaelehileng hlabula sena?",
        "A mogote o tla nna kwa godimo ga o o tlwaelegileng mo selemong seno?"),
    "hm-sa-0210": (
        "Uyini umehluko phakathi kwesibikezelo sezulu nombono wesizini?",
        "Phapang pakeng tsa ponelopele ya boemo ba lehodimo le ponelopele ya sehla ke efe?",
        "Pharologano magareng ga ponelopele ya bosa le ponelopele ya paka ke efe?"),
    # ---- General agricultural advice ----
    "hm-sa-0226": (
        "Ngingaxhumana kanjani nesikhulu sezolimo endaweni yami?",
        "Nka ikopanya jwang le ofisiri ya temo sebakeng sa ka?",
        "Ke ka ikgolaganya jang le motlhankedi wa temo mo lefelong la me?"),
    "hm-sa-0227": (
        "Ngiqala kanjani ibhizinisi elincane lemifino engadini yami?",
        "Nka qala jwang kgwebo e nyane ya meroho ho tswa serapeng sa ka?",
        "Ke ka simolola jang kgwebo e nnye ya merogo go tswa mo tshingwaneng ya me?"),
    "hm-sa-0228": (
        "Abalimi abasha bangayithola kuphi imali yokuqala ukulima?",
        "Dihwai tse batjha di ka fumana kae tjhelete ya ho qala ho lema?",
        "Balemi ba basha ba ka bona kae madi a go simolola go lema?"),
    "hm-sa-0229": (
        "Ngijoyina kanjani noma ngisungula kanjani umfelandawonye wabalimi?",
        "Nka kena jwang kapa ka theha jwang kopanelo ya dihwai?",
        "Ke ka tsena jang kgotsa ka tlhoma jang mokgatlho wa balemi?"),
    "hm-sa-0230": (
        "Yimiphi imibhalo okufanele ngiyigcine ukuze ngazi ukuthi ipulazi lami liyenza yini inzuzo?",
        "Ke direkoto dife tseo ke lokelang ho di boloka ho tseba hore na polasi ya ka e etsa phaello?",
        "Ke direkoto dife tse ke tshwanetseng go di boloka go itse gore a polase ya me e dira poelo?"),
    "hm-sa-0231": (
        "Ngingayithola kanjani imakethe yommbila wami osele?",
        "Nka fumana jwang mmaraka bakeng sa poone ya ka e setseng?",
        "Ke ka bona jang mmaraka wa mmidi wa me o o setseng?"),
    "hm-sa-0232": (
        "Yikuphi ukuqeqeshwa okutholakalayo kubalimi abasha esifundazweni sami?",
        "Ke thupelo efe e fumanehang bakeng sa dihwai tse ntjha porofensing ya ka?",
        "Ke katiso efe e e gone ya balemi ba basha mo porofenseng ya me?"),
    "hm-sa-0233": (
        "Abalimi besifazane bangawuthola kanjani umhlaba nezikweletu?",
        "Dihwai tsa basadi di ka fumana mobu le dikadimo jwang?",
        "Balemi ba basadi ba ka bona lefatshe le dikadimo jang?"),
    "hm-sa-0234": (
        "Ngilibhala kanjani uhlelo olulula lwepulazi?",
        "Nka ngola moralo o bonolo wa polasi jwang?",
        "Ke ka kwala thulaganyo e e motlhofo ya polase jang?"),
    "hm-sa-0235": (
        "Kungcono yini ukuthengisa izilimo zami ngesikhathi sokuvuna noma ngizigcine kamuva?",
        "Na ho molemo ho rekisa dijalo tsa ka nakong ya kotulo kapa ho di boloka bakeng sa hamorao?",
        "A go botoka go rekisa dijwalo tsa me ka nako ya thobo kgotsa go di boloka go fitlha morago?"),
}

from synthetic_translations_b import TRANSLATIONS_B  # noqa: E402

TRANSLATIONS.update(TRANSLATIONS_B)
