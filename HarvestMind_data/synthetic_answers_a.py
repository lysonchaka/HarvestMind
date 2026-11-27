"""Synthetic reference answers, part A (first five categories).

AI-assisted drafts written for the HarvestMind prototype (Nov 2026). Each list follows the
order of the questions in build_harvestmind_data.QUESTIONS. Not reviewed by extension
officers. The answers give general guidance only: no pesticide or drug doses and no
diagnoses, and they refer farmers to extension officers or veterinarians where needed.
"""

ANSWERS_A = {
    "Climate-resilient farming practices": [
        # Conservation agriculture with planting basins (Masvingo)
        "Yes, planting basins are often worth it in a dry year. Basins catch the first rains and keep "
        "water and manure close to the plant, so crops can survive short dry spells. Dig them in the dry "
        "season before the rains, keep crop residues on the soil as mulch, and avoid ploughing. The work is "
        "hard in the first year but gets easier. Your extension officer can show you the right spacing.",
        # Switch maize to sorghum or millet because of El Nino (Botswana)
        "The SARCOF-33 outlook gives increased chances of below-normal rainfall over Botswana for the "
        "2026/27 season, linked to a strong El Niño. Sorghum and pearl millet need less water than maize "
        "and cope better with dry spells, so moving part of your field to them is a sensible way to spread "
        "risk. Keep some maize if you have good soil and water. Buy certified seed early, as demand rises "
        "in El Niño years.",
        # Intercropping maize with cowpeas (Malawi)
        "Cowpeas cover the soil between the maize rows, which keeps moisture in and reduces weeds. They "
        "also add nitrogen to the soil and mature faster than maize, so your family still harvests leaves "
        "and grain even if the maize fails. Plant the cowpeas between the maize rows a little after the "
        "maize has emerged. Ask your extension officer which cowpea variety suits your area.",
        # What is climate-smart agriculture (Eastern Cape)
        "Climate-smart agriculture means farming in ways that keep yields steady, help you cope with "
        "drought, floods and heat, and protect the soil. A small farmer can start with a few simple steps: "
        "keep crop residues on the soil, rotate maize with legumes, use drought-tolerant varieties, harvest "
        "rainwater, and follow the seasonal forecast. Start on a small part of your land and compare it "
        "with the rest. Your local extension office can tell you about training in the Eastern Cape.",
        # Drought-tolerant bean varieties (Lesotho)
        "Some bean varieties mature early and tolerate dry conditions better than others. Early-maturing "
        "varieties are useful in a season like 2026/27, when SARCOF-33 expects below-normal rainfall over "
        "Lesotho. Ask the Department of Agricultural Research or your extension officer which certified "
        "varieties are available this season. Plant when the soil is moist enough, and keep the soil "
        "covered with mulch to save water.",
        # Keep crop residues instead of cattle eating them (Southern Province, Zambia)
        "This is a common problem. Some options: agree with neighbours and village leaders on rules for "
        "grazing after harvest; fence a small area or use thorny branches around the field; cut and store "
        "part of the residues as fodder so that the cattle eat from a store and the rest stays on the "
        "field; and grow fodder crops or trees for the animals. A farmer group can make these rules work "
        "better than one farmer alone.",
        # Stagger planting dates (Gaza)
        "Yes, staggering planting is a good way to spread risk. Plant part of your field with the first "
        "good rains and the rest two to three weeks later, so that a dry spell does not hit all your crops "
        "at the flowering stage. The SARCOF-33 outlook expects below-normal to normal rainfall over "
        "southern Mozambique this season, so this approach is useful. Use short-season varieties for the "
        "later plantings.",
        # Cassava or sweet potato varieties for drought (Chikwawa)
        "Cassava and sweet potato are good food-security crops in drought years because they tolerate dry "
        "spells better than maize. Ask your extension officer or the Department of Agricultural Research "
        "Services for disease-free planting material of improved varieties, including orange-fleshed sweet "
        "potato, which is rich in vitamin A. Plant early with the first rains so that the roots establish "
        "before dry spells.",
        # Faidherbia albida (Eastern Province, Zambia)
        "Faidherbia albida is a tree that drops its leaves in the rainy season, so it does not shade the "
        "maize while it grows. The fallen leaves add nitrogen and organic matter to the soil, and maize "
        "under these trees often yields more. The trees grow slowly, so plant them now and protect young "
        "trees from livestock. Your extension officer or a forestry office can help you get seedlings.",
        # Early- or late-maturing maize in a below-normal season (North West)
        "In a below-normal rainfall season, early-maturing maize is usually safer because it needs water "
        "for a shorter time and is more likely to finish before the rains stop. SARCOF-33 expects "
        "below-normal rainfall over most of South Africa for 2026/27. Late-maturing maize can yield more "
        "in a good season but is riskier this year. Plant at a lower density to reduce competition for water.",
        # Shade nets for hotter summers (Limpopo)
        "Shade nets work well for leafy vegetables such as spinach, lettuce and Swiss chard, and for "
        "tomatoes and peppers, which suffer from sunburn and flower drop in extreme heat. They lower the "
        "temperature on the leaves and reduce water loss. SARCOF-33 expects above-normal temperatures for "
        "October 2026 to January 2027. Choose a net that lets enough light through and keep good airflow "
        "to avoid diseases.",
        # Community seed bank (Matabeleland South)
        "A community seed bank stores local and improved seed so that members can still plant after a bad "
        "season. Start with a small group, agree on rules for borrowing and returning seed, and choose a "
        "dry, cool, rat-proof storage place. Keep records of who has borrowed what. Focus on drought-tolerant "
        "crops like sorghum, millet and cowpeas. Your extension officer or local NGOs can help you set it up.",
        # Goats or chickens to spread climate risk (Leribe)
        "Yes, small livestock can spread your risk. Goats and chickens need less feed and water than "
        "cattle, multiply quickly and can be sold for cash when a crop fails. Start small, with animals "
        "suited to your area, and plan for housing, feed in the dry season and vaccinations. Your "
        "extension officer or a veterinary officer can advise you on getting started.",
        # Rotating maize with legumes (Shiselweni)
        "Rotating maize with legumes such as beans, groundnuts or cowpeas adds nitrogen to the soil, "
        "breaks the cycles of some pests and diseases, and improves soil structure so that it holds water "
        "better. In a changing climate, this makes your farm more stable from year to year. A simple plan "
        "is to plant maize on one half of the field and legumes on the other, then switch the next season.",
        # Insurance schemes for drought losses (Free State)
        "Some insurance companies and banks in South Africa offer crop insurance, and there are pilot "
        "schemes for small farmers, including weather-index insurance, which pays out when rainfall is "
        "below a set level. Ask your agricultural cooperative, your bank, or the Free State Department of "
        "Agriculture and Rural Development which schemes are open to small farmers in your area. Read the "
        "conditions carefully before you sign.",
        # Indigenous vegetables for heat (KwaZulu-Natal)
        "Many indigenous vegetables cope well with heat and dry spells, for example amaranth (imbuya), "
        "cowpea leaves, spider plant (cleome), blackjack, and pumpkin leaves. They need little fertiliser "
        "and are rich in nutrients. Plant them near the house where you can water them with grey water. "
        "Ask your extension officer or local farmers where to get good seed.",
        # Zai pits or planting basins (Tete)
        "Zai pits and planting basins are small holes dug before the rains and filled with manure or "
        "compost. They catch rainwater and keep it near the roots, so crops survive dry spells better. "
        "Dig the pits in the dry season and plant in them with the first rains. They are most useful on "
        "sandy or crusted soils and in dry areas like Tete. Your extension officer can show you the size "
        "and spacing.",
        # Pigeon peas along the edges (Zomba)
        "Yes, pigeon peas are a good choice. They are deep-rooted, tolerate drought, add nitrogen to the "
        "soil and give food and income after the maize is harvested. Many farmers in southern Malawi plant "
        "them between maize rows or along field edges. Pigeon peas grow slowly at first, so they do not "
        "compete much with the maize.",
        # Farmer group planning for El Nino (Manicaland)
        "Start by getting the seasonal forecast for your area from the Meteorological Services Department "
        "and SARCOF-33, which expects below-normal rainfall over much of Zimbabwe in 2026/27. As a group, "
        "you can buy drought-tolerant seed together, plan staggered planting, share water and labour, "
        "store fodder for livestock, and agree on a plan for selling animals early if grazing runs out. "
        "Invite your extension officer to a group meeting.",
        # Minimum tillage on heavy clay (Southern District, Botswana)
        "Minimum tillage can work on clay soil, but it needs care. Clay soil holds water well but becomes "
        "hard when dry. Keeping crop residues on the surface protects it from crusting and keeps it moist. "
        "Rip the planting lines rather than ploughing the whole field, and plant when the soil is moist but "
        "not sticky. Try it first on a small part of your field and compare the results.",
        # Sugar beans in the highlands (Thaba-Tseka)
        "In the highlands, frost and a short season are the main risks for sugar beans. Plant after the "
        "danger of frost has passed, use early-maturing varieties, and plant on contours or ridges to "
        "keep water and soil in place. Rotating beans with maize or potatoes also helps. Your extension "
        "officer can advise you on the best planting window in Thaba-Tseka.",
        # Groundnuts instead of maize (Western Province, Zambia)
        "Groundnuts can be a good choice on the sandy soils of Western Province, and short-season "
        "varieties cope with dry spells better than maize. SARCOF-33 expects below-normal rainfall over "
        "much of southern and western Zambia in 2026/27. Consider planting part of your land with "
        "groundnuts and part with maize or sorghum, so you do not depend on one crop. Use certified seed "
        "and plant early.",
        # Solar-powered drip irrigation (Lubombo)
        "Solar-powered drip irrigation lets you water your garden without paying for fuel or electricity, "
        "and drip lines put water straight at the roots, so you use much less water. This makes your "
        "garden more reliable in dry seasons. Before you buy, check your water source and how much area "
        "you want to irrigate. Ask your extension officer or local suppliers about systems for small farms.",
        # Prepare for hotter summers (Zambezi)
        "Hotter summers are expected to continue, and SARCOF-33 forecasts above-normal temperatures over "
        "most of the region for October 2026 to January 2027. To prepare: plant trees for shade and wind "
        "breaks, use mulch to keep soil cool and moist, choose heat-tolerant and early-maturing varieties, "
        "harvest rainwater, and provide shade and water for your animals. Small changes each year add up.",
        # Mixing crops so some survive (Inhambane)
        "Mixing crops with different needs spreads your risk. A good mix includes a cereal such as maize "
        "or sorghum, a legume such as cowpea or groundnut, and a root crop such as cassava or sweet potato. "
        "Cassava and sorghum cope with drought, while cowpeas mature quickly. In Inhambane, where sandy "
        "soils dry out fast, drought-tolerant crops should make up a large part of your mix.",
    ],
    "Crop pests and diseases": [
        # Fall armyworm on young maize (Central Province, Zambia)
        "Scout your field twice a week and look for small holes, sawdust-like frass and caterpillars in "
        "the funnel of young plants. On small plots you can crush caterpillars by hand. Planting early, "
        "intercropping with legumes and keeping natural enemies like ants and birds also help. If damage "
        "is heavy, ask your extension officer which registered product to use and follow the label exactly.",
        # Stalk borer in maize stems (Limpopo)
        "Stalk borers are hard to control once they are inside the stems. For this season, pull out and "
        "destroy badly affected plants. For next season, destroy or plough in crop residues after harvest, "
        "because the larvae survive in old stalks, and plant all your maize at the same time. If you are "
        "thinking about a pesticide, your extension officer can recommend a safe, registered product and "
        "the correct timing.",
        # Dark spots with rings on tomato leaves (Berea)
        "Spots with rings that appear after rain are often caused by a fungal leaf disease, but your "
        "extension officer should confirm what it is. To slow the spread: remove and destroy affected "
        "leaves, water at the base instead of over the leaves, space plants for good airflow, and stake "
        "them off the ground. Next season, do not plant tomatoes or potatoes in the same place.",
        # Weevils and larger grain borer in stored maize (Kasungu)
        "Dry your maize well before storage, clean the store and remove old grain, and use hermetic "
        "(airtight) bags or containers, which starve the insects of air. Shelled grain in airtight bags "
        "keeps much better than cobs in an open crib. Check your grain every few weeks. If you consider a "
        "storage chemical, ask your extension officer for an approved product and follow the label.",
        # Aphids on cabbages (Manzini)
        "Yes, there are natural ways. Spray the plants with a strong jet of water to knock the aphids off, "
        "remove badly infested leaves, and encourage ladybirds and other natural enemies by avoiding "
        "broad-spectrum sprays. Some farmers use soapy water or plant extracts, but test them on a few "
        "plants first. Too much nitrogen fertiliser makes aphid problems worse.",
        # Prevent maize streak virus (Manica)
        "Maize streak virus is spread by leafhoppers. To prevent it: plant tolerant or resistant varieties, "
        "plant early and all at the same time as your neighbours, and remove grassy weeds around the field "
        "where leafhoppers live. Avoid planting new maize next to older maize. Ask your extension officer "
        "which tolerant varieties are available in Manica.",
        # Red spider mites on tomatoes (Mashonaland East)
        "Red spider mites thrive in hot, dry weather. Water your plants regularly, because stressed plants "
        "suffer more, and spray the underside of the leaves with water to disturb the mites. Remove badly "
        "affected leaves and weeds that host mites. Many sprays kill the natural enemies of mites and make "
        "the problem worse, so ask your extension officer before using any chemical.",
        # Locusts reported nearby (Ngamiland)
        "Report the locusts to your extension officer or the Department of Crop Production right away, "
        "because locust control is coordinated by the government and regional bodies. Do not try to spray "
        "swarms yourself. You can protect small plots by harvesting mature crops early and by making noise "
        "or smoke to discourage swarms from landing. Follow official instructions.",
        # Potatoes rotting in the field (Free State)
        "Rotting in the field is often linked to wet soil, poor drainage or diseases that survive in the "
        "soil and on seed. For next season: use certified disease-free seed potatoes, plant on ridges in "
        "well-drained soil, rotate potatoes with crops such as maize or beans for a few years, and harvest "
        "on time. Ask your extension officer to check what is causing the rot in your field.",
        # Push-pull against stem borers (Mchinji)
        "Push-pull uses two plants. Desmodium is planted between the maize rows and repels (pushes) the "
        "stem borer moths, and Napier or Brachiaria grass is planted around the field to attract (pull) "
        "them away. Desmodium also suppresses striga and adds nitrogen, and the grass is good fodder. "
        "Ask your extension officer where to get desmodium seed and planting material.",
        # Birds eating sorghum (Midlands)
        "Bird damage can be reduced by planting at the same time as your neighbours so the crop does not "
        "ripen alone, guarding the field in the early morning and late afternoon, using scarecrows, "
        "reflective tape or noise makers, and harvesting as soon as the grain is mature. Some sorghum "
        "varieties are less attractive to birds. A farmer group can share the work of guarding fields.",
        # Cassava brown streak (Nampula)
        "Cassava brown streak spreads through infected cuttings and whiteflies. Use clean cuttings from "
        "healthy plants or from certified sources, and do not take cuttings from plants with symptoms. "
        "Remove and destroy affected plants early, and grow tolerant varieties if available. Your "
        "extension officer or IIAM can tell you where to get clean planting material in Nampula.",
        # Termites in maize stalks (Southern Province, Zambia)
        "Termites attack plants that are already stressed by drought. Keeping the soil covered with mulch "
        "and adding manure gives termites other food, and healthy plants resist them better. Remove "
        "dead plant material around the field and harvest promptly. If damage is severe, talk to your "
        "extension officer before using any chemical.",
        # Cutworms on seedlings (Maseru)
        "Cutworms hide in the soil during the day and cut seedlings at night. Plough or dig the soil a few "
        "weeks before planting to expose them to birds, keep the field free of weeds, and check around "
        "damaged plants in the morning to find and remove them. Collars made from cardboard or tins "
        "around transplanted seedlings also help.",
        # Beans again where they had rust (Mpumalanga)
        "It is better not to. Rust survives on old bean plant material, so planting beans in the same "
        "place increases the risk. Rotate with maize or another non-legume for at least one season, "
        "destroy old bean residues, and choose rust-tolerant varieties. Ask your extension officer which "
        "varieties do well in Mpumalanga.",
        # What is integrated pest management (Kavango East)
        "Integrated pest management (IPM) means using several methods together to keep pests low, and "
        "using chemicals only when needed. It includes healthy soil and seed, crop rotation, planting at "
        "the right time, checking your field often, protecting natural enemies, and removing affected "
        "plants. If a chemical is needed, your extension officer can recommend a safe one.",
        # Bollworms on cotton (Midlands)
        "Check your cotton regularly for eggs and young bollworms, especially during flowering. Removing "
        "damaged squares, planting on time, and destroying cotton stalks after harvest reduce the next "
        "generation. Many cotton companies and extension services set spray thresholds and approved "
        "products, so ask them before spraying.",
        # Rats in groundnut storage (Dedza)
        "Keep your store clean and free of spilled grain, raise it off the ground, and close gaps where "
        "rats can enter. Metal or rat-proof containers protect groundnuts well. Clear grass and rubbish "
        "around the store, and use traps. Poisons are dangerous for children and animals, so ask your "
        "extension officer before using any.",
        # Banana wilting with yellow leaves (Zambezia)
        "Wilting with yellow leaves can have several causes, including serious diseases, so ask your "
        "extension officer to check it. While you wait: do not move suckers or plant material from the "
        "affected plants, clean tools between plants, and keep animals out of the area. If an officer "
        "confirms a disease, they will advise you on removing the affected plants safely.",
        # Tuta absoluta on tomatoes (North West)
        "Tuta absoluta is a serious tomato pest. Remove and destroy affected leaves and fruit, use "
        "pheromone traps to monitor and catch the moths, control weeds in the nightshade family, and "
        "leave a break between tomato crops. Use healthy seedlings. Tuta quickly becomes resistant to "
        "some chemicals, so ask your extension officer for advice before spraying.",
        # Remove maize plants with stalk rot (Hhohho)
        "Yes, removing badly affected plants helps reduce the source of disease. Do not leave them in the "
        "field. After harvest, destroy or bury the residues, rotate maize with legumes, and avoid very "
        "high plant densities and drought stress, which make stalk rot worse. Your extension officer can "
        "confirm the problem.",
        # Late blight in potatoes in a wet season (Butha-Buthe)
        "Late blight spreads fast in cool, wet weather. Use certified seed, plant on ridges, keep good "
        "spacing for airflow, and remove volunteer potatoes and infected plants. Check your crop often "
        "after rain. If you plan to use a fungicide, ask your extension officer which product to use and "
        "when, and follow the label.",
        # Striga in sorghum (Central District, Botswana)
        "Striga is a parasitic weed that grows on the roots of sorghum and maize. Pull it out before it "
        "flowers to stop it producing seed, add manure or compost to improve the soil, and rotate sorghum "
        "with legumes such as cowpeas, which reduce striga. Resistant sorghum varieties are also available "
        "in some areas.",
        # Pest-resistant cowpea varieties (Eastern Province, Zambia)
        "Yes, improved cowpea varieties with some resistance to pests and diseases are being bred in the "
        "region. Ask your extension officer, ZARI or a seed company about varieties for Eastern Province. "
        "Combining a good variety with early planting and intercropping also reduces pest damage.",
        # Fruit flies in mangoes (Inhambane)
        "Collect and destroy fallen fruit every few days, because fruit flies breed in it. You can make "
        "simple traps from plastic bottles with small holes, baited with a sweet or protein lure. Harvest "
        "fruit when it is mature but before it is overripe. Working with neighbours to clean up all "
        "orchards in the area gives the best results.",
    ],
    "Crop production and planting decisions": [
        # Best time to plant maize in the Free State
        "In the Free State, maize is usually planted between late October and mid-December, once the soil "
        "has enough moisture. Eastern areas tend to plant earlier and western areas later. SARCOF-33 "
        "expects below-normal rainfall for 2026/27, so wait for good soil moisture rather than a fixed "
        "date, and consider early-maturing varieties.",
        # Spacing for sorghum (Kweneng)
        "Sorghum is usually planted in rows with wider spacing in dry areas so that each plant has enough "
        "water. In low-rainfall areas like Kweneng, a lower plant density is safer. Thin the seedlings "
        "after emergence to leave the strongest plants. Ask your extension officer for the spacing "
        "recommended for your variety and rainfall.",
        # Groundnut seeds per station (Mchinji)
        "Many farmers in Malawi now plant groundnuts with one seed per station on closely spaced ridges, "
        "which uses seed well and gives good yields. Others plant two seeds per station with wider "
        "spacing. Use good-quality shelled seed and plant when the soil is moist. Your extension officer "
        "can show you the current recommendation for your area.",
        # Hybrid or open-pollinated maize seed (Mashonaland West)
        "Hybrid seed usually gives higher yields when rainfall and fertiliser are good, but you must buy "
        "new seed every season. Open-pollinated varieties (OPVs) yield a little less but you can save "
        "seed for a few seasons, which lowers costs. In a dry year like the one forecast for 2026/27, "
        "early-maturing varieties of either type are safer.",
        # Is soil moist enough to plant (Maseru)
        "Dig a small hole about a hand deep after rain. If the soil at the bottom is moist and holds "
        "together when you squeeze it, there is usually enough moisture to plant. Many farmers wait for "
        "a good soaking rain or two before planting. Planting into dry soil after a light shower risks "
        "losing the seed if no more rain comes.",
        # Bean variety for the Highveld (Mpumalanga)
        "Several improved dry bean varieties do well on the Highveld. The best one depends on your market "
        "(sugar beans, red speckled or small white beans), your altitude and your rainfall. Ask your "
        "extension officer or a local seed supplier about varieties tested in Mpumalanga, and use "
        "certified seed.",
        # When to top-dress maize (Central Province, Zambia)
        "Top-dressing nitrogen fertiliser is usually applied when maize is knee-high, about four to six "
        "weeks after planting, and when the soil is moist. Apply it a short distance from the plant and "
        "cover it with soil. Do not top-dress when the soil is very dry. Your extension officer can advise "
        "on the right rate for your soil.",
        # Sweet potato vine establishment (Gaza)
        "Use healthy vine cuttings from the top part of the vine, with several nodes. Plant them in moist "
        "soil on ridges or mounds, with most of the nodes buried. Plant soon after cutting, or keep vines "
        "in a cool, shady place for a day or two. Water them if there is no rain in the first week.",
        # When to harvest sunflower (North West)
        "Sunflower is ready when the back of the head turns from green to yellow-brown and the bracts "
        "become brown. Seeds should be hard. Many farmers wait until the heads dry further for easier "
        "threshing, but leaving it too long increases bird damage and losses. Harvest in dry weather.",
        # Second crop of beans after maize (Manzini)
        "It is possible if you have enough time before the cold weather and enough water. Beans are a "
        "short-season crop, but they are sensitive to frost and drought. Check your local season and use "
        "an early-maturing variety. A legume after maize also improves the soil for the next maize crop.",
        # Planting depth for pearl millet in sandy soil (Ohangwena)
        "Pearl millet seed is small, so plant it shallow, at about the depth of your first finger joint. "
        "In sandy soil you can plant a little deeper to reach moist soil, but not so deep that the "
        "seedlings cannot emerge. Plant soon after a good rain.",
        # Cabbage varieties for winter (Leribe)
        "Many cabbage varieties grow well in the cool winter of the Lesotho lowlands, and some are bred "
        "for cold tolerance. Ask local seed suppliers or your extension officer which winter varieties "
        "are popular in Leribe. Protect young plants from frost, and water regularly, because winters are "
        "dry.",
        # Pumpkins with maize or separately (Manicaland)
        "Many farmers plant pumpkins between their maize, and it works well. Pumpkins cover the soil, "
        "reducing weeds and keeping moisture in, and give extra food. Do not plant them too densely, "
        "because they compete for water. In a dry season, a few pumpkin plants on the field edges or "
        "in planting basins may be better.",
        # Strong tomato seedlings in a nursery (Blantyre)
        "Use clean, fine soil mixed with compost in raised beds or trays, and sow seeds in rows. Water "
        "gently every day, give partial shade in the first weeks, and thin crowded seedlings. A week or "
        "two before transplanting, reduce shade and watering to harden them off. Transplant seedlings "
        "with four to six true leaves in the late afternoon.",
        # Cotton or soya beans (Eastern Province, Zambia)
        "Consider the price you expect, who will buy your crop, your costs, and how much labour you "
        "have. Cotton is often grown under contracts that supply inputs. Soya beans have a strong local "
        "market and improve the soil for the next maize crop. In a drier season, also think about which "
        "crop does better with your rainfall.",
        # Increase yield of cowpeas (Tete)
        "Use an improved variety, plant on time with the first good rains, keep good spacing, and weed "
        "early. Cowpeas fix their own nitrogen but benefit from manure or phosphorus. Scout for pests "
        "during flowering and pod setting, and harvest pods as soon as they dry.",
        # When to transplant onion seedlings (Western Cape)
        "In the Western Cape, onions are usually sown in autumn and transplanted in winter, when the "
        "seedlings are about pencil thickness. The exact timing depends on whether your variety is a "
        "short-day or intermediate-day type. Ask your seed supplier or extension officer for the best "
        "date for your variety.",
        # Planting potatoes for many tubers (Mokhotlong)
        "Use certified seed potatoes of medium size with several sprouts. Plant them in well-prepared, "
        "loose soil, and earth up (heap soil around the stems) as the plants grow, so more tubers can "
        "form. Keep the soil moist, especially during flowering. In Mokhotlong, plant after the danger of "
        "frost has passed.",
        # Germination test (North-East District)
        "Yes. A simple test saves you seed and replanting costs. Count 100 seeds, place them on a damp "
        "cloth or paper, roll it up and keep it moist and warm. After about a week, count how many have "
        "sprouted. If fewer than about eight in ten sprout, plant more seed or find better seed.",
        # Storing own seed (Masvingo)
        "Choose seed from the healthiest plants. Dry it well, clean it, and store it in airtight "
        "containers in a cool, dry place away from rats. Label each container with the crop, variety "
        "and date. Remember that seed from hybrid maize does not grow true, so save seed from "
        "open-pollinated varieties.",
        # Planting cassava cuttings (Nkhata Bay)
        "Use cuttings from mature, healthy plants. Cut stems into pieces with several nodes and plant "
        "them at an angle or horizontally in moist soil on ridges or mounds, with most of the cutting "
        "covered. Plant at the start of the rains, and use disease-free planting material.",
        # How many times to weed maize (Copperbelt)
        "Most farmers weed maize two or three times: first about two to three weeks after emergence, and "
        "again before top-dressing. The first weeks are the most important, because early weeds reduce "
        "yield the most. After the maize canopy closes, weeds are less of a problem.",
        # Crops to plant if the rains start in December (Limpopo)
        "If the rains start late, choose short-season crops: early-maturing maize, sorghum, cowpeas, "
        "sugar beans, groundnuts, and vegetables such as pumpkins. SARCOF-33 expects below-normal "
        "rainfall over most of South Africa for 2026/27, so late planting carries extra risk. Plant a "
        "mix of crops and keep some seed back in case you need to replant.",
        # Growing butternut for the market (Shiselweni)
        "Butternut grows well in warm weather on well-drained soil with plenty of compost. Plant seeds "
        "on mounds or rows, water regularly at the base, and control pests early. Before planting, talk "
        "to buyers at local markets about the size and quantity they want, and stagger planting so that "
        "you have produce over a longer period.",
        # When to plant wheat in the lowlands (Mafeteng)
        "In the Lesotho lowlands, winter wheat is usually sown in autumn so that it grows through winter "
        "and is harvested in early summer. The best date depends on rainfall and soil moisture. Ask the "
        "Department of Field Services or your extension officer for this year's recommended planting window.",
    ],
    "Cyclones and extreme weather": [
        # Cyclone forecast: protect crops and stored grain (Sofala)
        "Follow warnings from INAM and the INGD (Mozambique's disaster management institute). Harvest "
        "any mature crops before the cyclone. Move stored grain to the safest, highest building, keep it "
        "in sealed bags or containers, and raise it off the floor. Tie down roofs and remove loose "
        "objects. Your family's safety comes first: follow evacuation instructions.",
        # Secure chicken house before strong winds (Atsinanana)
        "Tie the roof down with wire or rope and weigh it down, repair weak walls and posts, and close "
        "open sides with strong mesh or boards while keeping some airflow. If the house is weak, move "
        "the chickens into a safer building for the storm. Store feed and water in a dry place.",
        # Maize after hail damaged the leaves (Free State)
        "Maize can often recover if the growing point is not damaged, especially when hail hits young "
        "plants. Wait about a week and check whether new leaves are growing from the centre. If many "
        "plants are dead, you may need to replant. Contact your insurer if the crop is insured, and your "
        "extension officer for advice.",
        # Livestock in thunderstorms with lightning (Qacha's Nek)
        "Lightning often strikes animals sheltering under single trees or near wire fences. During storms, "
        "try to keep animals in a low area away from lone trees, fences and high ridges. Do not put "
        "yourself in danger to move them. A kraal away from tall trees is safer.",
        # Bananas flattened by cyclone winds (Zambezia)
        "Banana plants that are snapped will not produce fruit, but the plant can regrow from suckers. "
        "Cut down broken stems, keep the strongest suckers, and add mulch and manure to help them grow. "
        "Bunches that are nearly mature can sometimes still be harvested. Props can protect plants in "
        "future storms.",
        # Preparing for the cyclone season (Boeny)
        "Before the cyclone season, repair and strengthen roofs, grain stores and animal shelters, clear "
        "drains, and plan where your family and animals will go if a cyclone comes. Store seed and food "
        "in a safe, raised place. Listen to warnings from the meteorological service and local "
        "authorities on the radio.",
        # Vegetables in extreme heat (South-East District)
        "Water early in the morning or late in the afternoon, use mulch to keep the soil cool, and give "
        "shade with shade nets, grass or branches during the hottest part of the day. SARCOF-33 expects "
        "above-normal temperatures for October 2026 to January 2027. Heat-tolerant varieties and planting "
        "times that avoid the hottest weeks also help.",
        # Frost-damaged potatoes (Mokhotlong)
        "Wait a few days to see how much damage there is. If only the leaves are burnt, potatoes can often "
        "regrow from the stems and still form tubers. Do not remove damaged leaves straight away. Keep the "
        "soil moist. In the future, plant after the frost risk has passed or cover the plants on cold nights.",
        # Protect seedlings from early frost (Mpumalanga)
        "Cover seedlings at night with cloth, plastic, grass or frost cloth, and remove the cover in the "
        "morning. Water the soil in the afternoon before a frosty night, because moist soil holds heat "
        "better. Plant in slightly raised areas, since cold air settles in low spots. Follow frost "
        "warnings from the South African Weather Service.",
        # Wet grain after roof blew off (Nsanje)
        "Dry the wet grain as soon as possible. Spread it thinly in the sun on a clean surface, turning it "
        "often, and bring it inside at night. Separate grain that is mouldy or smells bad, and do not eat "
        "it or feed it to animals. Repair the store before you put the grain back.",
        # Harvest maize early before a tropical storm (Inhambane)
        "If your maize is mature, harvesting before the storm can save it from wind and flood damage. "
        "Store it in the safest, driest place. If the maize is not yet mature, harvesting early will not "
        "help. Follow warnings from INAM and local authorities.",
        # Strengthen tunnel greenhouse against hail and wind (Hhohho)
        "Anchor the frame deep in the ground, add bracing between the hoops, and tighten the plastic or "
        "net so it does not flap. Hail nets over the tunnel give extra protection. Check and repair the "
        "structure before the storm season. Doors should close firmly in strong winds.",
        # Protect fruit trees from hail (Western Cape)
        "Hail nets are the most effective protection for fruit trees, but they are costly. Smaller farmers "
        "can protect high-value trees first. Some farmers in the Western Cape also use crop insurance. "
        "After hail, remove badly damaged fruit to reduce disease.",
        # Goats in a cold snap with snow (Thaba-Tseka)
        "Keep goats in a dry shelter out of the wind, with dry bedding. Give extra feed such as hay, "
        "because animals need more energy in the cold. Make sure they have water that is not frozen. "
        "Pregnant goats and kids need the most protection.",
        # Clean up and replant after storm-knocked trees (KwaZulu-Natal)
        "First check for safety: avoid fallen power lines and unstable trees. Cut and remove fallen trees "
        "in a planned way, and use the wood for fencing or firewood. Check the soil for damage and "
        "erosion before replanting. You can use this chance to plant windbreaks.",
        # Cyclone early warnings reaching farmers (Cabo Delgado)
        "Early warnings can reach villages through community radio, SMS, local leaders, churches and "
        "mosques, and local disaster risk committees. INGD works with communities to set up early "
        "warning systems. Ask your local authority or extension officer how your village can join.",
        # Extreme heat and chickens (Matabeleland North)
        "Give chickens cool, clean water all day and add more drinkers. Provide shade and good airflow in "
        "the house, and avoid overcrowding. Feed them in the cooler early morning and evening. A wet sack "
        "over openings can help cool the air.",
        # Sugarcane after a cyclone (Maputo)
        "Sugarcane is quite tough. Lodged cane often keeps growing, though yield and sugar content may "
        "fall. Drain any standing water, check for broken stalks, and talk to your mill or extension "
        "officer about whether to harvest early or let the cane recover.",
        # Protect beehives from wind and storms (Northern Province, Zambia)
        "Tie hives firmly to their stands or trees, and put a stone or weight on the lid. Place hives in "
        "a sheltered spot, away from places where water collects. Check them after storms and repair any "
        "damage quickly.",
        # Hail-damaged tomatoes (Mashonaland Central)
        "Tomato plants often recover if the main stems are not broken. Remove broken branches and "
        "damaged fruit, which can rot and spread disease. Give the plants water and a little fertiliser "
        "to help them regrow. Watch for diseases entering through the wounds, and ask your extension "
        "officer if you see spreading spots.",
        # Planting around the cyclone season (Chikwawa)
        "The cyclone season in southern Malawi is usually from about December to March. Plant early so "
        "that crops are well established before the peak of the season, use flood-tolerant crops in "
        "low-lying areas, and avoid planting on river banks. Follow warnings from DCCMS.",
        # Crops that recover best after storm damage (Analanjirofo)
        "Root and tuber crops such as cassava and sweet potato usually recover best, because the part you "
        "eat is underground. Bananas can regrow from suckers. Grain crops that are flattened near harvest "
        "are harder to save. Growing a mix of crops spreads your risk.",
        # Protect grain stores from roof damage (Atsimo-Andrefana)
        "Tie the roof down firmly with wire or rope to the walls, and weigh it with heavy objects. Use "
        "strong, well-fixed roofing material. Keep grain in sealed bags raised off the floor, so it stays "
        "dry if water gets in.",
        # Dust storm covered young crops (Hardap)
        "Light sand on the leaves usually washes off with the next rain or gentle watering. If seedlings "
        "are buried, gently uncover them. If many are dead, you may need to replant. Windbreaks of trees "
        "or shrubs, and keeping crop residues on the soil, reduce future dust damage.",
        # Animals in a very hot summer (Kgalagadi)
        "Make sure animals always have clean water and shade. Move them to graze in the cooler mornings "
        "and evenings. SARCOF-33 expects above-normal temperatures for October 2026 to January 2027, so "
        "plan water points, fodder and shade now.",
    ],
    "Drought and water scarcity": [
        # Save water for a vegetable garden in a dry season (Central District, Botswana)
        "Use mulch to cover the soil and keep moisture in, water early in the morning or late in the "
        "afternoon, and water at the roots instead of over the leaves. Drip lines or buckets with small "
        "holes save a lot of water. SARCOF-33 expects below-normal rainfall over Botswana in 2026/27, so "
        "plan for less water and focus on high-value crops.",
        # Harvest rainwater from the roof (Ohangwena)
        "Fit gutters along your roof and lead them into a covered tank or drum. Clean the roof and "
        "gutters before the rains. Let the first rain wash the roof before collecting. A covered tank "
        "keeps the water clean and stops mosquitoes. Use the stored water carefully in the dry months.",
        # Borehole drying up: share water (Matabeleland South)
        "Hold a community meeting to agree on rules: drinking water for people first, then livestock, "
        "then gardens. Set times for each household, fix leaks and repair troughs. Report the borehole "
        "to the local district office or water authority, which may be able to deepen or repair it.",
        # Wilting maize in a long dry spell (North West)
        "Maize can still recover if the dry spell ends before or soon after flowering. Wilting in the "
        "afternoon that recovers at night is less serious. If the dry spell continues through tasselling "
        "and silking, yield will fall sharply. Weed the field to reduce competition for water.",
        # Thin cattle on dried grazing (Southern Province, Zambia)
        "Prioritise your best animals, such as breeding cows, and consider selling some animals early "
        "while they still have value. Feed crop residues, stored hay or fodder, and give licks to help "
        "animals use poor grazing. Make sure they have water. Your veterinary or livestock officer can "
        "advise you on feeding.",
        # Crops that need the least water (Mohale's Hoek)
        "Sorghum, pearl millet, cowpeas and some beans need less water than maize. Root crops such as "
        "sweet potato also cope well. Choose early-maturing varieties. SARCOF-33 expects below-normal "
        "rainfall over Lesotho for most of 2026/27.",
        # How often to water tomatoes when water is scarce (Lubombo)
        "Water deeply but less often, rather than a little every day, so that roots grow deeper. Check "
        "the soil with your finger: water when it is dry a few centimetres down. Mulch keeps moisture in. "
        "Tomatoes need steady water most during flowering and fruit growth.",
        # Is drip irrigation worth it (Gaza)
        "Yes, drip irrigation is often worth it on a small farm with little water, because it puts water "
        "right at the roots and wastes less. Simple, low-cost drip kits are available. Check that your "
        "water is clean enough, as dirty water blocks the drippers.",
        # Store fodder for goats in drought (Kgalagadi)
        "Collect and store crop residues, cut grass and tree pods, and keep them dry and off the ground. "
        "Plant drought-tolerant fodder shrubs. Store enough to last until the next rains, and consider "
        "selling some goats early if you cannot feed them all.",
        # Village dam almost empty (Eastern Cape)
        "Agree as a community on how to share the remaining water, with drinking water first. Fix leaks, "
        "reduce the number of animals if possible, and report to the local municipality and the "
        "Department of Agriculture, which may provide water or drought support.",
        # Reuse grey water safely (Khomas)
        "Grey water from washing can be used on fruit trees and ornamental plants. Use mild soaps, pour "
        "it on the soil rather than on leaves, and do not use it on vegetables you eat raw. Do not use "
        "water from toilets. Change where you pour it to avoid salt build-up.",
        # Dry spell in January (Balaka)
        "Mulch your fields, weed well, and use tied ridges or basins to catch any rain that falls. "
        "Early-maturing varieties planted with the first rains are more likely to escape a January dry "
        "spell. SARCOF-33 expects below-normal rainfall for southern Malawi this season, so plan for "
        "dry spells.",
        # Sell cattle before the drought worsens (Masvingo)
        "Selling some animals early, while they are in good condition and prices are still fair, is "
        "often wise in a drought. Keep your best breeding animals and those you can feed. SARCOF-33 "
        "expects below-normal rainfall over much of Zimbabwe for 2026/27. Talk to your livestock officer.",
        # Dig a small farm pond (Southern Province, Zambia)
        "Choose a low spot where runoff collects and the soil holds water, such as clay soil. Dig the "
        "pond with sloping sides, and put the soil on the downhill side as a bank. Plant grass on the "
        "banks to stop erosion. Fence it to keep children and animals safe. Your extension officer can "
        "help with the design.",
        # Fertiliser on drought-stressed sorghum (Southern District, Botswana)
        "Fertiliser helps only when there is enough moisture in the soil for the plants to use it. If "
        "the soil is very dry, wait until after rain. Applying it to very dry soil can waste money and "
        "may harm the crop.",
        # Drought relief for small farmers (Northern Cape)
        "When a drought disaster is declared, the government may offer support such as fodder, water or "
        "funds. Contact the Northern Cape Department of Agriculture, your local municipality, or farmer "
        "organisations to register and find out what is available.",
        # Fruit trees alive in drought (Berea)
        "Water deeply around the root zone once in a while instead of often, and use a thick layer of "
        "mulch. Remove weeds and grass around the trees. Some farmers bury a bottle or pipe near the roots "
        "to water directly. Reduce fruit load on young trees to save their strength.",
        # Shared irrigation scheme when river is low (Chikwawa)
        "Agree on a water rotation schedule with all members, repair canals to reduce losses, and plant "
        "crops that need less water. The scheme committee should share information openly. The district "
        "irrigation officer can help with planning.",
        # Prepare field during long drought for next rains (Tete)
        "Use the dry time to dig planting basins or tied ridges, collect manure and compost, repair "
        "contour bunds, and keep crop residues on the soil. Get seed ready, so you can plant quickly when "
        "the rains come.",
        # Water for chickens in drought (Shiselweni)
        "Give chickens clean water every day, even if in smaller amounts. Use covered drinkers to reduce "
        "waste and evaporation, place them in the shade, and collect rainwater whenever possible.",
        # Plant anything if rains are below normal (Matabeleland North)
        "Yes. Choose drought-tolerant, early-maturing crops such as sorghum, pearl millet and cowpeas. "
        "Use water-saving methods such as basins and mulch, and plant only part of your land if seed is "
        "limited. SARCOF-33 expects below-normal rainfall over Zimbabwe for 2026/27.",
        # Knowing when crops need water (Omusati)
        "Check the soil a few centimetres below the surface with your finger or a stick. If it is dry, "
        "the crop needs water. Wilting in the morning is a sign of serious water stress. Look at the "
        "plants every day during dry spells.",
        # Cow water in hot weather (Ghanzi)
        "A grown cow can drink 40 to 80 litres a day in hot, dry weather, and lactating cows need even "
        "more. Make sure water is always available, clean and in the shade.",
        # Pig feed when maize is scarce (Lusaka Province)
        "Pigs can eat many alternatives, such as sweet potato vines and roots, cassava, vegetable waste, "
        "brewers' grains and crop by-products. A balanced diet is important, especially for young pigs. "
        "Your livestock officer can help you design a feed mix.",
        # Reduce evaporation from water tank (Limpopo)
        "Cover the tank with a tight lid or shade cloth, place it in the shade, and fix leaks. A covered "
        "tank also keeps the water cleaner.",
    ],
}
