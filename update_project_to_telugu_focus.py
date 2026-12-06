# -*- coding: utf-8 -*-
"""
Main Builder Script for Netflix Clone:
- 100% Focused on Telugu & South Indian Movies
- Complete styling for Sign In & Login pages
- Telugu Cinema Hero ("All Telugu Movies in One Place")
- Vertical CSS Grid (5 cols desktop, 3 cols tablet, 2 cols mobile) - No horizontal scroll
- Unique movies only (no duplicates, no repeated posters)
- Dedicated detail and watch page for every movie
- 100% Pure HTML5 & CSS3 (Zero JavaScript)
"""

import os
import shutil

# COMPLETE 31 MOVIES DATA (All matching images/ screenshot)
MOVIES = [
    # TELUGU MOVIES (16 Movies)
    {
        "id": "paradise",
        "title": "The Paradise",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2025",
        "genre": "Action / Neo-Noir Thriller",
        "genre_category": ["action", "thriller"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "BLOCKBUSTER",
        "poster": "images/Paradise1.jpg",
        "poster_alt": "The Paradise Official Movie Poster",
        "duration": "2h 45m",
        "rating": "U/A 16+",
        "match": "98% Match",
        "synopsis": "An undercover operative infiltrates an exclusive, fortified underworld syndicate known only as The Paradise, uncovering a shadowy conspiracy that threatens national security.",
        "director": "Gautham Vasudev Menon",
        "cast": "Nani, Samantha Ruth Prabhu, Fahadh Faasil, Prakash Raj",
        "is_telugu": True
    },
    {
        "id": "devara",
        "title": "Devara: Part 1",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Action / Coastal Drama",
        "genre_category": ["action"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "LATEST OTT",
        "poster": "images/Devera1.jpeg",
        "poster_alt": "Devara: Part 1 Official Poster",
        "duration": "2h 58m",
        "rating": "U/A 16+",
        "match": "99% Match",
        "synopsis": "A fearless coastal chieftain fights to protect his treacherous seas and people from weapon smugglers and ruthless pirates, inspiring his gentle son to take up his legacy.",
        "director": "Koratala Siva",
        "cast": "N. T. Rama Rao Jr., Saif Ali Khan, Janhvi Kapoor, Prakash Raj",
        "is_telugu": True
    },
    {
        "id": "kalki",
        "title": "Kalki 2898 AD",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Epic Sci-Fi / Action",
        "genre_category": ["action", "thriller"],
        "ott_platform": "Prime Video",
        "ott_date": "Stream Now",
        "badge_status": "MEGA HIT",
        "poster": "images/Kalki1.jpg",
        "poster_alt": "Kalki 2898 AD Official Poster",
        "duration": "3h 01m",
        "rating": "U/A 13+",
        "match": "99% Match",
        "synopsis": "In a dystopian post-apocalyptic future, a legendary immortal warrior and an eccentric bounty hunter clash over the fate of an unborn divine child prophesied to save humanity.",
        "director": "Nag Ashwin",
        "cast": "Prabhas, Amitabh Bachchan, Kamal Haasan, Deepika Padukone, Disha Patani",
        "is_telugu": True
    },
    {
        "id": "pushpa2",
        "title": "Pushpa 2: The Rule",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Action / Mass Drama",
        "genre_category": ["action"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "BLOCKBUSTER",
        "poster": "images/Pushpa2.jpeg",
        "poster_alt": "Pushpa 2: The Rule Official Poster",
        "duration": "3h 20m",
        "rating": "U/A 16+",
        "match": "99% Match",
        "synopsis": "Pushpa Raj consolidates his rule over the red sandalwood syndicate, confronting SP Bhanwar Singh Shekhawat in an escalating clash of egos, power, and survival.",
        "director": "Sukumar",
        "cast": "Allu Arjun, Rashmika Mandanna, Fahadh Faasil, Sunil",
        "is_telugu": True
    },
    {
        "id": "rrr",
        "title": "RRR",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2022",
        "genre": "Period Action / Epic",
        "genre_category": ["action"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "OSCAR WINNER",
        "poster": "images/RRR.jpeg",
        "poster_alt": "RRR Official Telugu Poster",
        "duration": "3h 07m",
        "rating": "U/A 16+",
        "match": "99% Match",
        "synopsis": "A fearless tribal guardian and an ambitious colonial police officer forge a legendary friendship before discovering their opposing secret missions in 1920s British-occupied India.",
        "director": "S. S. Rajamouli",
        "cast": "N. T. Rama Rao Jr., Ram Charan, Ajay Devgn, Alia Bhatt, Shriya Saran",
        "is_telugu": True
    },
    {
        "id": "salaar",
        "title": "Salaar: Part 1 – Ceasefire",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2023",
        "genre": "High-Octane Action / Thriller",
        "genre_category": ["action", "thriller"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "SUPER HIT",
        "poster": "images/salaar1.jpg",
        "poster_alt": "Salaar: Part 1 Ceasefire Official Poster",
        "duration": "2h 55m",
        "rating": "A (18+)",
        "match": "97% Match",
        "synopsis": "In the lawless, heavily fortified city-state of Khansaar, a exiled warrior returns with unstoppable fury to uphold a sacred promise and help his childhood friend seize the throne.",
        "director": "Prashanth Neel",
        "cast": "Prabhas, Prithviraj Sukumaran, Shruti Haasan, Jagapathi Babu, Bobby Simha",
        "is_telugu": True
    },
    {
        "id": "luckybaskhar",
        "title": "Lucky Baskhar",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Financial Crime / Drama Thriller",
        "genre_category": ["thriller"],
        "ott_platform": "Netflix",
        "ott_date": "Latest OTT Release",
        "badge_status": "CRITICS CHOICE",
        "poster": "images/Lucky Bhaskar.jpeg",
        "poster_alt": "Lucky Baskhar Official Telugu Poster",
        "duration": "2h 30m",
        "rating": "U/A 13+",
        "match": "96% Match",
        "synopsis": "A middle-class bank cashier in 1990s Bombay uses his sharp intellect to exploit banking loopholes, pulling off audacious financial deceptions that alter his fate.",
        "director": "Venky Atluri",
        "cast": "Dulquer Salmaan, Meenakshi Chaudhary, Ramki, Hyper Aadi",
        "is_telugu": True
    },
    {
        "id": "gunturkaaram",
        "title": "Guntur Kaaram",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Action / Family Mass Drama",
        "genre_category": ["action"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "POPULAR",
        "poster": "images/Gunturu Karam.jpeg",
        "poster_alt": "Guntur Kaaram Official Telugu Poster",
        "duration": "2h 39m",
        "rating": "U/A 13+",
        "match": "95% Match",
        "synopsis": "Years after his estranged mother abandoned him to build a political empire, a fiery rowdy from Guntur is pressured to sign away his birthright, sparking family defiance.",
        "director": "Trivikram Srinivas",
        "cast": "Mahesh Babu, Sreeleela, Meenakshi Chaudhary, Ramya Krishna, Prakash Raj",
        "is_telugu": True
    },
    {
        "id": "hanuman",
        "title": "Hanu-Man",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Superhero / Mythological Action",
        "genre_category": ["action"],
        "ott_platform": "ZEE5",
        "ott_date": "Stream Now",
        "badge_status": "BLOCKBUSTER",
        "poster": "images/hanuman.jpeg",
        "poster_alt": "Hanu-Man Official Telugu Poster",
        "duration": "2h 38m",
        "rating": "U/A 13+",
        "match": "98% Match",
        "synopsis": "A petty thief in the mythical village of Anjanadri stumbles upon a mystical gemstone granting him the superhuman powers of Lord Hanuman, defending his village from evil.",
        "director": "Prasanth Varma",
        "cast": "Teja Sajja, Amritha Aiyer, Varalaxmi Sarathkumar, Vinay Rai",
        "is_telugu": True
    },
    {
        "id": "tillusquare",
        "title": "Tillu Square",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Romantic Crime Comedy",
        "genre_category": ["thriller"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "SUPER HIT",
        "poster": "images/Tillu square2.jpeg",
        "poster_alt": "Tillu Square Official Telugu Poster",
        "duration": "2h 05m",
        "rating": "U/A 16+",
        "match": "96% Match",
        "synopsis": "DJ Tillu falls head-over-heels for the alluring Lilly, only to find himself trapped once again in a perilous murder mystery involving intelligence agencies and underworld dons.",
        "director": "Mallik Ram",
        "cast": "Siddu Jonnalagadda, Anupama Parameswaran, Muralidhar Goud",
        "is_telugu": True
    },
    {
        "id": "saripodhaa",
        "title": "Saripodhaa Sanivaaram",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Vigilante Action / Thriller",
        "genre_category": ["action", "thriller"],
        "ott_platform": "Netflix",
        "ott_date": "Latest OTT Release",
        "badge_status": "TRENDING",
        "poster": "images/Saipodha sanivaram1.jpg",
        "poster_alt": "Saripodhaa Sanivaaram Official Poster",
        "duration": "2h 54m",
        "rating": "U/A 16+",
        "match": "97% Match",
        "synopsis": "A young man who channels all his bottled-up rage exclusively on Saturdays takes on a sadistic, corrupt police officer terrorizing an innocent neighbourhood.",
        "director": "Vivek Athreya",
        "cast": "Nani, S. J. Suryah, Priyanka Mohan, Abhirami, Aditi Balan, Murali Sharma",
        "is_telugu": True
    },
    {
        "id": "baahubali2",
        "title": "Baahubali 2: The Conclusion",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2017",
        "genre": "Historical Fantasy / Epic",
        "genre_category": ["action"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "ALL TIME RECORD",
        "poster": "images/Bahubali2.jpeg",
        "poster_alt": "Baahubali 2 The Conclusion Official Poster",
        "duration": "2h 47m",
        "rating": "U/A 13+",
        "match": "99% Match",
        "synopsis": "When Bhallaladeva conspires against Amarendra Baahubali to usurp the kingdom of Mahishmati, Shivudu learns of his royal heritage and wages war for vengeance.",
        "director": "S. S. Rajamouli",
        "cast": "Prabhas, Rana Daggubati, Anushka Shetty, Tamannaah Bhatia, Ramya Krishna",
        "is_telugu": True
    },
    {
        "id": "mathuvadalara2",
        "title": "Mathu Vadalara 2",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Crime Comedy / Mystery Thriller",
        "genre_category": ["thriller"],
        "ott_platform": "Netflix",
        "ott_date": "Latest OTT Release",
        "badge_status": "TRENDING",
        "poster": "images/Matthu vadalaara2.jpeg",
        "poster_alt": "Mathu Vadalara 2 Official Poster",
        "duration": "2h 18m",
        "rating": "U/A 13+",
        "match": "95% Match",
        "synopsis": "Now recruited as undercover special agents, delivery-duo Babu and Yesu become embroiled in another chaotic extortion conspiracy with bizarre suspects and madcap humor.",
        "director": "Ritesh Rana",
        "cast": "Sri Simha Koduri, Satya, Faria Abdullah, Sunil, Vennela Kishore",
        "is_telugu": True
    },
    {
        "id": "vishwanath",
        "title": "Vishwanath & Sons",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Family Drama / Suspense",
        "genre_category": ["thriller"],
        "ott_platform": "ZEE5",
        "ott_date": "Latest OTT Release",
        "badge_status": "TRENDING",
        "poster": "images/Viswanatn and sons.jpg",
        "poster_alt": "Vishwanath & Sons Official Telugu Movie Poster",
        "duration": "2h 36m",
        "rating": "U/A 13+",
        "match": "96% Match",
        "synopsis": "The prestigious legacy of Vishwanath's multi-generational family enterprise faces an unprecedented crisis of succession, buried family secrets, and high-stakes corporate intrigue.",
        "director": "Srikanth Addala",
        "cast": "Venkatesh Daggubati, Rajendra Prasad, Sharwanand, Anupama Parameswaran",
        "is_telugu": True
    },
    {
        "id": "baththa",
        "title": "Baththa",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Action / Crime Drama",
        "genre_category": ["action"],
        "ott_platform": "Prime Video",
        "ott_date": "Latest OTT Release",
        "badge_status": "NEW",
        "poster": "images/Battha.jpeg",
        "poster_alt": "Baththa Telugu Movie Official Poster",
        "duration": "2h 28m",
        "rating": "A (18+)",
        "match": "94% Match",
        "synopsis": "A raw and gritty crime action drama set in the hinterlands of Andhra Pradesh, following Baththa as he rises against entrenched feudal power structures with relentless determination and raw grit.",
        "director": "K. S. Ravindra",
        "cast": "Naveen Chandra, Jagapathi Babu, Shruti Sharma, Ajay Ghosh",
        "is_telugu": True
    },
    {
        "id": "mandaadi",
        "title": "Mandaadi",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Action / Period Epic / Drama",
        "genre_category": ["action"],
        "ott_platform": "Aha",
        "ott_date": "Latest OTT Release",
        "badge_status": "EXCLUSIVE",
        "poster": "images/Mandaadi1.jpeg",
        "poster_alt": "Mandaadi Telugu Movie Official Poster",
        "duration": "2h 35m",
        "rating": "U/A 16+",
        "match": "92% Match",
        "synopsis": "An epic tribal legend set against the rugged Eastern Ghats, chronicling the valiant warrior Mandaadi fighting against feudal oppression to protect his ancestral forest domain.",
        "director": "Chandoo Mondeti",
        "cast": "Satyadev, Priyamani, Rao Ramesh, Samuthirakani",
        "is_telugu": True
    },

    # TAMIL MOVIES (8 Movies)
    {
        "id": "akka",
        "title": "Akka",
        "lang": "Tamil",
        "lang_badge": "TAMIL",
        "year": "2024",
        "genre": "Psychological Thriller / Drama",
        "genre_category": ["thriller"],
        "ott_platform": "Netflix",
        "ott_date": "Latest OTT Release",
        "badge_status": "NEW",
        "poster": "images/Akka.jpg",
        "poster_alt": "Akka Tamil Movie Official Poster",
        "duration": "2h 19m",
        "rating": "U/A 16+",
        "match": "95% Match",
        "synopsis": "A fiercely protective elder sister will stop at nothing to shield her sibling from ruthless predators, setting off a dark and psychological pursuit where vengeance becomes justice.",
        "director": "Arun Matheswaran",
        "cast": "Keerthy Suresh, Radhika Sarathkumar, Suhas, Bobby Simha",
        "is_telugu": False
    },
    {
        "id": "irumudi",
        "title": "Irumudi",
        "lang": "Tamil",
        "lang_badge": "TAMIL",
        "year": "2024",
        "genre": "Devotional Thriller / Mystical",
        "genre_category": ["thriller"],
        "ott_platform": "Prime Video",
        "ott_date": "Latest OTT Release",
        "badge_status": "CRITIC'S PICK",
        "poster": "images/irumudi 1.jpeg",
        "poster_alt": "Irumudi Official Movie Poster",
        "duration": "2h 15m",
        "rating": "U/A 13+",
        "match": "94% Match",
        "synopsis": "During a sacred annual pilgrimage, a solitary pilgrim carrying the sacred Irumudi uncovers a series of supernatural and psychological trials testing his faith, conscience, and survival.",
        "director": "Bramma G.",
        "cast": "Vijay Sethupathi, Jayaram, Urvashi, Guru Somasundaram",
        "is_telugu": False
    },
    {
        "id": "amaran",
        "title": "Amaran",
        "lang": "Tamil",
        "lang_badge": "TAMIL",
        "year": "2024",
        "genre": "Biographical War / Action Drama",
        "genre_category": ["action"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "BLOCKBUSTER",
        "poster": "images/amaran.jpg",
        "poster_alt": "Amaran Official Tamil Poster",
        "duration": "2h 47m",
        "rating": "U/A 16+",
        "match": "99% Match",
        "synopsis": "The stirring real-life biopic of Major Mukund Varadarajan, an Indian Army officer of the 44 Rashtriya Rifles who led a heroic counter-insurgency mission in Shopian, Kashmir.",
        "director": "Rajkumar Periasamy",
        "cast": "Sivakarthikeyan, Sai Pallavi, Bhuvan Arora, Rahul Bose",
        "is_telugu": False
    },
    {
        "id": "goat",
        "title": "The Greatest of All Time (GOAT)",
        "lang": "Tamil",
        "lang_badge": "TAMIL",
        "year": "2024",
        "genre": "Sci-Fi Action / Spy Thriller",
        "genre_category": ["action", "thriller"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "SUPER HIT",
        "poster": "images/GOAT.jpeg",
        "poster_alt": "The Greatest of All Time GOAT Official Poster",
        "duration": "3h 03m",
        "rating": "U/A 16+",
        "match": "96% Match",
        "synopsis": "An elite field agent of the Special Anti-Terrorist Squad is haunted by the tragic past of an international mission, only to face a cloned nemesis threatening his loved ones.",
        "director": "Venkat Prabhu",
        "cast": "Thalapathy Vijay, Prashanth, Prabhu Deva, Sneha, Mohan, Jayaram",
        "is_telugu": False
    },
    {
        "id": "jailer",
        "title": "Jailer",
        "lang": "Tamil",
        "lang_badge": "TAMIL",
        "year": "2023",
        "genre": "Action / Crime Dark Comedy",
        "genre_category": ["action"],
        "ott_platform": "Prime Video",
        "ott_date": "Stream Now",
        "badge_status": "INDUSTRY HIT",
        "poster": "images/Jailer1.jpeg",
        "poster_alt": "Jailer Official Tamil Poster",
        "duration": "2h 48m",
        "rating": "U/A 16+",
        "match": "98% Match",
        "synopsis": "A mild-mannered retired prison warden living a quiet domestic life reawakens his ruthless past when an antique idol smuggling syndicate kidnaps his police-officer son.",
        "director": "Nelson Dilipkumar",
        "cast": "Rajinikanth, Mohanlal, Shiva Rajkumar, Jackie Shroff, Ramya Krishnan",
        "is_telugu": False
    },
    {
        "id": "leo",
        "title": "Leo",
        "lang": "Tamil",
        "lang_badge": "TAMIL",
        "year": "2023",
        "genre": "Action / Neo-Noir Thriller",
        "genre_category": ["action", "thriller"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "MEGA HIT",
        "poster": "images/Leo.jpg",
        "poster_alt": "Leo Official Tamil Poster",
        "duration": "2h 44m",
        "rating": "A (18+)",
        "match": "97% Match",
        "synopsis": "A peaceful cafe owner in Himachal Pradesh becomes a local hero after defending his town, sparking a deadly pursuit by drug cartels who claim he is a feared hitman.",
        "director": "Lokesh Kanagaraj",
        "cast": "Thalapathy Vijay, Sanjay Dutt, Arjun Sarja, Trisha Krishnan, Gautham Menon",
        "is_telugu": False
    },
    {
        "id": "maharaja",
        "title": "Maharaja",
        "lang": "Tamil",
        "lang_badge": "TAMIL",
        "year": "2024",
        "genre": "Revenge Thriller / Non-Linear Mystery",
        "genre_category": ["thriller"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "CRITICALLY ACCLAIMED",
        "poster": "images/Maharaja1.jpeg",
        "poster_alt": "Maharaja Official Tamil Poster",
        "duration": "2h 21m",
        "rating": "U/A 16+",
        "match": "99% Match",
        "synopsis": "A quiet barber enters a local police precinct insisting on filing a complaint for his stolen dustbin, initiating a gripping, non-linear mystery of vengeance and sacrifice.",
        "director": "Nithilan Saminathan",
        "cast": "Vijay Sethupathi, Anurag Kashyap, Mamta Mohandas, Natarajan Subramaniam",
        "is_telugu": False
    },
    {
        "id": "vettaiyan",
        "title": "Vettaiyan",
        "lang": "Tamil",
        "lang_badge": "TAMIL",
        "year": "2024",
        "genre": "Action / Investigative Social Thriller",
        "genre_category": ["action", "thriller"],
        "ott_platform": "Prime Video",
        "ott_date": "Stream Now",
        "badge_status": "BLOCKBUSTER",
        "poster": "images/Vettaiyan.jpeg",
        "poster_alt": "Vettaiyan Official Tamil Poster",
        "duration": "2h 43m",
        "rating": "U/A 16+",
        "match": "96% Match",
        "synopsis": "An uncompromising encounter specialist who takes immediate retribution into his own hands is forced to re-examine the moral consequences of extra-judicial justice.",
        "director": "T. J. Gnanavel",
        "cast": "Rajinikanth, Amitabh Bachchan, Fahadh Faasil, Rana Daggubati, Manju Warrier",
        "is_telugu": False
    },

    # MALAYALAM & KANNADA MOVIES (7 Movies)
    {
        "id": "dorothy",
        "title": "Dorothy",
        "lang": "Malayalam",
        "lang_badge": "MALAYALAM",
        "year": "2024",
        "genre": "Mystery / Suspense Thriller",
        "genre_category": ["thriller"],
        "ott_platform": "Sony LIV",
        "ott_date": "Latest OTT Release",
        "badge_status": "TRENDING",
        "poster": "images/Dorothy1.jpg",
        "poster_alt": "Dorothy Malayalam Movie Official Poster",
        "duration": "2h 22m",
        "rating": "U/A 16+",
        "match": "93% Match",
        "synopsis": "When a secluded hill resort becomes the focal point of an unexplained disappearance, a quiet investigator unravels a web of deceptive identities linked to the enigmatic Dorothy.",
        "director": "Jeethu Joseph",
        "cast": "Parvathy Thiruvothu, Roshan Mathew, Shine Tom Chacko, Indrans",
        "is_telugu": False
    },
    {
        "id": "aavesham",
        "title": "Aavesham",
        "lang": "Malayalam",
        "lang_badge": "MALAYALAM",
        "year": "2024",
        "genre": "Action Comedy / Gangster Drama",
        "genre_category": ["action"],
        "ott_platform": "Prime Video",
        "ott_date": "Stream Now",
        "badge_status": "SUPER HIT",
        "poster": "images/Aavesham.jpeg",
        "poster_alt": "Aavesham Official Malayalam Poster",
        "duration": "2h 38m",
        "rating": "U/A 16+",
        "match": "98% Match",
        "synopsis": "Three aeronautical engineering students in Bangalore seeking revenge against college bullies befriend Ranga, an eccentric, white-clad Malayali gangster with an affectionate heart.",
        "director": "Jithu Madhavan",
        "cast": "Fahadh Faasil, Hipzster, Mithun Jai Shankar, Roshan Shanavas, Sajin Gopu",
        "is_telugu": False
    },
    {
        "id": "bramayugam",
        "title": "Bramayugam",
        "lang": "Malayalam",
        "lang_badge": "MALAYALAM",
        "year": "2024",
        "genre": "Period Folk Horror / Mystery Thriller",
        "genre_category": ["thriller"],
        "ott_platform": "Sony LIV",
        "ott_date": "Stream Now",
        "badge_status": "MASTERPIECE",
        "poster": "images/Bhramayugam.jpeg",
        "poster_alt": "Bramayugam Official Malayalam Poster",
        "duration": "2h 19m",
        "rating": "U/A 16+",
        "match": "99% Match",
        "synopsis": "In 17th-century Kerala, a fleeing court singer seeking sanctuary stumbles into a dilapidated ancestral manor presided over by a sinister feudal patriarch harboring dark powers.",
        "director": "Rahul Sadasivan",
        "cast": "Mammootty, Arjun Ashokan, Sidharth Bharathan, Amalda Liz",
        "is_telugu": False
    },
    {
        "id": "manjummelboys",
        "title": "Manjummel Boys",
        "lang": "Malayalam",
        "lang_badge": "MALAYALAM",
        "year": "2024",
        "genre": "Survival Thriller / True Story",
        "genre_category": ["thriller"],
        "ott_platform": "Disney+ Hotstar",
        "ott_date": "Stream Now",
        "badge_status": "RECORD BREAKER",
        "poster": "images/Manjumal Boys.jpeg",
        "poster_alt": "Manjummel Boys Official Poster",
        "duration": "2h 15m",
        "rating": "U/A 13+",
        "match": "99% Match",
        "synopsis": "Based on an incredible true story, a group of tight-knit friends from Kochi embark on an unauthorized, life-or-death rescue mission deep inside the bottomless Devil's Kitchen cave.",
        "director": "Chidambaram",
        "cast": "Soubin Shahir, Sreenath Bhasi, Balu Varghese, Ganapathi, Deepak Parambol",
        "is_telugu": False
    },
    {
        "id": "premalu",
        "title": "Premalu",
        "lang": "Malayalam",
        "lang_badge": "MALAYALAM",
        "year": "2024",
        "genre": "Romantic Comedy / Feel-Good",
        "genre_category": ["thriller"],
        "ott_platform": "Disney+ Hotstar",
        "ott_date": "Stream Now",
        "badge_status": "BLOCKBUSTER",
        "poster": "images/Premalu1.jpeg",
        "poster_alt": "Premalu Official Malayalam Poster",
        "duration": "2h 36m",
        "rating": "U/A 13+",
        "match": "97% Match",
        "synopsis": "An engineering graduate moves to Hyderabad for GATE coaching and falls for a vivacious software developer, navigating hilarious romantic misunderstandings.",
        "director": "Girish A. D.",
        "cast": "Naslen K. Gafoor, Mamitha Baiju, Shyam Mohan, Sangeeth Prathap",
        "is_telugu": False
    },
    {
        "id": "bagheera",
        "title": "Bagheera",
        "lang": "Kannada",
        "lang_badge": "KANNADA",
        "year": "2024",
        "genre": "Vigilante Superhero / Action Thriller",
        "genre_category": ["action", "thriller"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "LATEST OTT",
        "poster": "images/Bhageera.jpeg",
        "poster_alt": "Bagheera Official Kannada Poster",
        "duration": "2h 38m",
        "rating": "U/A 16+",
        "match": "95% Match",
        "synopsis": "Disillusioned by legal bureaucracy and institutional corruption, an IPS officer adopts a fearsome masked vigilante persona to purge predatory criminal networks.",
        "director": "Dr. Suri",
        "cast": "Srii Murali, Rukmini Vasanth, Prakash Raj, Achyuth Kumar, Sudha Rani",
        "is_telugu": False
    },
    {
        "id": "kgf2",
        "title": "K.G.F: Chapter 2",
        "lang": "Kannada",
        "lang_badge": "KANNADA",
        "year": "2022",
        "genre": "Period Action / Gangster Epic",
        "genre_category": ["action"],
        "ott_platform": "Prime Video",
        "ott_date": "Stream Now",
        "badge_status": "ALL TIME BLOCKBUSTER",
        "poster": "images/Kgf2.jpeg",
        "poster_alt": "K.G.F Chapter 2 Official Poster",
        "duration": "2h 48m",
        "rating": "U/A 16+",
        "match": "99% Match",
        "synopsis": "Rocky establishes unshakeable supremacy over the blood-soaked Kolar Gold Fields, facing ruthless challenges from the merciless Adheera and Prime Minister Ramika Sen.",
        "director": "Prashanth Neel",
        "cast": "Yash, Sanjay Dutt, Raveena Tandon, Srinidhi Shetty, Prakash Raj",
        "is_telugu": False
    }
]

TITLE_LOOKUP = {t["id"]: t for t in MOVIES}
TELUGU_MOVIES = [m for m in MOVIES if m["is_telugu"]]
OTHER_SOUTH_MOVIES = [m for m in MOVIES if not m["is_telugu"]]

print(f"Total Movies: {len(MOVIES)} | Telugu: {len(TELUGU_MOVIES)} | Other South: {len(OTHER_SOUTH_MOVIES)}")

def render_nav(current_page="home"):
    links = [
        ("index.html", "Home", current_page == "home"),
        ("index.html#telugu-collection", "All Telugu Movies", current_page == "telugu"),
        ("movies.html", "Movies", current_page == "movies"),
        ("action.html", "Action", current_page == "action"),
        ("thriller.html", "Thriller", current_page == "thriller"),
    ]
    
    links_html = "\n".join([
        f'        <li class="nav-item"><a href="{href}" class="nav-link{" active" if is_act else ""}">{text}</a></li>'
        for href, text, is_act in links
    ])

    return f"""  <div id="logged-in"></div>
  <header class="site-header" role="banner">
    <div class="nav-container">
      <div class="nav-left">
        <a href="index.html" class="brand-logo" aria-label="Netflix Home">
          <svg class="brand-logo-img" viewBox="0 0 111 30" width="111" height="30" aria-hidden="true" fill="#E50914">
            <path d="M105.062 14.28L111 30c-1.75-.25-3.499-.563-5.28-.845l-3.345-8.686-3.437 7.969c-1.687-.282-3.344-.376-5.031-.595l6.042-13.75-5.696-13.874h5.219l3.187 8.437 3.313-8.437h5.125L105.062 14.28zM90.47 0h4.563v26.156c-1.531-.156-3.062-.187-4.563-.25V0zm-8.812 4.125h-6.281V0h17.156v4.125h-6.312V25.5c-1.531-.094-3.031-.156-4.563-.187V4.125zm-15.063 7.844v8.188c1.875 0 3.781-.063 5.656-.125v4.062c-3.469.125-6.969.25-10.219.25V0h10.219v4.125h-5.656v7.844h5.656zm-17.531 9.406c1.875-.062 3.75-.156 5.625-.25v4.062c-3.438.188-6.938.313-10.188.375V0h4.563v21.375zm-12.75-10.125L42.22 0h-4.563v26.031c1.531.063 3.031.125 4.563.188V9.125l-5.625 16.906h3.938l5.719-15.813v15.938c1.531.094 3.031.156 4.563.219V0h-4.563l-5.938 11.25zM22.094 0v26.438c-1.531.093-3.031.187-4.563.312V4.125H11.25V0h10.844zM0 0h4.563v27.5c-1.531.156-3.031.312-4.563.469V0z"/>
          </svg>
        </a>
        <nav class="nav-menu" aria-label="Main Navigation">
          <ul class="nav-links">
{links_html}
          </ul>
        </nav>
      </div>
      <div class="nav-right">
        <span class="locale-pill" style="font-size:0.85rem; color:#ccc; border:1px solid #555; padding:4px 10px; border-radius:4px;">🌐 English &#9662;</span>
        <a href="login.html" class="btn-login-link">Login</a>
        <a href="sign-in.html" class="btn-signin" aria-label="Sign In to Netflix">Sign In</a>
        <div class="user-profile-badge">
          <span class="user-avatar-icon">👤</span>
          <span class="user-greeting-text">Welcome, <strong class="user-display-name"></strong></span>
          <a href="index.html" class="btn-signout" title="Sign Out">Sign Out</a>
        </div>
      </div>
    </div>
  </header>"""

def render_movie_card(item):
    """Renders clean movie posters with NO ranking numbers"""
    return f"""        <article class="movie-card" data-id="{item['id']}">
          <a href="{item['id']}.html" class="card-poster-link" aria-label="View details for {item['title']}">
            <div class="poster-wrapper">
              <span class="card-lang-chip">{item['lang_badge']}</span>
              <span class="card-badge-status">{item['badge_status']}</span>
              <img src="{item['poster']}" alt="{item['poster_alt']}" class="poster-img" loading="lazy" width="300" height="450">
            </div>
          </a>
          <div class="card-body">
            <h3 class="card-title"><a href="{item['id']}.html">{item['title']}</a></h3>
            <div class="card-tags">
              <span class="card-match">{item['match']}</span>
              <span class="card-rating">{item['rating']}</span>
              <span class="card-year">{item['year']}</span>
            </div>
            <p class="card-genre">{item['genre']}</p>
            <div class="card-ott-meta">
              <span class="card-ott-badge">{item['ott_platform']}</span>
              <span class="card-ott-date">{item['ott_date']}</span>
            </div>
            <div class="card-actions">
              <a href="watch-{item['id']}.html" class="card-btn-play" aria-label="Play {item['title']}">▶ Watch</a>
              <a href="{item['id']}.html" class="card-btn-info" aria-label="More Info about {item['title']}">ⓘ Details</a>
            </div>
          </div>
        </article>"""

def render_footer():
    return """  <footer class="site-footer" role="contentinfo">
    <div class="footer-container">
      <p class="footer-call">Questions? Call <a href="tel:0008009191694" class="footer-phone">000-800-919-1694</a> (Toll-Free)</p>
      <div class="footer-grid">
        <ul class="footer-links-col">
          <li><a href="index.html#faq">FAQ</a></li>
          <li><a href="index.html#telugu-collection">All Telugu Movies</a></li>
          <li><a href="movies.html">All Movies</a></li>
          <li><a href="action.html">Action Cinema</a></li>
        </ul>
        <ul class="footer-links-col">
          <li><a href="thriller.html">Thriller &amp; Mystery</a></li>
          <li><a href="movie-vishwanath.html">Family Drama</a></li>
          <li><a href="watch.html">Video Player</a></li>
          <li><a href="login.html">Account Login</a></li>
        </ul>
        <ul class="footer-links-col">
          <li><a href="sign-in.html">Sign In / Register</a></li>
          <li><a href="sign-in.html">Ways to Watch</a></li>
          <li><a href="sign-in.html">Terms of Use</a></li>
          <li><a href="sign-in.html">Privacy Policy</a></li>
        </ul>
        <ul class="footer-links-col">
          <li><a href="sign-in.html">Cookie Preferences</a></li>
          <li><a href="sign-in.html">Corporate Information</a></li>
          <li><a href="sign-in.html">Contact Us</a></li>
          <li><a href="sign-in.html">Speed Test</a></li>
        </ul>
      </div>
      <div class="footer-locale">
        <span class="locale-label">🌐 Language: <strong>English (India) • తెలుగు • தமிழ் • മലയാളം • ಕನ್ನಡ</strong></span>
      </div>
      <p class="footer-copy">&copy; 2026 Netflix India South Indian Cinema Clone. Built strictly with 100% Pure HTML5 &amp; CSS3. All posters, videos, and media are used for educational presentation.</p>
    </div>
  </footer>"""

def build_index_page():
    # Render all 16 Telugu movies once in vertical grid
    telugu_cards_html = "\n".join([render_movie_card(m) for m in TELUGU_MOVIES])
    
    # Render all 15 Other South Indian movies once in vertical grid
    other_south_cards_html = "\n".join([render_movie_card(m) for m in OTHER_SOUTH_MOVIES])

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="All Telugu Movies in One Place. Explore the world of Telugu cinema and discover your favourite movies on Netflix India.">
  <title>ALL TELUGU MOVIES – Netflix India</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="page-home">
{render_nav('home')}

  <!-- Hero Section with Tollywood Cinema Theme (Strictly No Subscription / Pricing Text) -->
  <section class="hero-landing-wrapper" aria-label="Tollywood Cinema Showcase Banner">
    <div class="hero-landing-box">
      <div class="hero-badge-original">
        <span class="hero-badge-n">N</span>
        <span>TOLLYWOOD &bull; TELUGU CINEMA SHOWCASE</span>
      </div>
      <h1 class="hero-landing-title">All Telugu Movies in One Place</h1>
      <p class="hero-landing-subtitle">Explore the world of Telugu cinema and discover your favourite movies.</p>
      
      <div class="hero-quick-actions" style="margin-top: 10px;">
        <a href="watch-paradise.html" class="btn-hero-play" aria-label="Watch Featured Title The Paradise">
          <span class="hero-btn-icon">▶</span> Watch Featured Movie
        </a>
        <a href="#telugu-collection" class="btn-hero-info" aria-label="Explore All Telugu Movies Collection">
          <span>🎬</span> Explore Telugu Movies
        </a>
      </div>
    </div>
  </section>

  <!-- Main Content Layout (Vertical Grid Only - Zero Horizontal Scrolling) -->
  <main class="content-wrapper" role="main">

    <!-- Section 1: All Telugu Movies (Unique, 5-col / 3-col / 2-col CSS Grid) -->
    <section class="row-section" id="telugu-collection" aria-label="All Telugu Movies">
      <div class="row-header">
        <h2 class="row-title">
          <span class="row-accent-icon">🎬</span> ALL TELUGU MOVIES
        </h2>
        <span class="row-subtitle">Complete Tollywood blockbusters, mass action &amp; new OTT releases ({len(TELUGU_MOVIES)} Movies)</span>
      </div>
      <div class="movies-grid-vertical">
{telugu_cards_html}
      </div>
    </section>

    <!-- Section 2: More South Indian Blockbusters (Tamil, Malayalam, Kannada) -->
    <section class="row-section" id="south-collection" aria-label="More South Indian Blockbusters">
      <div class="row-header">
        <h2 class="row-title">
          <span class="row-accent-icon">🌟</span> More South Indian Blockbusters
        </h2>
        <span class="row-subtitle">Acclaimed Tamil, Malayalam, and Kannada cinema ({len(OTHER_SOUTH_MOVIES)} Movies)</span>
      </div>
      <div class="movies-grid-vertical">
{other_south_cards_html}
      </div>
      <div class="explore-more-bar">
        <a href="movies.html" class="btn-explore-more">Explore All South Indian Movies &rsaquo;</a>
      </div>
    </section>

    <!-- Section 3: Browse By Category -->
    <section class="category-showcase-section" aria-label="Browse By Category">
      <div class="row-header">
        <h2 class="row-title">
          <span class="row-accent-icon">🗂</span> Browse By Category
        </h2>
      </div>
      <div class="category-cards-grid">
        <a href="action.html" class="category-feature-card">
          <div class="category-card-content">
            <span class="cat-icon">💥</span>
            <h3 class="cat-title">Action Cinema</h3>
            <p class="cat-desc">High-voltage mass hero entries, gritty fights &amp; thrills.</p>
            <span class="cat-badge">Explore Action &rsaquo;</span>
          </div>
        </a>
        <a href="thriller.html" class="category-feature-card">
          <div class="category-card-content">
            <span class="cat-icon">🔍</span>
            <h3 class="cat-title">Thriller &amp; Mystery</h3>
            <p class="cat-desc">Gripping whodunits, mind-bending suspense &amp; dark secrets.</p>
            <span class="cat-badge">Explore Thriller &rsaquo;</span>
          </div>
        </a>
        <a href="movie-vishwanath.html" class="category-feature-card">
          <div class="category-card-content">
            <span class="cat-icon">🎭</span>
            <h3 class="cat-title">Family Drama</h3>
            <p class="cat-desc">Multi-generational legacies, emotional sagas &amp; family bonds.</p>
            <span class="cat-badge">Explore Drama &rsaquo;</span>
          </div>
        </a>
        <a href="movies.html" class="category-feature-card">
          <div class="category-card-content">
            <span class="cat-icon">🎬</span>
            <h3 class="cat-title">All Movies Catalog</h3>
            <p class="cat-desc">Complete catalog of 31 authentic South Indian films.</p>
            <span class="cat-badge">Browse All &rsaquo;</span>
          </div>
        </a>
      </div>
    </section>

    <!-- Section 4: More Reasons to Join -->
    <section class="reasons-section" aria-label="More reasons to join">
      <div class="row-header">
        <h2 class="row-title">
          <span class="row-accent-icon">💎</span> More reasons to join
        </h2>
      </div>
      <div class="reasons-grid">
        <div class="reason-card">
          <div class="reason-icon-wrapper">
            <svg viewBox="0 0 24 24" width="36" height="36" fill="currentColor">
              <path d="M21 3H3c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h5v2h8v-2h5c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm0 14H3V5h18v12z"/>
            </svg>
          </div>
          <h3 class="reason-title">Enjoy on your TV</h3>
          <p class="reason-desc">Watch on smart TVs, PlayStation, Xbox, Chromecast, Apple TV, Blu-ray players and more.</p>
        </div>
        <div class="reason-card">
          <div class="reason-icon-wrapper">
            <svg viewBox="0 0 24 24" width="36" height="36" fill="currentColor">
              <path d="M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM17 13l-5 5-5-5h3V9h4v4h3z"/>
            </svg>
          </div>
          <h3 class="reason-title">Download shows offline</h3>
          <p class="reason-desc">Save your favourite movies easily and always have something exciting to watch.</p>
        </div>
        <div class="reason-card">
          <div class="reason-icon-wrapper">
            <svg viewBox="0 0 24 24" width="36" height="36" fill="currentColor">
              <path d="M17 1.01L7 1c-1.1 0-2 .9-2 2v18c0 1.1.9 2 2 2h10c1.1 0 2-.9 2-2V3c0-1.1-.9-1.99-2-1.99zM17 19H7V5h10v14z"/>
            </svg>
          </div>
          <h3 class="reason-title">Watch everywhere</h3>
          <p class="reason-desc">Stream unlimited South Indian movies on your phone, tablet, laptop, and TV.</p>
        </div>
        <div class="reason-card">
          <div class="reason-icon-wrapper">
            <svg viewBox="0 0 24 24" width="36" height="36" fill="currentColor">
              <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 14.5v-9l6 4.5-6 4.5z"/>
            </svg>
          </div>
          <h3 class="reason-title">Create profiles for kids</h3>
          <p class="reason-desc">Send kids on adventures with family-friendly cinema in a space made just for them.</p>
        </div>
      </div>
    </section>

    <!-- Section 5: Frequently Asked Questions -->
    <section class="faq-section" id="faq" aria-label="Frequently Asked Questions">
      <div class="row-header">
        <h2 class="row-title">
          <span class="row-accent-icon">❓</span> Frequently Asked Questions
        </h2>
      </div>
      <div class="faq-accordion-container">
        <details class="faq-item" open>
          <summary class="faq-summary">
            <span>What is Netflix South Indian Cinema?</span>
            <span class="faq-chevron" aria-hidden="true">+</span>
          </summary>
          <div class="faq-answer">
            <p>Netflix South Indian Cinema is a dedicated streaming platform offering unlimited access to blockbuster Telugu movies, Tamil thrillers, Malayalam suspense cinema, and Kannada epics with pristine picture quality and zero commercial interruptions.</p>
          </div>
        </details>

        <details class="faq-item">
          <summary class="faq-summary">
            <span>What Telugu movies are available to stream?</span>
            <span class="faq-chevron" aria-hidden="true">+</span>
          </summary>
          <div class="faq-answer">
            <p>Our Telugu catalog includes <em>The Paradise</em>, <em>Devara: Part 1</em>, <em>Kalki 2898 AD</em>, <em>Pushpa 2: The Rule</em>, <em>RRR</em>, <em>Salaar</em>, <em>Lucky Baskhar</em>, <em>Guntur Kaaram</em>, <em>Hanu-Man</em>, <em>Tillu Square</em>, <em>Saripodhaa Sanivaaram</em>, <em>Baahubali 2</em>, <em>Mathu Vadalara 2</em>, <em>Vishwanath &amp; Sons</em>, <em>Baththa</em>, and <em>Mandaadi</em>.</p>
          </div>
        </details>

        <details class="faq-item">
          <summary class="faq-summary">
            <span>How does the HTML5 Video Player work?</span>
            <span class="faq-chevron" aria-hidden="true">+</span>
          </summary>
          <div class="faq-answer">
            <p>Every movie card contains direct links to that specific movie's dedicated video player page. The video player runs natively in the browser using the semantic HTML5 <code>&lt;video controls&gt;</code> element with fullscreen, volume, seek, and autoplay support, playing a legally hosted MP4 video.</p>
          </div>
        </details>

        <details class="faq-item">
          <summary class="faq-summary">
            <span>Can I watch in my regional language with subtitles?</span>
            <span class="faq-chevron" aria-hidden="true">+</span>
          </summary>
          <div class="faq-answer">
            <p>Yes! All titles include authentic multi-audio tracks in Telugu, Tamil, Malayalam, Kannada, and English, along with multilingual closed captions and subtitles.</p>
          </div>
        </details>

        <details class="faq-item">
          <summary class="faq-summary">
            <span>How do I Sign In or Login?</span>
            <span class="faq-chevron" aria-hidden="true">+</span>
          </summary>
          <div class="faq-answer">
            <p>New users can register via the <strong>Sign In</strong> page by entering their Full Name, Email, and Password. Existing members can use the dedicated <strong>Login</strong> page. Once submitted, your profile name will be actively displayed at the top of the homepage.</p>
          </div>
        </details>
      </div>
    </section>

  </main>

{render_footer()}
</body>
</html>"""
    return html

def build_movies_page():
    all_cards = "\n".join([render_movie_card(m) for m in MOVIES])
    
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Browse all 31 Telugu, Tamil, Malayalam, and Kannada movies in the complete Netflix collection.">
  <title>All Movies – Netflix India</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="page-movies">
{render_nav('movies')}

  <header class="genre-header" style="background-image: linear-gradient(to bottom, rgba(20,20,20,0.6) 0%, rgba(20,20,20,0.95) 100%), url('images/hero-telugu-collage.jpg');">
    <div class="genre-header-content">
      <h1 class="genre-page-title">All South Indian Movies</h1>
      <p class="genre-page-desc">Explore the complete South Indian cinema collection. 31 curated blockbusters featuring Telugu mass action, Tamil psychological thrillers, and Malayalam mysteries.</p>
      
      <div class="genre-filter-bar">
        <a href="#all" class="filter-pill active">All Movies (31)</a>
        <a href="index.html#telugu-collection" class="filter-pill">Telugu Movies (16)</a>
        <a href="action.html" class="filter-pill">Action (15)</a>
        <a href="thriller.html" class="filter-pill">Thriller (16)</a>
      </div>
    </div>
  </header>

  <main class="content-wrapper" role="main" id="all">
    <section class="row-section">
      <div class="row-header">
        <h2 class="row-title">Complete 31-Movie Collection</h2>
        <span class="row-subtitle">Click any poster to view full synopsis, cast, and start playback</span>
      </div>
      <div class="movies-grid-vertical">
{all_cards}
      </div>
    </section>
  </main>

{render_footer()}
</body>
</html>"""

def build_genre_page(genre_key, title, desc, active_nav):
    genre_movies = [m for m in MOVIES if genre_key in m["genre_category"]]
    genre_cards = "\n".join([render_movie_card(m) for m in genre_movies])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{title} on Netflix India. Stream in Ultra HD 4K with Dolby Audio.">
  <title>{title} – Netflix India</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="page-genre">
{render_nav(active_nav)}

  <header class="genre-header" style="background-image: linear-gradient(to bottom, rgba(20,20,20,0.6) 0%, rgba(20,20,20,0.95) 100%), url('images/hero-telugu-collage.jpg');">
    <div class="genre-header-content">
      <div class="genre-badge-chip">CATEGORY SPOTLIGHT</div>
      <h1 class="genre-page-title">{title}</h1>
      <p class="genre-page-desc">{desc}</p>
    </div>
  </header>

  <main class="content-wrapper" role="main">
    <section class="row-section">
      <div class="row-header">
        <h2 class="row-title">Featured {title}</h2>
        <span class="row-subtitle">{len(genre_movies)} Movies Available</span>
      </div>
      <div class="movies-grid-vertical">
{genre_cards}
      </div>
    </section>
  </main>

{render_footer()}
</body>
</html>"""

def build_detail_page(item):
    type_label = "Movie"
    watch_button_label = "▶ Watch Movie"
    
    # "More Like This" recommendations strictly from other movies
    more_like_this = [m for m in MOVIES if m["id"] != item["id"]][:5]
    rec_cards = "\n".join([render_movie_card(m) for m in more_like_this])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{item['title']} ({item['year']}) on Netflix. {item['synopsis'][:140]}...">
  <title>{item['title']} ({item['year']}) – Netflix</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="page-detail">
{render_nav('movies')}

  <!-- Movie Details Hero Banner -->
  <section class="detail-hero" style="background-image: linear-gradient(to right, rgba(20,20,20,0.98) 30%, rgba(20,20,20,0.7) 70%, rgba(20,20,20,0.9) 100%), url('images/hero-telugu-collage.jpg');">
    <div class="detail-container">
      
      <!-- Poster Card (Clean without ranking numbers) -->
      <div class="detail-poster-col">
        <div class="poster-wrapper detail-poster-box">
          <span class="card-lang-chip">{item['lang_badge']}</span>
          <span class="card-badge-status">{item['badge_status']}</span>
          <img src="{item['poster']}" alt="{item['poster_alt']}" class="poster-img" width="340" height="510">
        </div>
      </div>

      <!-- Metadata & Info -->
      <div class="detail-info-col">
        <nav class="detail-breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a> &rsaquo; 
          <a href="movies.html">{type_label}</a> &rsaquo; 
          <span>{item['title']}</span>
        </nav>

        <div class="detail-badge-row">
          <span class="detail-ott-pill">STREAMING ON <strong>{item['ott_platform'].upper()}</strong></span>
          <span class="detail-type-pill">{type_label.upper()}</span>
        </div>

        <h1 class="detail-title">{item['title']}</h1>

        <div class="detail-meta-row">
          <span class="detail-match">{item['match']}</span>
          <span class="badge-box">{item['rating']}</span>
          <span class="detail-year">{item['year']}</span>
          <span class="detail-duration">{item['duration']}</span>
          <span class="badge-box">Ultra HD 4K</span>
          <span class="badge-box">Dolby Atmos</span>
        </div>

        <p class="detail-synopsis">{item['synopsis']}</p>

        <div class="detail-specs-grid">
          <div class="spec-item">
            <span class="spec-label">Starring:</span>
            <span class="spec-value">{item['cast']}</span>
          </div>
          <div class="spec-item">
            <span class="spec-label">Director:</span>
            <span class="spec-value">{item['director']}</span>
          </div>
          <div class="spec-item">
            <span class="spec-label">Genres:</span>
            <span class="spec-value">{item['genre']}</span>
          </div>
          <div class="spec-item">
            <span class="spec-label">Audio:</span>
            <span class="spec-value">{item['lang']} [Original], Tamil, Telugu, Hindi, English</span>
          </div>
          <div class="spec-item">
            <span class="spec-label">Subtitles:</span>
            <span class="spec-value">English [CC], Telugu, Tamil</span>
          </div>
          <div class="spec-item">
            <span class="spec-label">OTT Release:</span>
            <span class="spec-value">{item['ott_date']} ({item['ott_platform']})</span>
          </div>
        </div>

        <div class="detail-actions">
          <a href="watch-{item['id']}.html" class="btn-hero-play" aria-label="{watch_button_label}">
            <span class="hero-btn-icon">▶</span> {watch_button_label}
          </a>
          <a href="index.html#telugu-collection" class="btn-hero-info" aria-label="Browse More Movies">
            <span>🗂</span> Back to Telugu Movies
          </a>
        </div>
      </div>

    </div>
  </section>

  <!-- More Like This Section -->
  <main class="content-wrapper" role="main">
    <section class="row-section">
      <div class="row-header">
        <h2 class="row-title">More Like This</h2>
        <span class="row-subtitle">Related South Indian blockbusters</span>
      </div>
      <div class="movies-grid-vertical">
{rec_cards}
      </div>
    </section>
  </main>

{render_footer()}
</body>
</html>"""

def build_watch_page(item):
    queue_cards = "\n".join([
        f"""          <li class="watch-queue-item">
            <a href="{m['id']}.html" class="watch-queue-link">
              <div class="watch-queue-thumb">
                <img src="{m['poster']}" alt="{m['title']}" class="queue-poster" width="60" height="90">
              </div>
              <div class="watch-queue-info">
                <h4 class="queue-item-title">{m['title']}</h4>
                <span class="queue-item-meta">{m['lang']} &bull; {m['year']}</span>
                <span class="queue-item-ott">{m['ott_platform']}</span>
              </div>
            </a>
          </li>"""
        for m in MOVIES if m["id"] != item["id"]
    ][:8])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Now Playing: {item['title']} on Netflix Video Player. HTML5 Video with Fullscreen, Volume and Playback Controls.">
  <title>Now Playing: {item['title']} – Netflix Player</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="page-watch">
  
  <!-- Watch Player Header -->
  <header class="watch-nav-header">
    <a href="{item['id']}.html" class="watch-btn-back" aria-label="Exit player and return to {item['title']}">
      <span class="back-arrow">&larr;</span> Back to Movie Info
    </a>
    <div class="watch-title-block">
      <span class="watch-now-badge">NOW PLAYING</span>
      <h1 class="watch-title">{item['title']} ({item['year']})</h1>
    </div>
    <div class="watch-quality-pills">
      <span class="badge-box">4K Ultra HD</span>
      <span class="badge-box">Dolby Atmos</span>
    </div>
  </header>

  <!-- Video Player Main Viewport -->
  <main class="watch-main-layout" role="main">
    <div class="watch-video-container">
      <video class="netflix-video-element" controls autoplay preload="metadata" poster="{item['poster']}">
        <source src="videos/sample-movie.mp4" type="video/mp4">
        Your browser does not support the HTML5 video tag.
      </video>
    </div>

    <!-- Video Metadata and Queue Sidebar -->
    <div class="watch-info-sidebar">
      <div class="watch-info-card">
        <h2 class="watch-info-title">{item['title']}</h2>
        <div class="card-tags">
          <span class="card-match">{item['match']}</span>
          <span class="card-rating">{item['rating']}</span>
          <span class="card-year">{item['year']}</span>
          <span class="card-year">{item['duration']}</span>
        </div>
        <p class="watch-info-desc">
          {item['synopsis']}
        </p>
        <div class="watch-credits">
          <p><strong>Starring:</strong> {item['cast']}</p>
          <p><strong>Director:</strong> {item['director']}</p>
          <p><strong>Platform:</strong> {item['ott_platform']}</p>
        </div>
      </div>

      <!-- Up Next Queue -->
      <div class="watch-queue-section">
        <h3 class="watch-queue-heading">Up Next in Collection</h3>
        <ul class="watch-queue-list">
{queue_cards}
        </ul>
      </div>
    </div>
  </main>

</body>
</html>"""

def build_sign_in_page():
    return """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Sign In to Netflix to watch South Indian movies, blockbusters, and new releases.">
  <title>Netflix – Sign In</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="signin-page-body">
  <header class="signin-header-bar">
    <a href="index.html" class="brand-logo" aria-label="Netflix Home">
      <svg class="brand-logo-img" viewBox="0 0 111 30" width="130" height="34" aria-hidden="true" fill="#E50914">
        <path d="M105.062 14.28L111 30c-1.75-.25-3.499-.563-5.28-.845l-3.345-8.686-3.437 7.969c-1.687-.282-3.344-.376-5.031-.595l6.042-13.75-5.696-13.874h5.219l3.187 8.437 3.313-8.437h5.125L105.062 14.28zM90.47 0h4.563v26.156c-1.531-.156-3.062-.187-4.563-.25V0zm-8.812 4.125h-6.281V0h17.156v4.125h-6.312V25.5c-1.531-.094-3.031-.156-4.563-.187V4.125zm-15.063 7.844v8.188c1.875 0 3.781-.063 5.656-.125v4.062c-3.469.125-6.969.25-10.219.25V0h10.219v4.125h-5.656v7.844h5.656zm-17.531 9.406c1.875-.062 3.75-.156 5.625-.25v4.062c-3.438.188-6.938.313-10.188.375V0h4.563v21.375zm-12.75-10.125L42.22 0h-4.563v26.031c1.531.063 3.031.125 4.563.188V9.125l-5.625 16.906h3.938l5.719-15.813v15.938c1.531.094 3.031.156 4.563.219V0h-4.563l-5.938 11.25zM22.094 0v26.438c-1.531.093-3.031.187-4.563.312V4.125H11.25V0h10.844zM0 0h4.563v27.5c-1.531.156-3.031.312-4.563.469V0z"/>
      </svg>
    </a>
  </header>

  <main class="signin-wrapper-main" role="main">
    <div class="signin-card-box">
      <h1 class="signin-heading-main">Sign In</h1>
      <form class="signin-form-element" action="index.html" method="get">
        <div class="signin-field-group">
          <label for="name" class="signin-field-label">Full Name</label>
          <input type="text" class="signin-field-input" id="name" name="name" required placeholder="Enter your full name" minlength="2">
        </div>
        <div class="signin-field-group">
          <label for="email" class="signin-field-label">Email or Mobile Number</label>
          <input type="text" class="signin-field-input" id="email" name="email" required placeholder="Enter email or mobile number">
        </div>
        <div class="signin-field-group">
          <label for="password" class="signin-field-label">Password</label>
          <input type="password" class="signin-field-input" id="password" name="password" required placeholder="Enter your password">
        </div>
        <button type="submit" class="btn-signin-action">Sign In</button>
        <div class="signin-help-row">
          <label class="signin-remember-box">
            <input type="checkbox" checked>
            <span>Remember me</span>
          </label>
          <a href="#" class="signin-need-help-link">Need Help?</a>
        </div>
      </form>
      <div class="signin-switch-text">
        <p>Already have an account? <a href="login.html">Login</a>.</p>
      </div>
    </div>
  </main>

  <footer class="site-footer" style="background: rgba(0,0,0,0.85); border-top: 1px solid rgba(255,255,255,0.1);">
    <div class="footer-container">
      <p class="footer-call">Questions? Call 000-800-919-1694 (Toll-Free)</p>
      <p class="footer-copy">&copy; 2026 Netflix South Indian Cinema Clone. Built with 100% Pure HTML5 &amp; CSS3.</p>
    </div>
  </footer>
</body>
</html>"""

def build_login_page():
    return """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Login to your existing Netflix account to continue streaming South Indian movies.">
  <title>Netflix – Member Login</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="signin-page-body">
  <header class="signin-header-bar">
    <a href="index.html" class="brand-logo" aria-label="Netflix Home">
      <svg class="brand-logo-img" viewBox="0 0 111 30" width="130" height="34" aria-hidden="true" fill="#E50914">
        <path d="M105.062 14.28L111 30c-1.75-.25-3.499-.563-5.28-.845l-3.345-8.686-3.437 7.969c-1.687-.282-3.344-.376-5.031-.595l6.042-13.75-5.696-13.874h5.219l3.187 8.437 3.313-8.437h5.125L105.062 14.28zM90.47 0h4.563v26.156c-1.531-.156-3.062-.187-4.563-.25V0zm-8.812 4.125h-6.281V0h17.156v4.125h-6.312V25.5c-1.531-.094-3.031-.156-4.563-.187V4.125zm-15.063 7.844v8.188c1.875 0 3.781-.063 5.656-.125v4.062c-3.469.125-6.969.25-10.219.25V0h10.219v4.125h-5.656v7.844h5.656zm-17.531 9.406c1.875-.062 3.75-.156 5.625-.25v4.062c-3.438.188-6.938.313-10.188.375V0h4.563v21.375zm-12.75-10.125L42.22 0h-4.563v26.031c1.531.063 3.031.125 4.563.188V9.125l-5.625 16.906h3.938l5.719-15.813v15.938c1.531.094 3.031.156 4.563.219V0h-4.563l-5.938 11.25zM22.094 0v26.438c-1.531.093-3.031.187-4.563.312V4.125H11.25V0h10.844zM0 0h4.563v27.5c-1.531.156-3.031.312-4.563.469V0z"/>
      </svg>
    </a>
  </header>

  <main class="signin-wrapper-main" role="main">
    <div class="signin-card-box">
      <h1 class="signin-heading-main">Member Login</h1>
      <form class="signin-form-element" action="index.html#logged-in" method="get">
        <div class="signin-field-group">
          <label for="login-email" class="signin-field-label">Email or Mobile Number</label>
          <input type="text" class="signin-field-input" id="login-email" name="email" required placeholder="Enter registered email or mobile">
        </div>
        <div class="signin-field-group">
          <label for="login-password" class="signin-field-label">Password</label>
          <input type="password" class="signin-field-input" id="login-password" name="password" required placeholder="Enter your password">
        </div>
        <button type="submit" class="btn-signin-action">Login</button>
        <div class="signin-help-row">
          <label class="signin-remember-box">
            <input type="checkbox" checked>
            <span>Remember me</span>
          </label>
          <a href="#" class="signin-need-help-link">Need Help?</a>
        </div>
      </form>
      <div class="signin-switch-text">
        <p>New to Netflix? <a href="sign-in.html">Sign In / Register now</a>.</p>
      </div>
    </div>
  </main>

  <footer class="site-footer" style="background: rgba(0,0,0,0.85); border-top: 1px solid rgba(255,255,255,0.1);">
    <div class="footer-container">
      <p class="footer-call">Questions? Call 000-800-919-1694 (Toll-Free)</p>
      <p class="footer-copy">&copy; 2026 Netflix South Indian Cinema Clone. Built with 100% Pure HTML5 &amp; CSS3.</p>
    </div>
  </footer>
</body>
</html>"""

def main():
    print("Building Netflix Clone with ALL 31 Telugu & South Indian movies...")
    
    # 1. Generate index.html
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(build_index_page())
    print("[OK] Created index.html")

    # 2. Generate movies.html
    with open("movies.html", "w", encoding="utf-8") as f:
        f.write(build_movies_page())
    print("[OK] Created movies.html")

    # 3. Generate action.html
    with open("action.html", "w", encoding="utf-8") as f:
        f.write(build_genre_page("action", "Action Cinema", "High-octane mass action, heroic battles, and gritty underworld thrillers from the South Indian heartlands.", "action"))
    print("[OK] Created action.html")

    # 4. Generate thriller.html
    with open("thriller.html", "w", encoding="utf-8") as f:
        f.write(build_genre_page("thriller", "Thriller & Mystery", "Dark secrets, gripping psychological confrontations, and mystical pilgrimages that keep you on the edge.", "thriller"))
    print("[OK] Created thriller.html")

    # 5. Generate comedy.html (compatibility)
    with open("comedy.html", "w", encoding="utf-8") as f:
        f.write(build_genre_page("action", "South Indian Blockbusters", "Top-tier regional entertainment, action, and suspense.", "movies"))
    print("[OK] Created comedy.html (compatibility)")

    # 6. Generate sign-in.html & login.html
    with open("sign-in.html", "w", encoding="utf-8") as f:
        f.write(build_sign_in_page())
    print("[OK] Created sign-in.html")

    with open("login.html", "w", encoding="utf-8") as f:
        f.write(build_login_page())
    print("[OK] Created login.html")

    # 7. Generate dedicated detail and watch pages for all 31 movies
    for m in MOVIES:
        # Detail page
        detail_filename = f"{m['id']}.html"
        with open(detail_filename, "w", encoding="utf-8") as f:
            f.write(build_detail_page(m))
        # Watch page
        watch_filename = f"watch-{m['id']}.html"
        with open(watch_filename, "w", encoding="utf-8") as f:
            f.write(build_watch_page(m))
        print(f"[OK] Created {detail_filename} and {watch_filename} ({m['title']})")
    
    # Also create canonical movie-details.html and watch.html pointing to The Paradise
    paradise_movie = TITLE_LOOKUP["paradise"]
    with open("movie-details.html", "w", encoding="utf-8") as f:
        f.write(build_detail_page(paradise_movie))
    with open("watch.html", "w", encoding="utf-8") as f:
        f.write(build_watch_page(paradise_movie))
    print("[OK] Created movie-details.html and watch.html (canonical defaults)")

    # 8. Mirror everything to Netflix-Clone/
    os.makedirs("Netflix-Clone", exist_ok=True)
    html_files = [f for f in os.listdir(".") if f.endswith(".html")]
    for hf in html_files:
        shutil.copyfile(hf, os.path.join("Netflix-Clone", hf))
    print(f"[OK] Mirrored {len(html_files)} HTML pages into Netflix-Clone/")

    # Also mirror css/style.css to Netflix-Clone/css/style.css
    os.makedirs("Netflix-Clone/css", exist_ok=True)
    shutil.copyfile("css/style.css", "Netflix-Clone/css/style.css")
    print("[OK] Synced css/style.css to Netflix-Clone/css/style.css")

if __name__ == "__main__":
    main()
