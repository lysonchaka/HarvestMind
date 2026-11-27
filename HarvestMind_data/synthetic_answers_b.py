"""Synthetic reference answers, part B (last five categories).

Same rules as synthetic_answers_a.py: AI-assisted drafts, not reviewed by extension officers,
no doses or diagnoses, and the order of each list follows build_harvestmind_data.QUESTIONS.
"""

ANSWERS_B = {
    "Floods and excessive rainfall": [
        # Waterlogged maize field (Zambezia)
        "Open small drains to let water flow out of the field as soon as possible. Maize can survive a "
        "few days of waterlogging, but longer periods damage the roots and turn the leaves yellow. Once "
        "the soil dries, a top-dressing of nitrogen can help the plants recover. If many plants die, "
        "consider replanting with a short-season crop.",
        # River flooded vegetable garden: replant straight away (Nsanje)
        "Wait until the soil has drained and is no longer soggy, otherwise seeds and seedlings may rot. "
        "Clear away mud and debris, and add compost to improve the soil. Do not eat vegetables that were "
        "covered by flood water, as they may be contaminated. Raised beds help in future floods.",
        # Keep stored grain dry in heavy rains (Manicaland)
        "Store grain in a building with a sound roof, raised off the floor on pallets or stones, and away "
        "from walls. Hermetic bags protect grain from damp. Check your store after each heavy rain and "
        "dry any grain that gets wet straight away.",
        # Drain water after a flood (KwaZulu-Natal)
        "Dig shallow drains along the lowest parts of the field to lead water away to a safe outlet. "
        "Avoid working or driving on wet soil, because this compacts it. In the longer term, ridges, "
        "raised beds and contour drains reduce waterlogging.",
        # Rice flooded too long (Alaotra-Mangoro)
        "Rice tolerates standing water, but it can die if it is completely covered for more than about "
        "a week. Drain the field as soon as possible. If plants are dead, replant with seedlings from a "
        "nursery if the season allows. Some rice varieties tolerate flooding better; ask your extension "
        "officer about them.",
        # Crops after flood water goes down (Gaza)
        "After a flood, the soil is often moist and fertile, which suits fast-growing crops such as "
        "beans, cowpeas, maize, sweet potato and vegetables. Plant when the soil can be worked. Check "
        "with your extension officer whether seed support is available after the floods.",
        # Livestock diseases spread by flood water (Hhohho)
        "Keep animals away from stagnant flood water, give them clean drinking water, and move them to "
        "higher, dry ground. Clean and dry their shelters. Watch for signs of illness, such as lameness, "
        "diarrhoea or fever, and call your veterinary officer if you notice them.",
        # Fertiliser washed away by heavy rain (Copperbelt)
        "Some nitrogen fertiliser may have been lost. If your maize is pale yellow and growing slowly, a "
        "second top-dressing may help, once the soil is no longer waterlogged. Splitting fertiliser into "
        "two smaller applications reduces losses in future.",
        # Raised beds in a wet season (Mulanje)
        "Raised beds lift the roots above waterlogged soil, so they do not rot. Water drains quickly and "
        "the soil warms up faster. Make beds about a metre wide, with paths between them for drainage.",
        # Reduce losses on a flood plain (Sofala)
        "Plant early so crops are harvested before the main flood season, use flood-tolerant crops such "
        "as rice and sweet potato in low areas, and keep seed and food stores on higher ground. Join the "
        "community early warning system run with INGD.",
        # Dry maize that got wet in a flood (Mashonaland Central)
        "Dry the maize as soon as possible in the sun on a clean surface, spreading it thinly and turning "
        "it often. Throw away mouldy or bad-smelling grain, and do not feed it to people or animals, as "
        "mould can be poisonous.",
        # Flood water for irrigating vegetables (Eastern Cape)
        "No, flood water is often contaminated with sewage, chemicals and waste. Do not use it on "
        "vegetables, especially those eaten raw. Use clean water from a tap, borehole or rainwater tank.",
        # Potatoes rotting in wet soil (Leribe)
        "Harvest any healthy potatoes as soon as the soil allows, and do not store rotting tubers with "
        "healthy ones. For the next season, plant on ridges in well-drained soil and rotate potatoes with "
        "other crops. If rot continues, ask your extension officer to check for disease.",
        # Above-normal rainfall in northern Malawi: prepare for floods (Karonga)
        "SARCOF-33 gives increased chances of above-normal rainfall over northern Malawi for November "
        "2026 to January 2027. Prepare by planting on ridges, clearing drains and waterways, storing "
        "grain on higher ground, and agreeing with your community where to go if a flood comes. Follow "
        "DCCMS warnings.",
        # Beehives in too much rain (Luapula)
        "Raise hives off the ground and tilt them slightly so that water runs off. Check that the lids "
        "close well. Bees may need some extra feed if they cannot forage for a long time. Avoid opening "
        "hives in the rain.",
        # Cannot weed because of heavy rain (Northern Province, Zambia)
        "Weed as soon as there is a break in the rain and the soil is not too wet to walk on. Focus on "
        "weeds close to the crop. Mulch can suppress weeds. Do not hoe when the soil is soggy, as this "
        "damages soil structure.",
        # Chicken house floods (Maputo)
        "Raise the floor of the chicken house above flood level, or build it on higher ground. Dig drains "
        "around it. During floods, move chickens to a safe, dry place, keep their bedding dry and give "
        "clean water.",
        # Tomato flowers dropping in too much rain (Manzini)
        "Flower drop in very wet, cloudy weather is common. Improve drainage, stake the plants, and remove "
        "diseased leaves. Avoid too much nitrogen fertiliser. Flowering usually recovers when the weather "
        "improves.",
        # Warnings before the river floods (Chikwawa)
        "Community-based flood early warning systems, with river gauges and volunteers, work well in "
        "parts of Malawi. Ask your district council or the Department of Disaster Management Affairs how "
        "to set one up in your village.",
        # Cassava under water for a week (Nampula)
        "Cassava roots can rot after long flooding. Dig up a few plants to check: firm white roots are "
        "fine, but soft, smelly or discoloured roots should not be eaten. Harvest good roots as soon as "
        "possible.",
        # Livestock safe when river is rising (Mashonaland Central)
        "Move animals to higher ground early, before the water rises, and do not try to cross flooded "
        "rivers with animals. Follow warnings from the Meteorological Services Department and local "
        "authorities.",
        # Plant on ridges for a wet summer (Rumphi)
        "Yes, ridges help drain excess water away from the roots in a wet season. SARCOF-33 expects "
        "above-normal rainfall over northern Malawi in late 2026 and early 2027. Make sure ridges follow "
        "the contour on sloping land to avoid erosion.",
        # Clean animal shelter after flood (Limpopo)
        "Remove mud and wet bedding, scrub the floors and walls, and let the shelter dry in the sun "
        "before putting animals back. Your veterinary officer can advise you on a suitable disinfectant.",
        # Restore soil nutrients after flooding (Tete)
        "Floods can wash away topsoil and nutrients, but sometimes they also deposit fertile silt. Add "
        "compost or manure, plant legumes to restore nitrogen, and consider a soil test.",
        # Vanilla flowers rotting in continuous rain (Atsinanana)
        "Improve air movement by pruning the support trees and vines, remove rotting flowers and beans, "
        "and keep the area clean. Ask your extension officer for advice on managing fungal problems in "
        "vanilla.",
    ],
    "Livestock management": [
        # Improve cattle condition before winter (Eastern Cape)
        "Plan your winter feed now: make hay or store crop residues, and give a protein or mineral lick "
        "when the grazing turns dry. Control ticks and worms with your veterinary officer's advice, and "
        "sell animals you cannot feed through winter.",
        # How often to check goats for worms (Quthing)
        "Check your goats regularly, especially during and after the rainy season. Look for pale inner "
        "eyelids, weight loss, diarrhoea or swelling under the jaw. The FAMACHA eye-colour method helps "
        "you treat only the animals that need it. Your veterinary officer can advise on treatment.",
        # Feed for more milk (Mashonaland East)
        "Milk production depends on good-quality forage, enough water and a balanced supplement. Feed "
        "good grass, legumes such as lucerne, and a dairy concentrate if possible. Give fresh, clean "
        "water at all times. A livestock officer can help you plan a ration.",
        # Chicken house for 50 layers (Lilongwe)
        "Build the house on raised, well-drained ground, facing east-west to reduce sun. Provide good "
        "ventilation, a strong roof, wire mesh to keep out predators, and enough space for laying nests, "
        "perches, feeders and drinkers. Keep the floor dry with bedding.",
        # Heifer ready to be mated (Central District, Botswana)
        "A heifer is usually ready when she has reached about two thirds of her adult weight, rather than "
        "a fixed age. Good feeding helps her reach this weight sooner. Watch for signs of heat, such as "
        "restlessness and mounting other cows.",
        # Weaning piglets (Lusaka Province)
        "Piglets are usually weaned at around four to eight weeks. Introduce creep feed before weaning, "
        "keep the piglets in a clean, warm pen, and change their feed gradually to reduce stress.",
        # Hay or silage for the dry season (Manzini)
        "Cut grass or fodder crops when they are at the flowering stage, when nutritional value is high. "
        "For hay, dry it in the sun and store it under cover. For silage, chop it, pack it tightly in a "
        "pit or bag to remove air, and seal it.",
        # Goats per hectare without damaging the veld (Erongo)
        "The safe number depends on rainfall, the type of vegetation and the season. In dry areas like "
        "Erongo, the veld can carry far fewer animals than in wetter areas. Your agricultural extension "
        "officer can help you work out your carrying capacity.",
        # Tick control on cattle (Midlands)
        "Regular dipping or spraying, checking animals for ticks, and keeping grazing areas clear of long "
        "grass reduce tick numbers. Follow your veterinary officer's advice on products and schedules, "
        "because ticks can become resistant.",
        # Newcastle vaccination timing (Limpopo)
        "Newcastle disease vaccination is usually started when chicks are young and repeated regularly. "
        "Your local state veterinarian or animal health technician can tell you which vaccine to use and "
        "the right schedule for your flock.",
        # Improve sheep wool quality (Mokhotlong)
        "Good wool comes from good nutrition, healthy sheep and careful handling. Keep sheep in good "
        "condition, control parasites with advice from your veterinary officer, shear at the right time, "
        "and keep the wool clean and dry.",
        # Healthy donkeys for ploughing (Kweneng)
        "Give donkeys enough feed and water, rest between work periods, well-fitting harnesses that do "
        "not cause sores, and regular hoof care. Ask your veterinary officer about deworming.",
        # Start keeping rabbits for meat (Zomba)
        "Start with a few healthy does and a buck from a reliable breeder. Build hutches that keep out "
        "rain and predators, and feed rabbits with greens, grass and a balanced ration. Keep records of "
        "breeding.",
        # Records for a cattle herd (North West)
        "Keep records of births, deaths, sales, purchases, treatments, vaccinations and weights. Simple "
        "notebooks work. Records help you see which animals are productive and plan your herd.",
        # Prevent stock theft (Maseru)
        "Brand or mark your animals, keep them in a kraal at night, and work with neighbours and the "
        "police on community patrols. Report thefts quickly. Keep records of your animals.",
        # Indigenous chickens profitably (Manica)
        "Improve housing, give supplementary feed, vaccinate against common diseases, and separate chicks "
        "from hens early so the hens start laying again. Sell to buyers who pay more for free-range "
        "chickens.",
        # Breeding plan for Nguni cattle (KwaZulu-Natal)
        "Use a good Nguni bull from a reliable source, keep a breeding season so calves are born at the "
        "best time, and record each cow's calving. Replace the bull every few years to avoid inbreeding.",
        # Make a mineral lick (Southern Province, Zambia)
        "Mineral licks usually contain salt, a source of phosphorus and other minerals. Ready-made licks "
        "are the safest option. Your veterinary or livestock officer can advise you on the right mix for "
        "your area.",
        # House goats in the rainy season (Lubombo)
        "Keep goats in a raised house with a slatted floor, a good roof and good airflow. Goats do not "
        "like getting wet, and damp conditions cause diseases. Clean the house regularly.",
        # Fatten steers before selling (Ngamiland)
        "Give extra feed in the last few months before sale, such as hay, crop residues and a supplement. "
        "Provide water and shade, and control parasites. Feedlots may buy steers to finish.",
        # Fodder trees for goats (Kunene)
        "Fodder trees and shrubs such as leucaena, moringa and local acacias can provide feed in the dry "
        "season. Ask your extension officer which species grow well in Kunene.",
        # Clean pig pen (Mashonaland West)
        "Clean the pen every day, provide clean water and a dry sleeping area, and drain away waste. "
        "Separate sick pigs and call your veterinary officer if you see signs of illness.",
        # When to sell weaner calves (Free State)
        "Prices are often better when fewer calves are on the market, so watch auction prices. Sell when "
        "calves reach a good weight. In a drought, selling earlier may be safer.",
        # Newborn calf in its first week (Leribe)
        "Make sure the calf drinks colostrum within the first hours of life. Keep it in a clean, dry "
        "place, and treat the navel to prevent infection. Call your veterinary officer if the calf is "
        "weak or does not feed.",
        # Protect sheep from jackals (Northern Cape)
        "Keep sheep in a predator-proof kraal at night, use guard dogs or donkeys, and fit protective "
        "collars. Work with neighbours and the provincial Department of Agriculture on predator "
        "management.",
    ],
    "Soil and water conservation": [
        # Deep gullies after rains (Mafeteng)
        "Stop the water that feeds the gully first, by building contour bunds or diversion ditches above "
        "it. Then fill small gullies with stones, brushwood or sandbags, and plant grass or trees to hold "
        "the soil. Your extension officer can help design the structures.",
        # Contour ridges on a sloping field (Ntcheu)
        "Mark the contour lines using an A-frame or a line level, then build ridges along those lines so "
        "that water soaks in instead of running downhill. Plant grass such as vetiver on the ridges to "
        "make them stronger.",
        # Improve sandy soil (Kgatleng)
        "Add organic matter such as compost, manure and crop residues every season, and keep the soil "
        "covered with mulch. This helps sandy soil hold more water and nutrients.",
        # Benefits of mulching (Limpopo)
        "Mulch keeps soil moist, reduces weeds, keeps the soil cool in summer, and adds organic matter as "
        "it breaks down. In hot weather, mulched gardens need less watering.",
        # Make compost (Masvingo)
        "Pile layers of crop residues, green material, manure and a little soil, and keep the heap moist. "
        "Turn it every few weeks. After a few months, the compost will be dark and crumbly and ready to use.",
        # Soil test (Central Province, Zambia)
        "Yes, a soil test tells you what nutrients your soil needs, so you spend less on fertiliser. Ask "
        "your extension officer or ZARI where soil samples can be tested.",
        # Vetiver grass and erosion (Hhohho)
        "Vetiver has deep roots that hold soil, and planted in lines across slopes it slows water. It "
        "grows well in many soils. Plant slips close together along the contour.",
        # Acidic soil and liming (Mpumalanga)
        "Lime raises the soil pH, so plants can take up nutrients better. Test your soil first to know "
        "how much lime is needed. Apply lime well before planting and mix it into the soil.",
        # Stone lines on a hillside (Thaba-Tseka)
        "Place stones along the contour lines across the slope, with larger stones at the bottom. The "
        "stones slow down runoff and trap soil. Over time, soil builds up behind the lines.",
        # Cover crops in the dry season (Manica)
        "Yes, cover crops such as lablab or velvet bean protect soil from wind and sun and add organic "
        "matter. Choose drought-tolerant cover crops if the dry season is long.",
        # Overgrazing near the village (Omusati)
        "Agree as a community on grazing rules, such as resting some areas, rotating grazing and limiting "
        "the number of animals. Your extension officer can help plan a grazing system.",
        # Tied ridges (Matabeleland South)
        "Tied ridges are ridges with small cross-ties every few metres, forming basins. They hold "
        "rainwater in the field so it soaks into the soil instead of running off. They are useful in dry "
        "areas.",
        # Increase organic matter in tired maize soil (Kasungu)
        "Keep crop residues on the field, add compost or manure, rotate maize with legumes, and grow "
        "cover crops. Avoid burning residues.",
        # Burning crop residues (Eastern Province, Zambia)
        "Yes, burning destroys organic matter and leaves the soil bare to wind and rain. Keeping residues "
        "on the field as mulch is better for your soil.",
        # Make a swale (Eastern Cape)
        "A swale is a shallow trench along the contour with a mound on the downhill side. Water collects "
        "in the trench and soaks into the soil. Plant trees or crops on the mound.",
        # Trees on field boundaries against wind (Southern District, Botswana)
        "Rows of trees or shrubs along your field boundary slow down the wind, which reduces soil loss "
        "and moisture loss. Choose local, drought-tolerant species.",
        # Restore a field where topsoil has washed away (Berea)
        "Stop further erosion with contour structures, then rebuild the soil with compost, manure and "
        "cover crops. It takes time, but each season the soil improves.",
        # Use manure safely (Shiselweni)
        "Let manure decompose or compost it before use, apply it some weeks before planting, and wash "
        "your hands after handling it. Do not put fresh manure on vegetables eaten raw.",
        # Conservation tillage (Free State)
        "Conservation tillage means disturbing the soil as little as possible and keeping crop residues "
        "on the surface. It does save soil water, because less moisture evaporates and more rain soaks in.",
        # Salt build-up in irrigated soil (Hardap)
        "Use good-quality water, irrigate enough to wash salts below the root zone, and make sure the "
        "soil drains well. A soil and water test can show how serious the salt problem is.",
        # Keyhole garden (Maseru)
        "A keyhole garden is a round, raised bed with a compost basket in the centre. You water through "
        "the compost basket, and nutrients spread into the bed. It saves water and works well near the house.",
        # Legumes to improve soil fertility (Dowa)
        "Groundnuts, soya beans, pigeon peas, cowpeas and beans all add nitrogen to the soil. Rotating "
        "or intercropping them with maize improves your next maize crop.",
        # Sloping field loses soil every season (Zambezia)
        "Plant along the contours, build contour ridges or terraces, plant grass strips, and keep the "
        "soil covered with crops or mulch. Your extension officer can help you mark the contours.",
        # Repair gullies after heavy rains (Manicaland)
        "Divert water away from the gully, fill it with stones or brush checks, and plant grass or trees "
        "to hold the soil. Start working at the top of the gully.",
        # Protect a spring (Manzini)
        "Fence the area around the spring to keep animals out, plant trees and grass upslope to help water "
        "soak in, and do not clear vegetation near the spring.",
    ],
    "Weather, rainfall and seasonal conditions": [
        # First rains have not come in November (Limpopo)
        "SARCOF-33 expects below-normal rainfall over most of South Africa from October to December 2026, "
        "linked to a strong El Niño. Do not plant into dry soil. Prepare your land, get seed of short-season "
        "crops, and plant when the soil is moist enough. Follow updates from the South African Weather "
        "Service.",
        # What a below-normal rainfall forecast means (Masvingo)
        "A below-normal forecast means the rainfall this season is more likely to be in the driest third "
        "of past seasons. It does not mean there will be no rain. SARCOF-33 expects below-normal rainfall "
        "over much of Zimbabwe for 2026/27, so use drought-tolerant crops and save water.",
        # Seasonal rainfall forecast for my district (Southern Province, Zambia)
        "The Zambia Meteorological Department publishes the national seasonal forecast, based on the "
        "regional SARCOF outlook. Ask your extension officer, listen to local radio, or check the ZMD "
        "website for the forecast for your district.",
        # First effective rains expected (Maseru)
        "SARCOF-33 expects below-normal rainfall over Lesotho for October to December 2026, so the rains "
        "may start late. Lesotho Meteorological Services will issue updates. Plant after a good soaking "
        "rain, not after the first light shower.",
        # How to know the rains have really started (Central District, Botswana)
        "Many farmers wait until the soil is moist about a hand deep, usually after a good soaking rain "
        "or a few rainy days close together. Planting after one light shower is risky, because a dry "
        "spell may follow.",
        # What is El Nino (Free State)
        "El Niño is a warming of the Pacific Ocean that changes weather patterns around the world. In "
        "Southern Africa, it usually brings drier and hotter conditions. SARCOF-33 reports a strong El "
        "Niño for 2026/27, with below-normal rainfall expected over much of the region.",
        # Forecast says January to March will be dry (Gaza)
        "SARCOF-33 expects normal to below-normal rainfall over southern Mozambique for January to March "
        "2027. Plant early-maturing crops so that they finish before the drier period, use water-saving "
        "methods, and store food and fodder.",
        # How reliable are seasonal forecasts (Lilongwe)
        "Seasonal forecasts give probabilities for large areas, not exact rainfall for your farm. They "
        "are useful for planning, but local conditions may differ. Use them together with updates from "
        "DCCMS and local observations.",
        # Higher temperatures this summer (Oshana)
        "Yes, SARCOF-33 expects above-normal temperatures over most of the SADC region, including "
        "Namibia, from October 2026 to January 2027. Plan shade and water for your crops and animals.",
        # Weather forecast vs seasonal outlook (Manzini)
        "A weather forecast tells you what to expect in the next few days. A seasonal outlook tells you "
        "whether the next few months are likely to be wetter or drier than usual. Use both for planning.",
        # Use the SARCOF outlook to plan planting (Eastern Province, Zambia)
        "Check which zone your area falls into. SARCOF-33 shows normal to below-normal or below-normal "
        "rainfall for parts of Zambia. Choose crops and varieties that match the expected rainfall and "
        "follow updates from ZMD.",
        # Mid-season dry spell expected (Balaka)
        "SARCOF-33 gives seasonal outlooks only and does not forecast specific dry spells. It expects "
        "below-normal rainfall over southern Malawi for parts of the season, which increases the chance "
        "of dry spells. Follow DCCMS updates.",
        # Above-normal rainfall in the north: does it include my area (Karonga)
        "Yes, Karonga is in northern Malawi, where SARCOF-33 expects above-normal rainfall for parts of "
        "the 2026/27 season. Check DCCMS updates for your district.",
        # Read a seasonal rainfall forecast map (Midlands)
        "Each colour shows the most likely rainfall category. On SARCOF maps, blue means above-normal, "
        "cyan means normal to above-normal, yellow means normal to below-normal, and brown means "
        "below-normal. Find your area on the map.",
        # Wait for more rain before planting beans (Mpumalanga)
        "Yes, plant beans when the soil has enough moisture to keep the seedlings growing. Planting into "
        "dry soil risks losing the seed.",
        # When the rainy season usually ends (Sofala)
        "In central Mozambique, the rainy season usually ends around March or April. INAM can give you "
        "more precise information for your area.",
        # Weather updates on the phone (Kweneng)
        "The Department of Meteorological Services and mobile network providers offer weather updates "
        "through SMS and apps. Ask your extension officer which services are available in Botswana.",
        # Normal to below-normal rainfall (Mafeteng)
        "Normal rainfall is most likely, but there is an increased chance of below-normal rainfall. Plan "
        "for both a normal and a drier season.",
        # Indian Ocean Dipole and rains (Analamanga)
        "The Indian Ocean Dipole is a difference in sea temperature between the west and east of the "
        "Indian Ocean. SARCOF-33 expects a strong positive IOD by September 2026, weakening in early 2027, "
        "and it can affect rainfall in Madagascar. Follow updates from the meteorological service.",
        # Hotter than last year (Northern Cape)
        "SARCOF-33 expects above-normal temperatures over most of the region from October 2026 to January "
        "2027. The South African Weather Service will give more detailed updates.",
        # Rain needed for maize (Central Province, Zambia)
        "Maize usually needs about 500 to 800 millimetres of well-distributed rain over the season. The "
        "most important time is during flowering and grain filling.",
        # When will the rains start in southern Zimbabwe (Matabeleland South)
        "SARCOF-33 expects below-normal rainfall over southern Zimbabwe for October to December 2026, so "
        "the start of the rains may be delayed. Follow updates from the Meteorological Services Department.",
        # Signs in nature that elders use (Lubombo)
        "Many communities watch signs such as trees flowering, the arrival of certain birds, or changes "
        "in wind direction. These local signs are valuable, and using them alongside scientific forecasts "
        "can help you plan.",
        # Rain gauge to decide when to plant (Zambezi)
        "Yes, a rain gauge helps you know how much rain has fallen. Many farmers plant after a good total "
        "of rain over a few days.",
        # Seasonal outlook for October to December (Free State)
        "SARCOF-33 expects below-normal rainfall over most of South Africa, including the Free State, for "
        "October to December 2026. Plan for a late, dry start to the season.",
    ],
    "General agricultural advice": [
        # Contact an extension officer (Limpopo)
        "Contact your local office of the Limpopo Department of Agriculture and Rural Development, or ask "
        "at your local municipal office. Extension officers also attend farmer days and community meetings.",
        # Start a small vegetable business (Maseru)
        "Start small with vegetables that sell well locally, find buyers before you plant, keep records "
        "of your costs and sales, and grow your business gradually.",
        # Funding for young farmers (Gauteng)
        "Government departments, the National Youth Development Agency, and some banks and NGOs offer "
        "support. Ask the Gauteng Department of Agriculture and Rural Development about current programmes.",
        # Join or form a cooperative (Mashonaland West)
        "Talk to farmers in your area who share your goals, agree on rules, and register with the "
        "relevant government office. Your extension officer can guide you.",
        # Records to know if the farm makes a profit (South-East District)
        "Record all money you spend (seed, fertiliser, labour, transport) and all money you receive from "
        "sales. Compare them at the end of each season.",
        # Market for surplus maize (Mzimba)
        "Sell to traders, ADMARC, the National Food Reserve Agency, or through a farmer group to get "
        "better prices. Compare prices before you sell.",
        # Training for new farmers (Eastern Cape)
        "The Eastern Cape Department of Rural Development and Agrarian Reform, agricultural colleges and "
        "NGOs offer training. Ask your extension officer.",
        # Women farmers' access to land and credit (Lusaka Province)
        "Women farmers can join cooperatives and savings groups, and some programmes target women "
        "specifically. Ask your local Ministry of Agriculture office.",
        # Write a simple farm plan (Manzini)
        "Write down your goals, list your land, crops and animals, plan what you will plant and when, "
        "estimate costs and income, and review the plan each season.",
        # Sell at harvest or store (Manica)
        "Prices are often low at harvest and rise later. Storing can earn more, but only if your store "
        "protects the crop from pests and moisture.",
        # Mobile phone for farming information (Oshana)
        "Many services send farming advice and weather updates by SMS or through apps. Radio programmes "
        "and farmer WhatsApp groups also help.",
        # Government support programmes (Berea)
        "The Ministry of Agriculture runs input subsidy and other support programmes. Ask your local "
        "agricultural resource centre.",
        # Reduce costs of seed and fertiliser (Lilongwe)
        "Buy inputs together through a farmer group, use manure and compost, and buy certified seed "
        "early to get better prices.",
        # Register the farm for government support (North West)
        "Contact your local office of the North West Department of Agriculture and Rural Development. You "
        "will usually need your ID and proof of land use.",
        # Children learning about farming at school (Central District, Botswana)
        "Many schools have gardens and agriculture lessons. Parents can support school gardens and young "
        "farmer clubs.",
        # Borrowing money to expand (Bulawayo)
        "Consider whether the extra income will be enough to repay the loan, the interest rate, and what "
        "will happen if the season is bad. Start small.",
        # Price vegetables at the local market (Maputo)
        "Check prices of other sellers, add up your costs, and set a price that covers your costs and "
        "gives you a profit.",
        # Where to buy certified seed (Copperbelt)
        "Agro-dealers and seed companies sell certified seed. Your extension officer can give you a list "
        "of registered dealers.",
        # Share equipment like tractors (Leribe)
        "A farmer group can share the cost of hiring or buying equipment, agree on a schedule, and keep "
        "records of use.",
        # Start keeping bees (North-Western Province)
        "Start with one or two hives in a quiet, shaded place near water and flowers. Get training from "
        "local beekeepers or the Forestry Department.",
        # Transport produce without losses (Blantyre)
        "Pack produce in crates rather than sacks, transport early in the morning when it is cool, and "
        "avoid overloading.",
        # Add value to groundnuts (Masvingo)
        "You can shell, sort and package groundnuts, or make peanut butter. Groups can share equipment.",
        # Radio programmes in my language (KwaZulu-Natal)
        "Community and SABC radio stations broadcast farming programmes in isiZulu and other languages. "
        "Ask your extension officer for the times.",
        # Older farmers passing on knowledge (Hhohho)
        "Farmer field days, school visits and mentoring programmes help older farmers share their "
        "knowledge with young people.",
        # Farmer field days (Kgatleng)
        "Your extension officer and the Ministry of Lands and Agriculture announce field days. Local "
        "radio and community notice boards also share dates.",
    ],
}
