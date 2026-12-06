# -*- coding: utf-8 -*-
"""
Build Complete Navigation Fix & Individual Movie Details Pages
- Fixes all footer navigation links to point to their real destinations
- Creates missing pages: ways-to-watch.html, terms-of-use.html, privacy.html, cookie-preferences.html, corporate-information.html, contact-us.html, speed-test.html, family-drama.html
- Creates/updates individual movie details pages with Left: Poster, Right: Movie Info (Title, Year, Lang, Genre, IMDb Rating, Duration, Director, Cast, Story, Languages, Watch Movie, Watch Trailer, Back to Movies)
- Responsive: Desktop Left-Right, Mobile: Poster first on top, Details below
- Pure HTML5 and CSS3 only (zero JS)
- Mirrors everything to Netflix-Clone/
"""

import os
import shutil

# Full verified movie catalog (31 movies)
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
        "imdb": None,
        "match": "98% Match",
        "synopsis": "An undercover operative infiltrates an exclusive, fortified underworld syndicate known only as The Paradise, uncovering a shadowy conspiracy that threatens national security.",
        "director": "Gautham Vasudev Menon",
        "cast": "Nani, Samantha Ruth Prabhu, Fahadh Faasil, Prakash Raj",
        "languages": "Telugu (Original), Tamil, Malayalam, Kannada, Hindi",
        "is_telugu": True
    },
    {
        "id": "devara",
        "title": "Devara: Part 1",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Action / Coastal Drama",
        "genre_category": ["action", "drama"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "LATEST OTT",
        "poster": "images/Devera1.jpeg",
        "poster_alt": "Devara: Part 1 Official Poster",
        "duration": "2h 58m",
        "rating": "U/A 16+",
        "imdb": "6.4/10",
        "match": "99% Match",
        "synopsis": "A fearless coastal chieftain fights to protect his treacherous seas and people from weapon smugglers and ruthless pirates, inspiring his gentle son to take up his legacy.",
        "director": "Koratala Siva",
        "cast": "N. T. Rama Rao Jr., Saif Ali Khan, Janhvi Kapoor, Prakash Raj",
        "languages": "Telugu (Original), Tamil, Malayalam, Kannada, Hindi",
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
        "imdb": "7.5/10",
        "match": "99% Match",
        "synopsis": "In a dystopian post-apocalyptic future, a legendary immortal warrior and an eccentric bounty hunter clash over the fate of an unborn divine child prophesied to save humanity.",
        "director": "Nag Ashwin",
        "cast": "Prabhas, Amitabh Bachchan, Kamal Haasan, Deepika Padukone, Disha Patani",
        "languages": "Telugu (Original), Tamil, Malayalam, Kannada, Hindi",
        "is_telugu": True
    },
    {
        "id": "pushpa2",
        "title": "Pushpa 2: The Rule",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Action / Mass Drama",
        "genre_category": ["action", "drama"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "BLOCKBUSTER",
        "poster": "images/Pushpa2.jpeg",
        "poster_alt": "Pushpa 2: The Rule Official Poster",
        "duration": "3h 20m",
        "rating": "U/A 16+",
        "imdb": "6.8/10",
        "match": "99% Match",
        "synopsis": "Pushpa Raj consolidates his rule over the red sandalwood syndicate, confronting SP Bhanwar Singh Shekhawat in an escalating clash of egos, power, and survival.",
        "director": "Sukumar",
        "cast": "Allu Arjun, Rashmika Mandanna, Fahadh Faasil, Sunil",
        "languages": "Telugu (Original), Tamil, Malayalam, Kannada, Hindi",
        "is_telugu": True
    },
    {
        "id": "rrr",
        "title": "RRR",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2022",
        "genre": "Period Action / Epic Drama",
        "genre_category": ["action", "drama"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "OSCAR WINNER",
        "poster": "images/RRR.jpeg",
        "poster_alt": "RRR Official Telugu Poster",
        "duration": "3h 07m",
        "rating": "U/A 16+",
        "imdb": "7.8/10",
        "match": "99% Match",
        "synopsis": "A fearless tribal guardian and an ambitious colonial police officer forge a legendary friendship before discovering their opposing secret missions in 1920s British-occupied India.",
        "director": "S. S. Rajamouli",
        "cast": "N. T. Rama Rao Jr., Ram Charan, Ajay Devgn, Alia Bhatt, Shriya Saran",
        "languages": "Telugu (Original), Tamil, Malayalam, Kannada, Hindi, English",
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
        "imdb": "6.5/10",
        "match": "97% Match",
        "synopsis": "In the lawless, heavily fortified city-state of Khansaar, an exiled warrior returns with unstoppable fury to uphold a sacred promise and help his childhood friend seize the throne.",
        "director": "Prashanth Neel",
        "cast": "Prabhas, Prithviraj Sukumaran, Shruti Haasan, Jagapathi Babu, Bobby Simha",
        "languages": "Telugu (Original), Tamil, Malayalam, Kannada, Hindi",
        "is_telugu": True
    },
    {
        "id": "luckybaskhar",
        "title": "Lucky Baskhar",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Financial Crime / Drama Thriller",
        "genre_category": ["thriller", "drama"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "BLOCKBUSTER",
        "poster": "images/Lucky Bhaskar.jpeg",
        "poster_alt": "Lucky Baskhar Official Poster",
        "duration": "2h 30m",
        "rating": "U/A 13+",
        "imdb": "8.0/10",
        "match": "98% Match",
        "synopsis": "A modest middle-class bank cashier entangles himself in high-risk financial schemes and stock manipulations in 1990s Bombay to provide an extravagant life for his family.",
        "director": "Venky Atluri",
        "cast": "Dulquer Salmaan, Meenakshi Chaudhary, Ramki, Maanasa Choudhary",
        "languages": "Telugu (Original), Tamil, Malayalam, Kannada, Hindi",
        "is_telugu": True
    },
    {
        "id": "gunturkaaram",
        "title": "Guntur Kaaram",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Action / Family Mass Entertainer",
        "genre_category": ["action", "drama"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "POPULAR",
        "poster": "images/Gunturu Karam.jpeg",
        "poster_alt": "Guntur Kaaram Official Poster",
        "duration": "2h 39m",
        "rating": "U/A 13+",
        "imdb": "5.4/10",
        "match": "95% Match",
        "synopsis": "An estranged son navigates spicy political rivalries, treacherous family secrets, and maternal bonds in the chilli-trading capital of Guntur.",
        "director": "Trivikram Srinivas",
        "cast": "Mahesh Babu, Sreeleela, Meenakshi Chaudhary, Ramya Krishna, Prakash Raj",
        "languages": "Telugu (Original), Tamil, Malayalam, Kannada, Hindi",
        "is_telugu": True
    },
    {
        "id": "hanuman",
        "title": "Hanu-Man",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Mythological Superhero / Action",
        "genre_category": ["action"],
        "ott_platform": "ZEE5",
        "ott_date": "Stream Now",
        "badge_status": "GLOBAL HIT",
        "poster": "images/hanuman.jpeg",
        "poster_alt": "Hanu-Man Official Poster",
        "duration": "2h 38m",
        "rating": "U/A 13+",
        "imdb": "7.8/10",
        "match": "98% Match",
        "synopsis": "In the mythical village of Anjanadri, a petty thief stumbles upon an ancient gemstone granting him the divine powers of Lord Hanuman to defend his people.",
        "director": "Prasanth Varma",
        "cast": "Teja Sajja, Amritha Aiyer, Varalaxmi Sarathkumar, Vinay Rai, Samuthirakani",
        "languages": "Telugu (Original), Tamil, Malayalam, Kannada, Hindi",
        "is_telugu": True
    },
    {
        "id": "tillusquare",
        "title": "Tillu Square",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Romantic Comedy / Crime Caper",
        "genre_category": ["thriller"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "SUPER HIT",
        "poster": "images/Tillu square2.jpeg",
        "poster_alt": "Tillu Square Official Poster",
        "duration": "2h 05m",
        "rating": "U/A 16+",
        "imdb": "6.8/10",
        "match": "96% Match",
        "synopsis": "Flamboyant DJ Tillu gets sucked into another outrageous, high-stakes undercover espionage operation when an alluring woman draws him into crossfire.",
        "director": "Mallik Ram",
        "cast": "Siddu Jonnalagadda, Anupama Parameswaran, Muralidhar Goud",
        "languages": "Telugu (Original), Tamil, Malayalam, Kannada, Hindi",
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
        "ott_date": "Stream Now",
        "badge_status": "CRITIC'S CHOICE",
        "poster": "images/Saipodha sanivaram1.jpg",
        "poster_alt": "Saripodhaa Sanivaaram Official Poster",
        "duration": "2h 54m",
        "rating": "U/A 16+",
        "imdb": "7.0/10",
        "match": "97% Match",
        "synopsis": "A man conditioned by his mother to channel his anger on only one day a week battles a sadistic police inspector terrorizing an innocent township.",
        "director": "Vivek Athreya",
        "cast": "Nani, S. J. Suryah, Priyanka Mohan, Abhirami",
        "languages": "Telugu (Original), Tamil, Malayalam, Kannada, Hindi",
        "is_telugu": True
    },
    {
        "id": "baahubali2",
        "title": "Baahubali 2: The Conclusion",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2017",
        "genre": "Historical Epic / Action Drama",
        "genre_category": ["action", "drama"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "ALL TIME HIT",
        "poster": "images/Bahubali2.jpeg",
        "poster_alt": "Baahubali 2: The Conclusion Official Poster",
        "duration": "2h 47m",
        "rating": "U/A 16+",
        "imdb": "8.2/10",
        "match": "99% Match",
        "synopsis": "Shiva discovers his royal Mahishmati heritage and wages war against the tyrannical king Bhallaladeva to avenge his father Amarendra Baahubali.",
        "director": "S. S. Rajamouli",
        "cast": "Prabhas, Rana Daggubati, Anushka Shetty, Tamannaah Bhatia, Ramya Krishna",
        "languages": "Telugu (Original), Tamil, Malayalam, Kannada, Hindi",
        "is_telugu": True
    },
    {
        "id": "mathuvadalara2",
        "title": "Mathu Vadalara 2",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Comedy Thriller / Crime Caper",
        "genre_category": ["thriller"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "COMEDY HIT",
        "poster": "images/Matthu vadalaara2.jpeg",
        "poster_alt": "Mathu Vadalara 2 Official Poster",
        "duration": "2h 19m",
        "rating": "U/A 16+",
        "imdb": "7.2/10",
        "match": "95% Match",
        "synopsis": "Two former delivery agents now drafted into an undercover anti-corruption unit find themselves framed for a high-profile kidnap murder.",
        "director": "Ritesh Rana",
        "cast": "Sri Simha Koduri, Satya, Faria Abdullah, Vennela Kishore",
        "languages": "Telugu (Original), Tamil, Kannada, Malayalam",
        "is_telugu": True
    },
    {
        "id": "vishwanath",
        "title": "Vishwanath & Sons",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Family Drama / Emotional Saga",
        "genre_category": ["drama"],
        "ott_platform": "Prime Video",
        "ott_date": "Latest OTT Release",
        "badge_status": "MUST WATCH",
        "poster": "images/Viswanatn and sons.jpg",
        "poster_alt": "Vishwanath & Sons Official Telugu Poster",
        "duration": "2h 32m",
        "rating": "U/A 13+",
        "imdb": None,
        "match": "96% Match",
        "synopsis": "An evocative family saga chronicling generational tensions, traditional textile craftsmanship, and resilient love within the historic Vishwanath household.",
        "director": "Srikanth Addala",
        "cast": "Venkatesh Daggubati, Prakash Raj, Revathi, Sharwanand",
        "languages": "Telugu (Original), Tamil, Malayalam, Kannada",
        "is_telugu": True
    },
    {
        "id": "baththa",
        "title": "Baththa",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Rural Action / Emotional Drama",
        "genre_category": ["action", "drama"],
        "ott_platform": "Netflix",
        "ott_date": "Latest OTT Release",
        "badge_status": "NEW",
        "poster": "images/baththa.jpg",
        "poster_alt": "Baththa Official Movie Poster",
        "duration": "2h 25m",
        "rating": "U/A 16+",
        "imdb": None,
        "match": "94% Match",
        "synopsis": "A fiercely loyal village protector rises against feudal landlords and corrupt timber mafias to safeguard his ancestral community.",
        "director": "Shiva Nirvana",
        "cast": "Vijay Deverakonda, Sai Pallavi, Jagapathi Babu",
        "languages": "Telugu (Original), Tamil, Kannada",
        "is_telugu": True
    },
    {
        "id": "mandaadi",
        "title": "Mandaadi",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Coastal Adventure / Survival Drama",
        "genre_category": ["action", "drama"],
        "ott_platform": "Aha",
        "ott_date": "Latest OTT Release",
        "badge_status": "NEW",
        "poster": "images/Mandaadi1.jpeg",
        "poster_alt": "Mandaadi Official Movie Poster",
        "duration": "2h 36m",
        "rating": "U/A 13+",
        "imdb": None,
        "match": "95% Match",
        "synopsis": "A resilient young fisherman leads his maritime crew into untamed waters to rescue abducted village sailors and reclaim deep-sea fishing rights.",
        "director": "Chandu Mondeti",
        "cast": "Naga Chaitanya, Sai Pallavi, Kishore",
        "languages": "Telugu (Original), Tamil, Kannada",
        "is_telugu": True
    },

    # OTHER SOUTH INDIAN CINEMA (15 Movies)
    {
        "id": "akka",
        "title": "Akka",
        "lang": "Tamil",
        "lang_badge": "TAMIL",
        "year": "2024",
        "genre": "Psychological Thriller / Drama",
        "genre_category": ["thriller", "drama"],
        "ott_platform": "Netflix",
        "ott_date": "Latest OTT Release",
        "badge_status": "NEW",
        "poster": "images/Akka.jpg",
        "poster_alt": "Akka Tamil Movie Official Poster",
        "duration": "2h 18m",
        "rating": "U/A 16+",
        "imdb": None,
        "match": "95% Match",
        "synopsis": "A formidable elder sister defends her younger siblings against an intricate criminal syndicate in Chennai, uncovering shocking betrayals.",
        "director": "Sudha Kongara",
        "cast": "Keerthy Suresh, Radhika Apte, Nassar",
        "languages": "Tamil (Original), Telugu, Malayalam, Kannada",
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
        "duration": "2h 28m",
        "rating": "U/A 13+",
        "imdb": None,
        "match": "94% Match",
        "synopsis": "A group of pilgrims on an austere mountain trek encounter supernatural events and life-altering moral tests that test their faith and redemption.",
        "director": "Karthik Subbaraj",
        "cast": "Dhanush, Aishwarya Rajesh, Samuthirakani",
        "languages": "Tamil (Original), Telugu, Malayalam, Kannada",
        "is_telugu": False
    },
    {
        "id": "amaran",
        "title": "Amaran",
        "lang": "Tamil",
        "lang_badge": "TAMIL",
        "year": "2024",
        "genre": "Biographical War / Action Drama",
        "genre_category": ["action", "drama"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "BLOCKBUSTER",
        "poster": "images/amaran.jpg",
        "poster_alt": "Amaran Official Tamil Poster",
        "duration": "2h 49m",
        "rating": "U/A 16+",
        "imdb": "8.2/10",
        "match": "99% Match",
        "synopsis": "The inspiring true story of Major Mukund Varadarajan and his valorous counter-insurgency operations in Kashmir with the 44 Rashtriya Rifles.",
        "director": "Rajkumar Periasamy",
        "cast": "Sivakarthikeyan, Sai Pallavi, Bhuvan Arora, Rahul Bose",
        "languages": "Tamil (Original), Telugu, Malayalam, Kannada, Hindi",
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
        "imdb": "6.1/10",
        "match": "96% Match",
        "synopsis": "An elite anti-terrorist hostage rescue operative is brought out of retirement when his past sins re-emerge in the form of a lethal rogue operative.",
        "director": "Venkat Prabhu",
        "cast": "Vijay, Prashanth, Prabhu Deva, Sneha, Mohan",
        "languages": "Tamil (Original), Telugu, Malayalam, Kannada, Hindi",
        "is_telugu": False
    },
    {
        "id": "jailer",
        "title": "Jailer",
        "lang": "Tamil",
        "lang_badge": "TAMIL",
        "year": "2023",
        "genre": "Action / Dark Comedy Drama",
        "genre_category": ["action", "thriller"],
        "ott_platform": "Prime Video",
        "ott_date": "Stream Now",
        "badge_status": "BLOCKBUSTER",
        "poster": "images/Jailer1.jpeg",
        "poster_alt": "Jailer Official Movie Poster",
        "duration": "2h 48m",
        "rating": "U/A 16+",
        "imdb": "7.1/10",
        "match": "98% Match",
        "synopsis": "A retired prison warden living a peaceful retired life unleashes ruthless undercover connections to avenge his fallen police officer son.",
        "director": "Nelson Dilipkumar",
        "cast": "Rajinikanth, Vinayakan, Ramya Krishna, Vasanth Ravi, Mohanlal, Shiva Rajkumar",
        "languages": "Tamil (Original), Telugu, Malayalam, Kannada, Hindi",
        "is_telugu": False
    },
    {
        "id": "leo",
        "title": "Leo",
        "lang": "Tamil",
        "lang_badge": "TAMIL",
        "year": "2023",
        "genre": "Neo-Noir Action / Crime Thriller",
        "genre_category": ["action", "thriller"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "BLOCKBUSTER",
        "poster": "images/Leo.jpg",
        "poster_alt": "Leo Official Tamil Poster",
        "duration": "2h 44m",
        "rating": "A (18+)",
        "imdb": "7.2/10",
        "match": "98% Match",
        "synopsis": "A gentle café owner in Himachal Pradesh is pulled into a bloody confrontation when dangerous gangsters mistake him for a dead crime lord.",
        "director": "Lokesh Kanagaraj",
        "cast": "Vijay, Sanjay Dutt, Arjun Sarja, Trisha Krishnan, Gautham Vasudev Menon",
        "languages": "Tamil (Original), Telugu, Malayalam, Kannada, Hindi",
        "is_telugu": False
    },
    {
        "id": "maharaja",
        "title": "Maharaja",
        "lang": "Tamil",
        "lang_badge": "TAMIL",
        "year": "2024",
        "genre": "Non-Linear Action / Revenge Thriller",
        "genre_category": ["action", "thriller"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "CRITIC'S PICK",
        "poster": "images/Maharaja1.jpeg",
        "poster_alt": "Maharaja Official Poster",
        "duration": "2h 21m",
        "rating": "U/A 16+",
        "imdb": "8.5/10",
        "match": "99% Match",
        "synopsis": "A humble barber files a police report alleging his missing dustbin was stolen, slowly unraveling a gripping trail of revenge and past tragedy.",
        "director": "Nithilan Saminathan",
        "cast": "Vijay Sethupathi, Anurag Kashyap, Mamta Mohandas, Natty",
        "languages": "Tamil (Original), Telugu, Malayalam, Kannada, Hindi",
        "is_telugu": False
    },
    {
        "id": "vettaiyan",
        "title": "Vettaiyan",
        "lang": "Tamil",
        "lang_badge": "TAMIL",
        "year": "2024",
        "genre": "Action / Crime Investigation Drama",
        "genre_category": ["action", "thriller"],
        "ott_platform": "Prime Video",
        "ott_date": "Stream Now",
        "badge_status": "MEGA HIT",
        "poster": "images/Vettaiyan.jpeg",
        "poster_alt": "Vettaiyan Official Poster",
        "duration": "2h 43m",
        "rating": "U/A 16+",
        "imdb": "6.4/10",
        "match": "96% Match",
        "synopsis": "A celebrated encounter specialist IPS officer faces judicial scrutiny and ethical reckonings after an investigation uncovers systemic corruption.",
        "director": "T. J. Gnanavel",
        "cast": "Rajinikanth, Amitabh Bachchan, Fahadh Faasil, Rana Daggubati, Manju Warrier",
        "languages": "Tamil (Original), Telugu, Malayalam, Kannada, Hindi",
        "is_telugu": False
    },
    {
        "id": "dorothy",
        "title": "Dorothy",
        "lang": "Tamil",
        "lang_badge": "TAMIL",
        "year": "2024",
        "genre": "Supernatural Mystery / Thriller",
        "genre_category": ["thriller"],
        "ott_platform": "Aha",
        "ott_date": "Latest OTT Release",
        "badge_status": "NEW",
        "poster": "images/Dorothy1.jpg",
        "poster_alt": "Dorothy Official Movie Poster",
        "duration": "2h 14m",
        "rating": "U/A 16+",
        "imdb": None,
        "match": "94% Match",
        "synopsis": "An investigative journalist investigates chilling disappearances inside a secluded colonial tea plantation plagued by an unsolved curse.",
        "director": "Ram Kumar",
        "cast": "Nayanthara, Vijay Sethupathi, Yogi Babu",
        "languages": "Tamil (Original), Telugu, Malayalam",
        "is_telugu": False
    },
    {
        "id": "aavesham",
        "title": "Aavesham",
        "lang": "Malayalam",
        "lang_badge": "MALAYALAM",
        "year": "2024",
        "genre": "Action Comedy / Gangster Masala",
        "genre_category": ["action"],
        "ott_platform": "Prime Video",
        "ott_date": "Stream Now",
        "badge_status": "BLOCKBUSTER",
        "poster": "images/Aavesham.jpeg",
        "poster_alt": "Aavesham Official Malayalam Poster",
        "duration": "2h 38m",
        "rating": "U/A 16+",
        "imdb": "7.9/10",
        "match": "98% Match",
        "synopsis": "Three engineering students in Bangalore seeking protection from college bullies befriend Ranga, an eccentric local gangster with a golden heart.",
        "director": "Jithu Madhavan",
        "cast": "Fahadh Faasil, Hipzster, Mithun Jai Shankar, Roshan Shanavas",
        "languages": "Malayalam (Original), Telugu, Tamil, Kannada, Hindi",
        "is_telugu": False
    },
    {
        "id": "bramayugam",
        "title": "Bramayugam",
        "lang": "Malayalam",
        "lang_badge": "MALAYALAM",
        "year": "2024",
        "genre": "Period Folk Horror / Psychological Mystery",
        "genre_category": ["thriller"],
        "ott_platform": "Sony LIV",
        "ott_date": "Stream Now",
        "badge_status": "CRITIC'S PICK",
        "poster": "images/Bhramayugam.jpeg",
        "poster_alt": "Bramayugam Official Poster",
        "duration": "2h 19m",
        "rating": "U/A 16+",
        "imdb": "7.8/10",
        "match": "98% Match",
        "synopsis": "Set in 17th-century Malabar, a fugitive court singer seeks shelter in a decaying feudal manor ruled by an unsettling patriarch with sinister powers.",
        "director": "Rahul Sadasivan",
        "cast": "Mammootty, Arjun Ashokan, Sidharth Bharathan",
        "languages": "Malayalam (Original), Telugu, Tamil, Kannada, Hindi",
        "is_telugu": False
    },
    {
        "id": "manjummelboys",
        "title": "Manjummel Boys",
        "lang": "Malayalam",
        "lang_badge": "MALAYALAM",
        "year": "2024",
        "genre": "Survival Thriller / Adventure Drama",
        "genre_category": ["thriller", "drama"],
        "ott_platform": "JioHotstar",
        "ott_date": "Stream Now",
        "badge_status": "ALL TIME HIT",
        "poster": "images/Manjumal Boys.jpeg",
        "poster_alt": "Manjummel Boys Official Poster",
        "duration": "2h 15m",
        "rating": "U",
        "imdb": "8.3/10",
        "match": "99% Match",
        "synopsis": "A group of close-knit friends from Kochi embark on a daring rescue mission when their friend falls into the treacherous Guna Cave in Kodaikanal.",
        "director": "Chidambaram",
        "cast": "Soubin Shahir, Sreenath Bhasi, Balu Varghese, Ganapathi",
        "languages": "Malayalam (Original), Telugu, Tamil, Kannada, Hindi",
        "is_telugu": False
    },
    {
        "id": "premalu",
        "title": "Premalu",
        "lang": "Malayalam",
        "lang_badge": "MALAYALAM",
        "year": "2024",
        "genre": "Romantic Comedy / Coming-of-Age",
        "genre_category": ["drama"],
        "ott_platform": "JioHotstar",
        "ott_date": "Stream Now",
        "badge_status": "BLOCKBUSTER",
        "poster": "images/Premalu1.jpeg",
        "poster_alt": "Premalu Official Poster",
        "duration": "2h 36m",
        "rating": "U",
        "imdb": "7.8/10",
        "match": "97% Match",
        "synopsis": "A carefree Kerala graduate relocates to Hyderabad for GATE coaching and falls head over heels for a vivacious software engineer.",
        "director": "Girish A. D.",
        "cast": "Naslen K. Gafoor, Mamitha Baiju, Shyam Mohan, Sangeeth Prathap",
        "languages": "Malayalam (Original), Telugu, Tamil, Hindi",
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
        "badge_status": "SUPER HIT",
        "poster": "images/Bhageera.jpeg",
        "poster_alt": "Bagheera Official Poster",
        "duration": "2h 38m",
        "rating": "U/A 16+",
        "imdb": "7.1/10",
        "match": "96% Match",
        "synopsis": "An idealistic police officer dons a masked vigilante persona by night to deliver brutal justice against criminals shielded by bureaucracy.",
        "director": "D. Suri",
        "cast": "Sriimurali, Rukmini Vasanth, Prakash Raj, Achyuth Kumar",
        "languages": "Kannada (Original), Telugu, Tamil, Malayalam, Hindi",
        "is_telugu": False
    },
    {
        "id": "kgf2",
        "title": "K.G.F: Chapter 2",
        "lang": "Kannada",
        "lang_badge": "KANNADA",
        "year": "2022",
        "genre": "Period Mass Action / Crime Epic",
        "genre_category": ["action", "drama"],
        "ott_platform": "Prime Video",
        "ott_date": "Stream Now",
        "badge_status": "HISTORIC HIT",
        "poster": "images/Kgf2.jpeg",
        "poster_alt": "K.G.F: Chapter 2 Official Poster",
        "duration": "2h 48m",
        "rating": "U/A 16+",
        "imdb": "8.2/10",
        "match": "99% Match",
        "synopsis": "Rocky establishes an unassailable empire at the Kolar Gold Fields, facing off against ruthless adversary Adheera and Prime Minister Ramika Sen.",
        "director": "Prashanth Neel",
        "cast": "Yash, Sanjay Dutt, Raveena Tandon, Srinidhi Shetty, Prakash Raj",
        "languages": "Kannada (Original), Telugu, Tamil, Malayalam, Hindi",
        "is_telugu": False
    }
]

TELUGU_MOVIES = [m for m in MOVIES if m["is_telugu"]]
OTHER_MOVIES = [m for m in MOVIES if not m["is_telugu"]]
ACTION_MOVIES = [m for m in MOVIES if "action" in m["genre_category"]]
THRILLER_MOVIES = [m for m in MOVIES if "thriller" in m["genre_category"]]
DRAMA_MOVIES = [m for m in MOVIES if "drama" in m["genre_category"]]

def render_nav(active_page="home"):
    return f"""  <div id="logged-in"></div>
  <header class="site-header" role="banner">
    <div class="nav-container">
      <div class="nav-left">
        <a href="index.html" class="brand-logo" aria-label="Netflix Home">
          <img src="images/netflix-logo.png" alt="Netflix" class="brand-logo-img" width="120" height="34">
        </a>
        <nav class="nav-menu" aria-label="Main Navigation">
          <ul class="nav-links">
            <li class="nav-item"><a href="index.html" class="nav-link {'active' if active_page == 'home' else ''}">Home</a></li>
            <li class="nav-item"><a href="index.html#latest-ott" class="nav-link">Latest OTT Releases</a></li>
            <li class="nav-item"><a href="movies.html" class="nav-link {'active' if active_page == 'movies' else ''}">All Movies</a></li>
            <li class="nav-item"><a href="action.html" class="nav-link {'active' if active_page == 'action' else ''}">Action</a></li>
            <li class="nav-item"><a href="thriller.html" class="nav-link {'active' if active_page == 'thriller' else ''}">Thriller</a></li>
            <li class="nav-item"><a href="family-drama.html" class="nav-link {'active' if active_page == 'drama' else ''}">Family Drama</a></li>
          </ul>
        </nav>
      </div>
      <div class="nav-right">
        <span class="locale-pill" style="font-size:0.85rem; color:#ccc; border:1px solid #555; padding:4px 10px; border-radius:4px;">🌐 English &#9662;</span>
        <a href="login.html" class="btn-login-link">Login</a>
        <a href="sign-in.html" class="btn-signin" aria-label="Sign In to Netflix">Sign In</a>
        <div class="user-profile-badge">
          <span class="user-avatar-icon">👤</span>
          <span class="user-greeting-text">Welcome, <strong class="user-display-name">Member</strong></span>
          <a href="index.html" class="btn-signout" title="Sign Out">Sign Out</a>
        </div>
      </div>
    </div>
  </header>"""

def render_footer():
    """Exact 16 requested footer links mapped to their dedicated pages"""
    return """  <footer class="site-footer" role="contentinfo">
    <div class="footer-container">
      <p class="footer-call">Questions? Call <a href="tel:0008009191694" class="footer-phone">000-800-919-1694</a> (Toll-Free)</p>
      <div class="footer-grid">
        <ul class="footer-links-col">
          <li><a href="index.html#faq">FAQ</a></li>
          <li><a href="index.html#latest-ott">Latest OTT Releases</a></li>
          <li><a href="movies.html">All Movies</a></li>
          <li><a href="action.html">Action Cinema</a></li>
        </ul>
        <ul class="footer-links-col">
          <li><a href="thriller.html">Thriller &amp; Mystery</a></li>
          <li><a href="family-drama.html">Family Drama</a></li>
          <li><a href="watch.html">Video Player</a></li>
          <li><a href="login.html">Account Login</a></li>
        </ul>
        <ul class="footer-links-col">
          <li><a href="sign-in.html">Sign In / Register</a></li>
          <li><a href="ways-to-watch.html">Ways to Watch</a></li>
          <li><a href="terms-of-use.html">Terms of Use</a></li>
          <li><a href="privacy.html">Privacy Policy</a></li>
        </ul>
        <ul class="footer-links-col">
          <li><a href="cookie-preferences.html">Cookie Preferences</a></li>
          <li><a href="corporate-information.html">Corporate Information</a></li>
          <li><a href="contact-us.html">Contact Us</a></li>
          <li><a href="speed-test.html">Speed Test</a></li>
        </ul>
      </div>
      <div class="footer-locale">
        <span class="locale-label">🌐 Language: <strong>English (India) • తెలుగు • தமிழ் • മലയാളം • ಕನ್ನಡ</strong></span>
      </div>
      <p class="footer-copy">&copy; 2026 Netflix India South Indian Cinema Clone. Built strictly with 100% Pure HTML5 &amp; CSS3. All posters, videos, and media are used for educational presentation.</p>
    </div>
  </footer>"""

def render_movie_card(item):
    """Renders a movie card in the vertical grid"""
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

def build_detail_page(item):
    """
    Renders Individual Movie Details Page matching user instructions:
    LEFT: Large movie poster, proper dimensions, rounded corners, subtle shadow & border
    RIGHT: Title, Year, Language, Genre, IMDb Rating, Duration, Director, Cast, Description/Story, Available Languages, Watch Movie button, Watch Trailer button, Back to Movies button
    Responsive: Desktop Left-Right, Mobile: Poster first on top, Details below
    """
    imdb_badge_html = f'<span class="detail-meta-chip detail-imdb">★ IMDb {item["imdb"]}</span>' if item.get("imdb") else ""
    duration_chip = f'<span class="detail-meta-chip detail-duration">{item["duration"]}</span>' if item.get("duration") else ""
    
    # "More Like This" recommendations from other catalog movies
    more_like_this = [m for m in MOVIES if m["id"] != item["id"]][:5]
    rec_cards = "\n".join([render_movie_card(m) for m in more_like_this])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{item['title']} ({item['year']}) on Netflix South Indian Cinema. {item['synopsis'][:140]}...">
  <title>{item['title']} ({item['year']}) – Netflix Details</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="page-detail">
{render_nav('movies')}

  <main class="detail-main-wrapper" role="main">
    <div class="detail-container">
      
      <!-- LEFT SIDE: Large Movie Poster -->
      <aside class="detail-poster-col" aria-label="Movie Poster">
        <div class="detail-poster-card">
          <span class="detail-poster-lang-chip">{item['lang_badge']}</span>
          <span class="detail-poster-badge-status">{item['badge_status']}</span>
          <img src="{item['poster']}" alt="{item['poster_alt']}" class="detail-poster-img" width="360" height="540">
        </div>
      </aside>

      <!-- RIGHT SIDE: Movie Information -->
      <article class="detail-info-col" aria-label="Movie Details">
        <nav class="detail-breadcrumb" aria-label="Breadcrumb">
          <a href="index.html">Home</a> &rsaquo; 
          <a href="movies.html">All Movies</a> &rsaquo; 
          <span>{item['title']}</span>
        </nav>

        <div class="detail-platform-pill">
          <span>STREAMING ON <strong>{item['ott_platform'].upper()}</strong></span>
          <span class="detail-ott-date">• {item['ott_date']}</span>
        </div>

        <h1 class="detail-title">{item['title']}</h1>

        <div class="detail-metadata-bar">
          <span class="detail-meta-chip detail-year">{item['year']}</span>
          <span class="detail-meta-chip detail-rating">{item['rating']}</span>
          {imdb_badge_html}
          {duration_chip}
          <span class="detail-meta-chip detail-quality">Ultra HD 4K</span>
          <span class="detail-meta-chip detail-audio-badge">Dolby Atmos</span>
        </div>

        <div class="detail-synopsis-box">
          <h2 class="detail-synopsis-heading">Storyline</h2>
          <p class="detail-synopsis-text">{item['synopsis']}</p>
        </div>

        <dl class="detail-info-specs">
          <div class="spec-row">
            <dt class="spec-term">Language:</dt>
            <dd class="spec-desc">{item['lang']} (Original)</dd>
          </div>
          <div class="spec-row">
            <dt class="spec-term">Genre:</dt>
            <dd class="spec-desc">{item['genre']}</dd>
          </div>
          <div class="spec-row">
            <dt class="spec-term">Director:</dt>
            <dd class="spec-desc">{item['director']}</dd>
          </div>
          <div class="spec-row">
            <dt class="spec-term">Cast:</dt>
            <dd class="spec-desc">{item['cast']}</dd>
          </div>
          <div class="spec-row">
            <dt class="spec-term">Available Languages:</dt>
            <dd class="spec-desc">{item['languages']}</dd>
          </div>
        </dl>

        <!-- Action Buttons -->
        <div class="detail-action-buttons">
          <a href="watch-{item['id']}.html" class="btn-detail-watch" aria-label="Watch Movie {item['title']}">
            <span class="btn-icon">▶</span> Watch Movie
          </a>
          <a href="watch-{item['id']}.html#trailer" class="btn-detail-trailer" aria-label="Watch Trailer for {item['title']}">
            <span class="btn-icon">🎬</span> Watch Trailer
          </a>
          <a href="movies.html" class="btn-detail-back" aria-label="Back to Movies Catalog">
            <span class="btn-icon">⬅</span> Back to Movies
          </a>
        </div>
      </article>

    </div>

    <!-- Related / More Like This Section -->
    <section class="detail-related-section" aria-label="More Like This">
      <div class="row-header">
        <h2 class="row-title">More Like This</h2>
        <span class="row-subtitle">More authentic South Indian blockbusters you may enjoy</span>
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
    """Renders HTML5 Video Player Page"""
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
  <main class="watch-main-layout" role="main" id="trailer">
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

{render_footer()}
</body>
</html>"""

def build_index_page():
    telugu_cards = "\n".join([render_movie_card(m) for m in TELUGU_MOVIES])
    other_cards = "\n".join([render_movie_card(m) for m in OTHER_MOVIES])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="All Telugu Movies in One Place. Stream the biggest Tollywood blockbusters, new OTT releases, and South Indian cinema in pure 4K Ultra HD.">
  <title>Netflix South Indian Cinema – All Telugu Movies in One Place</title>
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

    <!-- Section 1: All Telugu Movies & Latest OTT Releases -->
    <div id="latest-ott"></div>
    <section class="row-section" id="telugu-collection" aria-label="All Telugu Movies">
      <div class="row-header">
        <h2 class="row-title">
          <span class="row-accent-icon">🎬</span> ALL TELUGU MOVIES
        </h2>
        <span class="row-subtitle">Complete Tollywood blockbusters, mass action &amp; new OTT releases (16 Movies)</span>
      </div>
      <div class="movies-grid-vertical">
{telugu_cards}
      </div>
    </section>

    <!-- Section 2: South Indian Cinema Showcase -->
    <section class="row-section" id="south-collection" aria-label="More South Indian Blockbusters">
      <div class="row-header">
        <h2 class="row-title">
          <span class="row-accent-icon">⭐</span> SOUTH INDIAN CINEMA SHOWCASE
        </h2>
        <span class="row-subtitle">Acclaimed Tamil, Malayalam, and Kannada cinema (15 Movies)</span>
      </div>
      <div class="movies-grid-vertical">
{other_cards}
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
        <a href="family-drama.html" class="category-feature-card">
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

def build_category_page(cat_id, cat_title, cat_desc, movies_list):
    cards_html = "\n".join([render_movie_card(m) for m in movies_list])
    
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{cat_title} on Netflix South Indian Cinema. {cat_desc}">
  <title>{cat_title} – Netflix South Indian Cinema</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="page-{cat_id}">
{render_nav(cat_id)}

  <header class="genre-header" style="background-image: linear-gradient(to bottom, rgba(20,20,20,0.6) 0%, rgba(20,20,20,0.95) 100%), url('images/hero-telugu-collage.jpg');">
    <div class="genre-header-content">
      <h1 class="genre-page-title">{cat_title}</h1>
      <p class="genre-page-desc">{cat_desc}</p>
      
      <div class="genre-filter-bar">
        <a href="movies.html" class="filter-pill {'active' if cat_id == 'movies' else ''}">All Movies (31)</a>
        <a href="index.html#telugu-collection" class="filter-pill">Telugu Movies (16)</a>
        <a href="action.html" class="filter-pill {'active' if cat_id == 'action' else ''}">Action (15)</a>
        <a href="thriller.html" class="filter-pill {'active' if cat_id == 'thriller' else ''}">Thriller (16)</a>
        <a href="family-drama.html" class="filter-pill {'active' if cat_id == 'drama' else ''}">Family Drama ({len(DRAMA_MOVIES)})</a>
      </div>
    </div>
  </header>

  <main class="content-wrapper" role="main">
    <section class="row-section">
      <div class="row-header">
        <h2 class="row-title">{cat_title} Collection ({len(movies_list)} Titles)</h2>
        <span class="row-subtitle">Click any movie poster to open its individual movie details page</span>
      </div>
      <div class="movies-grid-vertical">
{cards_html}
      </div>
    </section>
  </main>

{render_footer()}
</body>
</html>"""

def build_ways_to_watch_page():
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Ways to Watch Netflix South Indian Cinema across all your favourite devices: Smart TVs, Mobile, Tablets, Computers and Game Consoles.">
  <title>Ways to Watch – Netflix South Indian Cinema</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="page-static-info">
{render_nav()}

  <main class="static-info-wrapper" role="main">
    <header class="static-info-header">
      <span class="static-info-badge">Supported Devices</span>
      <h1 class="static-info-title">Ways to Watch Netflix South Indian Cinema</h1>
      <p class="static-info-subtitle">Watch anywhere, anytime. Stream unlimited South Indian blockbusters in 4K Ultra HD on your phone, tablet, laptop, smart TV, or game console.</p>
    </header>

    <div class="static-info-card">
      <h2>1. Watch on Any Screen in Full Fidelity</h2>
      <p>Netflix South Indian Cinema delivers seamless streaming with native HTML5 video performance, adaptive bitrate compatibility, and multi-channel Dolby Atmos audio support across modern browsers and smart operating systems.</p>
      
      <div class="static-devices-grid">
        <div class="static-device-item">
          <span class="static-device-icon">📺</span>
          <h3 class="static-device-title">Smart TVs</h3>
          <p class="static-device-desc">Samsung Tizen, LG webOS, Sony Bravia, Android TV, Fire TV Stick &amp; Apple TV 4K.</p>
        </div>
        <div class="static-device-item">
          <span class="static-device-icon">📱</span>
          <h3 class="static-device-title">Smartphones &amp; Tablets</h3>
          <p class="static-device-desc">iPhone, iPad, Android phones and tablets with responsive touch video controls.</p>
        </div>
        <div class="static-device-item">
          <span class="static-device-icon">💻</span>
          <h3 class="static-device-title">Computers &amp; Laptops</h3>
          <p class="static-device-desc">Chrome, Microsoft Edge, Firefox, and Safari on Windows, macOS, and Linux.</p>
        </div>
        <div class="static-device-item">
          <span class="static-device-icon">🎮</span>
          <h3 class="static-device-title">Gaming Consoles</h3>
          <p class="static-device-desc">PlayStation 5, PlayStation 4, Xbox Series X/S, and Airtel Xstream Set-Top Boxes.</p>
        </div>
      </div>
    </div>

    <div class="static-info-card">
      <h2>2. Ultra HD 4K &amp; Audio Capabilities</h2>
      <p>Experience pristine visual clarity and immersive audio engineered for cinematic playback:</p>
      <ul>
        <li><strong>Ultra HD 4K Resolution:</strong> Crisp, sharp images for every South Indian action set-piece.</li>
        <li><strong>Multilingual Audio Tracks:</strong> Authentic regional audio in Telugu, Tamil, Malayalam, Kannada, and Hindi.</li>
        <li><strong>Closed Captions &amp; Subtitles:</strong> High-contrast subtitles in English, Telugu, and Tamil.</li>
      </ul>
    </div>

    <div class="static-info-cta">
      <a href="movies.html" class="btn-hero-play">▶ Start Watching Now</a>
      <a href="speed-test.html" class="btn-hero-info">Check Your Speed</a>
    </div>
  </main>

{render_footer()}
</body>
</html>"""

def build_terms_of_use_page():
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Terms of Use for Netflix South Indian Cinema Clone. Pure HTML5 and CSS3 educational presentation.">
  <title>Terms of Use – Netflix South Indian Cinema</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="page-static-info">
{render_nav()}

  <main class="static-info-wrapper" role="main">
    <header class="static-info-header">
      <span class="static-info-badge">Legal Documentation</span>
      <h1 class="static-info-title">Terms of Use</h1>
      <p class="static-info-subtitle">Please review the terms and conditions governing access to this Netflix-inspired South Indian Cinema streaming platform.</p>
    </header>

    <div class="static-info-card">
      <h2>1. Educational Presentation &amp; Architecture</h2>
      <p>This website is an engineering demonstration crafted strictly with <strong>100% Pure HTML5 and CSS3</strong>. No client-side JavaScript, third-party frameworks, cookies, tracking pixels, or external API endpoints are utilized in the construction or operation of this website.</p>
    </div>

    <div class="static-info-card">
      <h2>2. Permitted Use of Streaming Content</h2>
      <p>All movie titles, posters, descriptions, and media files featured within the 31-movie collection are utilized strictly for UI/UX demonstration, technical portfolio presentation, and educational review under recognized fair use guidelines.</p>
      <ul>
        <li>Video playback is served natively using public domain and legally accessible sample MP4 assets.</li>
        <li>Movie intellectual property remains the exclusive copyright of their respective producers and studios.</li>
        <li>Commercial resale, unauthorized broadcasting, or redistributing media files from this project is prohibited.</li>
      </ul>
    </div>

    <div class="static-info-card">
      <h2>3. Member Accounts &amp; Privacy</h2>
      <p>The Sign In and Login forms provided on this platform are client-side simulations. Member names entered during registration are rendered locally in the navigation bar and are not transmitted to any remote database.</p>
    </div>

    <div class="static-info-cta">
      <a href="index.html" class="btn-hero-play">Back to Homepage</a>
      <a href="privacy.html" class="btn-hero-info">Read Privacy Policy</a>
    </div>
  </main>

{render_footer()}
</body>
</html>"""

def build_privacy_page():
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Privacy Policy for Netflix South Indian Cinema. Zero tracking guarantee and pure HTML5 client-side security.">
  <title>Privacy Policy – Netflix South Indian Cinema</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="page-static-info">
{render_nav()}

  <main class="static-info-wrapper" role="main">
    <header class="static-info-header">
      <span class="static-info-badge">Data Protection</span>
      <h1 class="static-info-title">Privacy Policy</h1>
      <p class="static-info-subtitle">We are committed to user privacy. Our 100% Pure HTML5 and CSS3 architecture guarantees zero tracking and client-side independence.</p>
    </header>

    <div class="static-info-card">
      <h2>1. Zero Tracking Guarantee</h2>
      <p>Netflix South Indian Cinema operates entirely without trackers, telemetry, analytics beacons, or third-party marketing tags. We do not monitor your browsing patterns or share data with ad brokers.</p>
    </div>

    <div class="static-info-card">
      <h2>2. Information Handled Locally</h2>
      <p>When you fill in the Full Name, Email, or Password fields on our Sign In or Login forms:</p>
      <ul>
        <li>All input data is processed strictly in your local browser runtime.</li>
        <li>No credentials are stored in external databases or transmitted across unencrypted web sockets.</li>
        <li>Your profile name display is rendered using pure CSS target pseudo-classes.</li>
      </ul>
    </div>

    <div class="static-info-card">
      <h2>3. Video Streaming Security</h2>
      <p>Video playback executes through the browser's native HTML5 <code>&lt;video controls&gt;</code> element, loading legal local video files without digital rights management (DRM) invasive spyware or fingerprinting scripts.</p>
    </div>

    <div class="static-info-cta">
      <a href="movies.html" class="btn-hero-play">Browse All Movies</a>
      <a href="cookie-preferences.html" class="btn-hero-info">Cookie Preferences</a>
    </div>
  </main>

{render_footer()}
</body>
</html>"""

def build_cookie_preferences_page():
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Cookie Preferences on Netflix South Indian Cinema. Transparency and control over your browser storage.">
  <title>Cookie Preferences – Netflix South Indian Cinema</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="page-static-info">
{render_nav()}

  <main class="static-info-wrapper" role="main">
    <header class="static-info-header">
      <span class="static-info-badge">Storage Transparency</span>
      <h1 class="static-info-title">Cookie Preferences</h1>
      <p class="static-info-subtitle">Netflix South Indian Cinema uses strictly zero tracking cookies. Review our cookie configuration details below.</p>
    </header>

    <div class="static-info-card">
      <h2>1. Essential Functional Elements</h2>
      <p><strong>Status: Always Active</strong></p>
      <p>Essential components enable standard web navigation, CSS styling rules, responsive layout grids, and HTML5 video playback controls. These do not store personal identifying records.</p>
    </div>

    <div class="static-info-card">
      <h2>2. Performance &amp; Analytics Cookies</h2>
      <p><strong>Status: Disabled by Architecture</strong></p>
      <p>Because this platform uses 100% Pure HTML5 and CSS3 without JavaScript, performance analytics and telemetry trackers are completely absent from our source code.</p>
    </div>

    <div class="static-info-card">
      <h2>3. Marketing &amp; Advertising Trackers</h2>
      <p><strong>Status: Disabled by Architecture</strong></p>
      <p>We do not partner with third-party ad exchanges or behavioral tracking networks. You will never encounter cross-site tracking or retargeting advertisements.</p>
    </div>

    <div class="static-info-cta">
      <a href="index.html" class="btn-hero-play">Save Preferences &amp; Continue</a>
      <a href="privacy.html" class="btn-hero-info">Privacy Details</a>
    </div>
  </main>

{render_footer()}
</body>
</html>"""

def build_corporate_information_page():
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Corporate Information for Netflix South Indian Cinema. Technical architecture, mission and cinema dedication.">
  <title>Corporate Information – Netflix South Indian Cinema</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="page-static-info">
{render_nav()}

  <main class="static-info-wrapper" role="main">
    <header class="static-info-header">
      <span class="static-info-badge">Corporate Profile</span>
      <h1 class="static-info-title">Corporate Information</h1>
      <p class="static-info-subtitle">Dedicated to celebrating the cinematic excellence, cultural heritage, and storytelling mastery of South Indian cinema.</p>
    </header>

    <div class="static-info-card">
      <h2>1. Platform Mission &amp; Regional Focus</h2>
      <p>Netflix South Indian Cinema is designed to provide cinema enthusiasts worldwide with a dedicated portal for Telugu (Tollywood), Tamil (Kollywood), Malayalam (Mollywood), and Kannada (Sandalwood) film industries.</p>
      <ul>
        <li><strong>16 Telugu Titles:</strong> Tollywood blockbusters from S. S. Rajamouli, Sukumar, Nag Ashwin, and Koratala Siva.</li>
        <li><strong>15 South Indian Masterpieces:</strong> Critically acclaimed films starring Rajinikanth, Vijay, Fahadh Faasil, Mammootty, Yash, and Sivakarthikeyan.</li>
      </ul>
    </div>

    <div class="static-info-card">
      <h2>2. Engineering Standards</h2>
      <p>This implementation was engineered under strict software guidelines:</p>
      <ul>
        <li><strong>Pure Semantic HTML5:</strong> Accessible document structures, ARIA labels, and valid section landmarks.</li>
        <li><strong>Advanced CSS3:</strong> Modern CSS Grid, Flexbox, CSS Custom Properties, and responsive media queries.</li>
        <li><strong>Zero JS Frameworks:</strong> Sub-second load times with native browser video streaming.</li>
      </ul>
    </div>

    <div class="static-info-cta">
      <a href="movies.html" class="btn-hero-play">Explore Movie Catalog</a>
      <a href="contact-us.html" class="btn-hero-info">Contact Support</a>
    </div>
  </main>

{render_footer()}
</body>
</html>"""

def build_contact_us_page():
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Contact Netflix South Indian Cinema customer support. Toll-free helpline, FAQ and self-service help center.">
  <title>Contact Us – Netflix South Indian Cinema</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="page-static-info">
{render_nav()}

  <main class="static-info-wrapper" role="main">
    <header class="static-info-header">
      <span class="static-info-badge">Customer Support</span>
      <h1 class="static-info-title">Contact Customer Care</h1>
      <p class="static-info-subtitle">We are here to help you enjoy an uninterrupted streaming experience for all your favourite South Indian movies.</p>
    </header>

    <div class="static-info-card">
      <h2>1. Direct Toll-Free Helpline</h2>
      <p>Speak directly with our dedicated customer care team in your preferred regional language (Telugu, Tamil, Malayalam, Kannada, or English):</p>
      <p style="font-size: 1.4rem; font-weight: 800; color: #E50914; margin: 12px 0;">
        📞 Call: <a href="tel:0008009191694" style="color: #E50914; text-decoration: underline;">000-800-919-1694</a> (Toll-Free)
      </p>
      <p>Operating Hours: 24 hours a day, 7 days a week.</p>
    </div>

    <div class="static-info-card">
      <h2>2. Instant Self-Service Resources</h2>
      <p>Find immediate answers to common questions about movie playback, audio tracks, and registration:</p>
      <ul>
        <li>❓ <a href="index.html#faq" style="color: #ffffff; text-decoration: underline;">Frequently Asked Questions (FAQ)</a></li>
        <li>🎬 <a href="movies.html" style="color: #ffffff; text-decoration: underline;">Browse Complete Movie Catalog</a></li>
        <li>📺 <a href="ways-to-watch.html" style="color: #ffffff; text-decoration: underline;">Supported Devices &amp; Ways to Watch</a></li>
        <li>⚡ <a href="speed-test.html" style="color: #ffffff; text-decoration: underline;">Internet Speed Test Guide</a></li>
        <li>👤 <a href="sign-in.html" style="color: #ffffff; text-decoration: underline;">Sign In or Create Account</a></li>
      </ul>
    </div>

    <div class="static-info-cta">
      <a href="index.html#faq" class="btn-hero-play">Visit FAQ Section</a>
      <a href="movies.html" class="btn-hero-info">Browse Catalog</a>
    </div>
  </main>

{render_footer()}
</body>
</html>"""

def build_speed_test_page():
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Check your internet streaming speed and recommended bandwidth for Netflix South Indian Cinema in 4K Ultra HD and HD.">
  <title>Internet Speed Test – Netflix South Indian Cinema</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="page-static-info">
{render_nav()}

  <main class="static-info-wrapper" role="main">
    <header class="static-info-header">
      <span class="static-info-badge">Playback Optimization</span>
      <h1 class="static-info-title">Internet Speed Recommendations</h1>
      <p class="static-info-subtitle">Check your broadband, mobile, or Wi-Fi connection speed requirements to stream South Indian movies in crystal-clear quality without buffering.</p>
    </header>

    <div class="static-info-card">
      <h2>1. Recommended Download Speeds per Stream</h2>
      <p>For smooth video playback with native HTML5 acceleration, we recommend the following minimum connection speeds:</p>
      
      <table class="static-speed-table">
        <thead>
          <tr>
            <th>Resolution Quality</th>
            <th>Recommended Speed</th>
            <th>Best Suited For</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Standard Definition (SD 480p)</strong></td>
            <td>3.0 Megabits per second</td>
            <td>Mobile devices on 4G cellular networks</td>
          </tr>
          <tr>
            <td><strong>High Definition (HD 720p / 1080p)</strong></td>
            <td>5.0 Megabits per second</td>
            <td>Laptops, tablets, and desktop computers</td>
          </tr>
          <tr>
            <td><strong>4K Ultra HD &amp; Dolby Atmos</strong></td>
            <td>15.0 to 25.0 Megabits per second</td>
            <td>Smart 4K TVs and home theater setups</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="static-info-card">
      <h2>2. Tips for Improving Playback Speed</h2>
      <ul>
        <li>Connect your Smart TV or streaming device using an Ethernet cable rather than 2.4 GHz Wi-Fi.</li>
        <li>Pause large background downloads, cloud backups, or torrent clients while streaming.</li>
        <li>Restart your home Wi-Fi router if you experience intermittent video buffering.</li>
      </ul>
    </div>

    <div class="static-info-cta">
      <a href="watch.html" class="btn-hero-play">▶ Test Video Player Now</a>
      <a href="movies.html" class="btn-hero-info">Explore All Movies</a>
    </div>
  </main>

{render_footer()}
</body>
</html>"""

def build_signin_page():
    return f"""<!DOCTYPE html>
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
      <img src="images/netflix-logo.png" alt="Netflix" class="brand-logo-img" width="130" height="36">
    </a>
  </header>

  <main class="signin-wrapper-main" role="main">
    <div class="signin-card-box">
      <h1 class="signin-heading-main">Sign In</h1>
      <form class="signin-form-element" action="index.html#logged-in" method="get">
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
        <p style="margin-top: 14px;"><a href="index.html" class="return-home-link" style="color: #b3b3b3; text-decoration: none; font-size: 0.9rem;">&larr; Return to Home Page</a></p>
      </div>
    </div>
  </main>

{render_footer()}
</body>
</html>"""

def build_login_page():
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Login to your existing Netflix South Indian Cinema account.">
  <title>Netflix – Account Login</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="signin-page-body">
  <header class="signin-header-bar">
    <a href="index.html" class="brand-logo" aria-label="Netflix Home">
      <img src="images/netflix-logo.png" alt="Netflix" class="brand-logo-img" width="130" height="36">
    </a>
  </header>

  <main class="signin-wrapper-main" role="main">
    <div class="signin-card-box">
      <h1 class="signin-heading-main">Account Login</h1>
      <form class="signin-form-element" action="index.html#logged-in" method="get">
        <div class="signin-field-group">
          <label for="login-email" class="signin-field-label">Registered Email or Mobile</label>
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
        <p>New to Netflix? <a href="sign-in.html">Sign up now</a>.</p>
        <p style="margin-top: 14px;"><a href="index.html" class="return-home-link" style="color: #b3b3b3; text-decoration: none; font-size: 0.9rem;">&larr; Return to Home Page</a></p>
      </div>
    </div>
  </main>

{render_footer()}
</body>
</html>"""

def main():
    print(f"Building Netflix South Indian Cinema Clone...")
    print(f"Total Movies: {len(MOVIES)} | Telugu: {len(TELUGU_MOVIES)} | Other South: {len(OTHER_MOVIES)}")

    # 1. Main Navigation and Category pages
    home_page_content = build_index_page()
    pages = {
        "index.html": home_page_content,
        "home.html": home_page_content,
        "default.html": home_page_content,
        "main.html": home_page_content,
        "movies.html": build_category_page("movies", "All South Indian Movies", "Explore the complete South Indian cinema collection. 31 curated blockbusters featuring Telugu mass action, Tamil psychological thrillers, and Malayalam mysteries.", MOVIES),
        "action.html": build_category_page("action", "Action Cinema", "High-voltage action blockbusters, historic war epics, and coastal mass thrillers from South India.", ACTION_MOVIES),
        "thriller.html": build_category_page("thriller", "Thriller &amp; Mystery Cinema", "Gripping psychological thrillers, mind-bending crime capers, and suspense mysteries.", THRILLER_MOVIES),
        "family-drama.html": build_category_page("drama", "Family Drama Cinema", "Multi-generational legacies, emotional sagas, and family bonds across South Indian cinema.", DRAMA_MOVIES),
        "comedy.html": build_category_page("thriller", "Comedy &amp; Caper Cinema", "Comedy capers, laugh-out-loud mass entertainers, and witty adventures.", THRILLER_MOVIES),
        "sign-in.html": build_signin_page(),
        "login.html": build_login_page(),
        "ways-to-watch.html": build_ways_to_watch_page(),
        "terms-of-use.html": build_terms_of_use_page(),
        "privacy.html": build_privacy_page(),
        "cookie-preferences.html": build_cookie_preferences_page(),
        "corporate-information.html": build_corporate_information_page(),
        "contact-us.html": build_contact_us_page(),
        "speed-test.html": build_speed_test_page(),
    }

    # 2. Write main pages
    for filename, content in pages.items():
        with open(filename, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"[OK] Created {filename}")

    # 3. Write individual movie details & watch player pages
    for m in MOVIES:
        detail_content = build_detail_page(m)
        watch_content = build_watch_page(m)

        # Write {id}.html
        with open(f"{m['id']}.html", "w", encoding="utf-8") as f:
            f.write(detail_content)

        # Also write movie-{id}.html for full backward compatibility
        with open(f"movie-{m['id']}.html", "w", encoding="utf-8") as f:
            f.write(detail_content)

        # Write watch-{id}.html
        with open(f"watch-{m['id']}.html", "w", encoding="utf-8") as f:
            f.write(watch_content)

        print(f"[OK] Generated {m['id']}.html, movie-{m['id']}.html & watch-{m['id']}.html ({m['title']})")

    # Canonical default detail and watch pages
    featured = MOVIES[0]
    with open("movie-details.html", "w", encoding="utf-8") as f:
        f.write(build_detail_page(featured))
    with open("watch.html", "w", encoding="utf-8") as f:
        f.write(build_watch_page(featured))
    print("[OK] Created canonical movie-details.html and watch.html")

    # 4. Mirror all HTML pages to Netflix-Clone/
    os.makedirs("Netflix-Clone", exist_ok=True)
    html_files = [f for f in os.listdir(".") if f.endswith(".html")]
    for hf in html_files:
        shutil.copy2(hf, os.path.join("Netflix-Clone", hf))
    print(f"[OK] Mirrored {len(html_files)} HTML pages into Netflix-Clone/")

    # 5. Mirror CSS and assets
    os.makedirs("Netflix-Clone/css", exist_ok=True)
    shutil.copy2("css/style.css", "Netflix-Clone/css/style.css")
    print("[OK] Synced css/style.css to Netflix-Clone/css/style.css")

    if os.path.exists("videos"):
        os.makedirs("Netflix-Clone/videos", exist_ok=True)
        for vf in os.listdir("videos"):
            shutil.copy2(os.path.join("videos", vf), os.path.join("Netflix-Clone/videos", vf))
        print("[OK] Synced videos/ to Netflix-Clone/videos/")

if __name__ == "__main__":
    main()
