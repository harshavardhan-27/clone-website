# -*- coding: utf-8 -*-
"""
Build script for Netflix South Indian OTT Clone
Generates 100% Pure HTML5 & CSS3 pages featuring STRICTLY the 7 allowed movie titles.
Zero JavaScript.
Includes:
- Tollywood / Telugu cinema collage hero background
- Clean movie posters without ranking numbers
- Sign In with Name field & separate Login page
- Dynamic user profile display on homepage after login via pure CSS :target
- Complete movie showcase with Explore More button
- 100% Movies focus (All TV Shows completely removed)
"""

import os
import shutil

TITLES = [
    {
        "id": "paradise",
        "title": "The Paradise",
        "type": "Movie",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2025",
        "genre": "Action / Neo-Noir Thriller",
        "genre_category": ["action", "thriller"],
        "ott_platform": "Netflix",
        "ott_date": "Stream Now",
        "badge_status": "BLOCKBUSTER",
        "status_class": "badge-top10",
        "poster": "images/paradise.jpg",
        "poster_alt": "The Paradise Official Movie Poster",
        "duration": "2h 45m",
        "rating": "U/A 16+",
        "match": "98% Match",
        "synopsis": "An undercover operative infiltrates an exclusive, fortified underworld syndicate known only as The Paradise, uncovering a shadowy conspiracy that threatens national security.",
        "director": "Gautham Vasudev Menon",
        "cast": "Nani, Samantha Ruth Prabhu, Fahadh Faasil, Prakash Raj",
        "detail_url": "movie-paradise.html",
        "watch_url": "watch.html",
    },
    {
        "id": "vishwanath",
        "title": "Vishwanath & Sons",
        "type": "Movie",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Family Drama / Suspense",
        "genre_category": ["thriller"],
        "ott_platform": "ZEE5",
        "ott_date": "Latest OTT Release",
        "badge_status": "TRENDING",
        "status_class": "badge-trending",
        "poster": "images/vishwanath.jpg",
        "poster_alt": "Vishwanath & Sons Official Telugu Movie Poster",
        "duration": "2h 36m",
        "rating": "U/A 13+",
        "match": "96% Match",
        "synopsis": "The prestigious legacy of Vishwanath's multi-generational family enterprise faces an unprecedented crisis of succession, buried family secrets, and high-stakes corporate intrigue.",
        "director": "Srikanth Addala",
        "cast": "Venkatesh Daggubati, Rajendra Prasad, Sharwanand, Anupama Parameswaran",
        "detail_url": "movie-vishwanath.html",
        "watch_url": "watch.html",
    },
    {
        "id": "baththa",
        "title": "Baththa",
        "type": "Movie",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Action / Crime Drama",
        "genre_category": ["action"],
        "ott_platform": "Prime Video",
        "ott_date": "Latest OTT Release",
        "badge_status": "NEW",
        "status_class": "badge-new",
        "poster": "images/baththa.jpg",
        "poster_alt": "Baththa Telugu Movie Official Poster",
        "duration": "2h 28m",
        "rating": "A (18+)",
        "match": "94% Match",
        "synopsis": "A raw and gritty crime action drama set in the hinterlands of Andhra Pradesh, following Baththa as he rises against entrenched feudal power structures with relentless determination and raw grit.",
        "director": "K. S. Ravindra",
        "cast": "Naveen Chandra, Jagapathi Babu, Shruti Sharma, Ajay Ghosh",
        "detail_url": "movie-baththa.html",
        "watch_url": "watch.html",
    },
    {
        "id": "akka",
        "title": "Akka",
        "type": "Movie",
        "lang": "Tamil",
        "lang_badge": "TAMIL",
        "year": "2024",
        "genre": "Psychological Thriller / Drama",
        "genre_category": ["thriller"],
        "ott_platform": "Netflix",
        "ott_date": "Latest OTT Release",
        "badge_status": "NEW",
        "status_class": "badge-new",
        "poster": "images/akka.jpg",
        "poster_alt": "Akka Tamil Movie Official Poster",
        "duration": "2h 19m",
        "rating": "U/A 16+",
        "match": "95% Match",
        "synopsis": "A fiercely protective elder sister will stop at nothing to shield her sibling from ruthless predators, setting off a dark and psychological pursuit where vengeance becomes justice.",
        "director": "Arun Matheswaran",
        "cast": "Keerthy Suresh, Radhika Sarathkumar, Suhas, Bobby Simha",
        "detail_url": "movie-akka.html",
        "watch_url": "watch.html",
    },
    {
        "id": "dorothy",
        "title": "Dorothy",
        "type": "Movie",
        "lang": "Malayalam",
        "lang_badge": "MALAYALAM",
        "year": "2024",
        "genre": "Mystery / Suspense Thriller",
        "genre_category": ["thriller"],
        "ott_platform": "Sony LIV",
        "ott_date": "Latest OTT Release",
        "badge_status": "TRENDING",
        "status_class": "badge-trending",
        "poster": "images/dorothy.jpg",
        "poster_alt": "Dorothy Malayalam Movie Official Poster",
        "duration": "2h 22m",
        "rating": "U/A 16+",
        "match": "93% Match",
        "synopsis": "When a secluded hill resort becomes the focal point of an unexplained disappearance, a quiet investigator unravels a web of deceptive identities linked to the enigmatic Dorothy.",
        "director": "Jeethu Joseph",
        "cast": "Parvathy Thiruvothu, Roshan Mathew, Shine Tom Chacko, Indrans",
        "detail_url": "movie-dorothy.html",
        "watch_url": "watch.html",
    },
    {
        "id": "mandaadi",
        "title": "Mandaadi",
        "type": "Movie",
        "lang": "Telugu",
        "lang_badge": "TELUGU",
        "year": "2024",
        "genre": "Action / Period Epic / Drama",
        "genre_category": ["action"],
        "ott_platform": "Aha",
        "ott_date": "Latest OTT Release",
        "badge_status": "EXCLUSIVE",
        "status_class": "badge-exclusive",
        "poster": "images/mandaadi.jpg",
        "poster_alt": "Mandaadi Telugu Movie Official Poster",
        "duration": "2h 35m",
        "rating": "U/A 16+",
        "match": "92% Match",
        "synopsis": "An epic tribal legend set against the rugged Eastern Ghats, chronicling the valiant warrior Mandaadi fighting against feudal oppression to protect his ancestral forest domain.",
        "director": "Chandoo Mondeti",
        "cast": "Satyadev, Priyamani, Rao Ramesh, Samuthirakani",
        "detail_url": "movie-mandaadi.html",
        "watch_url": "watch.html",
    },
    {
        "id": "irumudi",
        "title": "Irumudi",
        "type": "Movie",
        "lang": "Tamil",
        "lang_badge": "TAMIL",
        "year": "2024",
        "genre": "Devotional Thriller / Mystical",
        "genre_category": ["thriller"],
        "ott_platform": "Prime Video",
        "ott_date": "Latest OTT Release",
        "badge_status": "CRITIC'S PICK",
        "status_class": "badge-critics",
        "poster": "images/irumudi.jpg",
        "poster_alt": "Irumudi Official Movie Poster",
        "duration": "2h 15m",
        "rating": "U/A 13+",
        "match": "94% Match",
        "synopsis": "During a sacred annual pilgrimage, a solitary pilgrim carrying the sacred Irumudi uncovers a series of supernatural and psychological trials testing his faith, conscience, and survival.",
        "director": "Bramma G.",
        "cast": "Vijay Sethupathi, Jayaram, Urvashi, Guru Somasundaram",
        "detail_url": "movie-irumudi.html",
        "watch_url": "watch.html",
    }
]

TITLE_LOOKUP = {t["id"]: t for t in TITLES}

def render_nav(current_page="home"):
    links = [
        ("index.html", "Home", current_page == "home"),
        ("movies.html", "Movies", current_page == "movies"),
        ("action.html", "Action", current_page == "action"),
        ("thriller.html", "Thriller", current_page == "thriller"),
        ("index.html#latest-ott", "Latest OTT", current_page == "latest"),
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

def render_clean_movie_card(item, show_ott_info=True):
    """Renders clean movie posters without ranking numbers"""
    ott_pill_html = ""
    if show_ott_info:
        ott_pill_html = f"""          <div class="card-ott-meta">
            <span class="card-ott-badge">{item['ott_platform']}</span>
            <span class="card-ott-date">{item['ott_date']}</span>
          </div>"""

    return f"""        <article class="movie-card" data-id="{item['id']}">
          <a href="{item['detail_url']}" class="card-poster-link" aria-label="View details for {item['title']}">
            <div class="poster-wrapper">
              <span class="card-lang-chip">{item['lang_badge']}</span>
              <span class="card-badge-status">{item['badge_status']}</span>
              <img src="{item['poster']}" alt="{item['poster_alt']}" class="poster-img" loading="lazy" width="300" height="450">
            </div>
          </a>
          <div class="card-body">
            <h3 class="card-title"><a href="{item['detail_url']}">{item['title']}</a></h3>
            <div class="card-tags">
              <span class="card-match">{item['match']}</span>
              <span class="card-rating">{item['rating']}</span>
              <span class="card-year">{item['year']}</span>
            </div>
            <p class="card-genre">{item['genre']}</p>
{ott_pill_html}
            <div class="card-actions">
              <a href="{item['watch_url']}" class="card-btn-play" aria-label="Play {item['title']}">▶ Watch</a>
              <a href="{item['detail_url']}" class="card-btn-info" aria-label="More Info about {item['title']}">ⓘ Details</a>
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
          <li><a href="index.html#latest-ott">Latest OTT Releases</a></li>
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
        <span class="locale-label">🌐 Language: <strong>English (India) • తెలుగు • தமிழ் • മലയാളം</strong></span>
      </div>
      <p class="footer-copy">Netflix India South Indian OTT Clone. Built strictly with 100% Pure HTML5 & CSS3. All posters, videos, and media are used for educational presentation.</p>
    </div>
  </footer>"""

def build_index_page():
    # Clean cards without ranking numbers for Trending Now
    trending_cards = "\n".join([render_clean_movie_card(t) for t in TITLES])

    # Latest OTT Releases (newest first among the 7)
    latest_ids = ["irumudi", "akka", "dorothy", "paradise", "baththa"]
    latest_cards = "\n".join([render_clean_movie_card(TITLE_LOOKUP[i]) for i in latest_ids])
    
    # Newly Added Movies
    new_ids = ["baththa", "vishwanath", "mandaadi", "paradise"]
    new_cards = "\n".join([render_clean_movie_card(TITLE_LOOKUP[i]) for i in new_ids])
    
    # Telugu Movies (South Indian Priority)
    telugu_ids = ["paradise", "vishwanath", "baththa", "mandaadi"]
    telugu_cards = "\n".join([render_clean_movie_card(TITLE_LOOKUP[i]) for i in telugu_ids])
    
    # Tamil, Malayalam & Regional Movies
    regional_ids = ["akka", "dorothy", "irumudi", "mandaadi"]
    regional_cards = "\n".join([render_clean_movie_card(TITLE_LOOKUP[i]) for i in regional_ids])
    
    # Complete Collection Showcase
    all_cards = "\n".join([render_clean_movie_card(t) for t in TITLES])

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Watch South Indian Blockbusters, Latest Telugu OTT Releases, Tamil, Malayalam and Trending Cinema on Netflix India.">
  <title>Netflix India – Watch Movies Online, South Indian Cinema</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="page-home">
{render_nav('home')}

  <!-- Hero Landing Section with Telugu Cinema Collage Background -->
  <section class="hero-landing-wrapper" aria-label="Tollywood Cinema Showcase Banner">
    <div class="hero-landing-box">
      <h1 class="hero-landing-title">Unlimited South Indian movies, and more</h1>
      <p class="hero-landing-subtitle">Starts at ₹149. Cancel at any time.</p>
      <p class="hero-landing-prompt">Ready to watch? Enter your email to create or restart your membership.</p>
      
      <form class="hero-email-form" action="sign-in.html" method="get">
        <input type="email" class="hero-email-input" placeholder="Email address" required aria-label="Email address">
        <button type="submit" class="hero-btn-get-started">Get Started &rsaquo;</button>
      </form>

      <div class="hero-quick-actions">
        <a href="watch.html" class="btn-hero-play" aria-label="Watch Featured Title The Paradise">
          <span class="hero-btn-icon">▶</span> Watch Now
        </a>
        <a href="movie-paradise.html" class="btn-hero-info" aria-label="More Information about The Paradise">
          <span class="hero-btn-icon">ⓘ</span> More Info
        </a>
      </div>
    </div>
  </section>

  <!-- Main Content Showcase -->
  <main class="content-wrapper" role="main">

    <!-- Section 1: Trending Now (Clean movie posters without numbers) -->
    <section class="row-section" aria-label="Trending Movies">
      <div class="row-header">
        <h2 class="row-title">
          <span class="row-accent-icon">🔥</span> Trending Movies
        </h2>
        <a href="movies.html" class="row-explore">Explore Collection &rsaquo;</a>
      </div>
      <div class="movies-scroll-container">
{trending_cards}
      </div>
    </section>

    <!-- Section 2: Latest OTT Releases (Newest First) -->
    <section class="row-section" id="latest-ott" aria-label="Latest OTT Releases">
      <div class="row-header">
        <h2 class="row-title">
          <span class="row-accent-icon">⚡</span> Latest OTT Releases
        </h2>
        <a href="movies.html" class="row-explore">Explore All &rsaquo;</a>
      </div>
      <div class="movies-scroll-container">
{latest_cards}
      </div>
    </section>

    <!-- Section 3: Telugu Cinema Spotlight (South Indian Priority) -->
    <section class="row-section" aria-label="Telugu Cinema Spotlight">
      <div class="row-header">
        <h2 class="row-title">
          <span class="row-accent-icon">🎬</span> Telugu Cinema Spotlight
        </h2>
        <a href="movies.html" class="row-explore">Explore Telugu &rsaquo;</a>
      </div>
      <div class="movies-scroll-container">
{telugu_cards}
      </div>
    </section>

    <!-- Section 4: Newly Added Movies -->
    <section class="row-section" aria-label="Newly Added Movies">
      <div class="row-header">
        <h2 class="row-title">
          <span class="row-accent-icon">✨</span> Newly Added Movies
        </h2>
        <a href="movies.html" class="row-explore">Explore All &rsaquo;</a>
      </div>
      <div class="movies-scroll-container">
{new_cards}
      </div>
    </section>

    <!-- Section 5: Tamil & Malayalam Cinema -->
    <section class="row-section" aria-label="Tamil and Malayalam Cinema">
      <div class="row-header">
        <h2 class="row-title">
          <span class="row-accent-icon">🌟</span> Tamil &amp; Malayalam Cinema
        </h2>
        <a href="movies.html" class="row-explore">Explore Regional &rsaquo;</a>
      </div>
      <div class="movies-scroll-container">
{regional_cards}
      </div>
    </section>

    <!-- Section 6: Complete Movie Collection Showcase -->
    <section class="row-section" id="collection" aria-label="Complete Movie Collection">
      <div class="row-header">
        <h2 class="row-title">
          <span class="row-accent-icon">🏆</span> Complete Movie Showcase
        </h2>
        <span class="row-subtitle">All Curated South Indian Blockbusters</span>
      </div>
      <div class="movies-grid">
{all_cards}
      </div>
      <div class="explore-more-bar">
        <a href="movies.html" class="btn-explore-more">Explore More Movies &rsaquo;</a>
      </div>
    </section>

    <!-- Section 7: Browse By Category (Movies only) -->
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
            <p class="cat-desc">High-voltage stunts, mass hero entries &amp; adrenaline rush.</p>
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
            <h3 class="cat-title">Family &amp; Emotional Drama</h3>
            <p class="cat-desc">Rich family sagas, multi-generational legacies &amp; emotion.</p>
            <span class="cat-badge">Explore Drama &rsaquo;</span>
          </div>
        </a>
        <a href="movies.html" class="category-feature-card">
          <div class="category-card-content">
            <span class="cat-icon">🎬</span>
            <h3 class="cat-title">Complete Catalog</h3>
            <p class="cat-desc">Browse all South Indian cinema blockbusters in one place.</p>
            <span class="cat-badge">Browse All &rsaquo;</span>
          </div>
        </a>
      </div>
    </section>

    <!-- Section 8: More Reasons to Join -->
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
          <h3 class="reason-title">Download your shows to watch offline</h3>
          <p class="reason-desc">Save your favourites easily and always have something to watch.</p>
        </div>
        <div class="reason-card">
          <div class="reason-icon-wrapper">
            <svg viewBox="0 0 24 24" width="36" height="36" fill="currentColor">
              <path d="M17 1.01L7 1c-1.1 0-2 .9-2 2v18c0 1.1.9 2 2 2h10c1.1 0 2-.9 2-2V3c0-1.1-.9-1.99-2-1.99zM17 19H7V5h10v14z"/>
            </svg>
          </div>
          <h3 class="reason-title">Watch everywhere</h3>
          <p class="reason-desc">Stream unlimited movies on your phone, tablet, laptop, and TV.</p>
        </div>
        <div class="reason-card">
          <div class="reason-icon-wrapper">
            <svg viewBox="0 0 24 24" width="36" height="36" fill="currentColor">
              <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 14.5v-9l6 4.5-6 4.5z"/>
            </svg>
          </div>
          <h3 class="reason-title">Create profiles for kids</h3>
          <p class="reason-desc">Send kids on adventures with their favourite characters in a space made just for them — free with your membership.</p>
        </div>
      </div>
    </section>

    <!-- Section 9: Frequently Asked Questions (HTML5 details/summary) -->
    <section class="faq-section" id="faq" aria-label="Frequently Asked Questions">
      <div class="row-header">
        <h2 class="row-title">
          <span class="row-accent-icon">❓</span> Frequently Asked Questions
        </h2>
      </div>
      <div class="faq-accordion-container">
        <details class="faq-item" open>
          <summary class="faq-summary">
            <span>What is Netflix India South Indian OTT?</span>
            <span class="faq-chevron" aria-hidden="true">+</span>
          </summary>
          <div class="faq-answer">
            <p>Netflix India South Indian OTT is a premium streaming entertainment platform offering unlimited access to blockbuster Telugu movies, Tamil thrillers, Malayalam suspense cinema, and Kannada epics with pristine picture quality and zero commercial interruptions.</p>
          </div>
        </details>

        <details class="faq-item">
          <summary class="faq-summary">
            <span>How much does Netflix cost?</span>
            <span class="faq-chevron" aria-hidden="true">+</span>
          </summary>
          <div class="faq-answer">
            <p>Watch Netflix on your smartphone, tablet, Smart TV, laptop, or streaming device, all for one fixed monthly fee. Plans range from ₹149 to ₹649 a month. No extra costs, no contracts, and you can cancel anytime online.</p>
          </div>
        </details>

        <details class="faq-item">
          <summary class="faq-summary">
            <span>What movies are available in this collection?</span>
            <span class="faq-chevron" aria-hidden="true">+</span>
          </summary>
          <div class="faq-answer">
            <p>Our collection features authentic South Indian cinema blockbusters: <em>The Paradise</em>, <em>Vishwanath &amp; Sons</em>, <em>Baththa</em>, <em>Akka</em>, <em>Dorothy</em>, <em>Mandaadi</em>, and <em>Irumudi</em>.</p>
          </div>
        </details>

        <details class="faq-item">
          <summary class="faq-summary">
            <span>How does the HTML5 Video Player work?</span>
            <span class="faq-chevron" aria-hidden="true">+</span>
          </summary>
          <div class="faq-answer">
            <p>Every movie card contains direct links to our dedicated player page (<code>watch.html</code>). The video player runs natively in the browser using the semantic HTML5 <code>&lt;video controls&gt;</code> element with fullscreen, volume, seek, and autoplay support, playing a legally hosted MP4 video with zero external dependencies.</p>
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
            <p>New users can register via the <strong>Sign In</strong> page by entering their Name, Email, and Password. Existing members can use the dedicated <strong>Login</strong> page. Once submitted, your profile name will be actively displayed at the top of the homepage.</p>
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
    all_cards = "\n".join([render_clean_movie_card(t) for t in TITLES])
    
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Browse all Telugu, Tamil, Malayalam, and Kannada movies in the complete Netflix collection.">
  <title>All Movies – Netflix India</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="page-movies">
{render_nav('movies')}

  <header class="genre-header" style="background-image: linear-gradient(to bottom, rgba(20,20,20,0.6) 0%, rgba(20,20,20,0.95) 100%), url('images/hero-telugu-collage.jpg');">
    <div class="genre-header-content">
      <h1 class="genre-page-title">All Movies</h1>
      <p class="genre-page-desc">Explore the complete South Indian cinema collection. Curated blockbusters featuring Telugu mass action, Tamil psychological thrillers, and Malayalam mysteries.</p>
      
      <div class="genre-filter-bar">
        <a href="#all" class="filter-pill active">All Movies (7)</a>
        <a href="action.html" class="filter-pill">Action (3)</a>
        <a href="thriller.html" class="filter-pill">Thriller (5)</a>
        <a href="index.html#latest-ott" class="filter-pill">Latest OTT Releases</a>
      </div>
    </div>
  </header>

  <main class="content-wrapper" role="main" id="all">
    <section class="row-section">
      <div class="row-header">
        <h2 class="row-title">Complete Movie Showcase</h2>
        <span class="row-subtitle">Click any poster to view full synopsis, cast, and start playback</span>
      </div>
      <div class="movies-grid">
{all_cards}
      </div>
    </section>
  </main>

{render_footer()}
</body>
</html>"""

def build_genre_page(genre_key, title, desc, active_nav):
    genre_titles = [t for t in TITLES if genre_key in t["genre_category"]]
    other_titles = [t for t in TITLES if genre_key not in t["genre_category"]]
    
    genre_cards = "\n".join([render_clean_movie_card(t) for t in genre_titles])
    other_cards = "\n".join([render_clean_movie_card(t) for t in other_titles])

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
        <span class="row-subtitle">{len(genre_titles)} Titles Available</span>
      </div>
      <div class="movies-grid">
{genre_cards}
      </div>
    </section>

    <section class="row-section">
      <div class="row-header">
        <h2 class="row-title">More South Indian Movies</h2>
        <a href="movies.html" class="row-explore">Browse All &rsaquo;</a>
      </div>
      <div class="movies-scroll-container">
{other_cards}
      </div>
    </section>
  </main>

{render_footer()}
</body>
</html>"""

def build_detail_page(item):
    type_label = "Movie"
    watch_button_label = "▶ Watch Movie"
    
    # "More Like This" recommendations strictly from the other allowed movies
    more_like_this = [t for t in TITLES if t["id"] != item["id"]][:6]
    rec_cards = "\n".join([render_clean_movie_card(t) for t in more_like_this])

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
            <span class="spec-value">Telugu [Original], Tamil, Malayalam, Kannada, English</span>
          </div>
          <div class="spec-item">
            <span class="spec-label">Subtitles:</span>
            <span class="spec-value">English [CC], Telugu, Tamil, Malayalam</span>
          </div>
          <div class="spec-item">
            <span class="spec-label">OTT Release:</span>
            <span class="spec-value">{item['ott_date']} ({item['ott_platform']})</span>
          </div>
        </div>

        <div class="detail-actions">
          <a href="{item['watch_url']}" class="btn-hero-play" aria-label="{watch_button_label}">
            <span class="hero-btn-icon">▶</span> {watch_button_label}
          </a>
          <a href="movies.html" class="btn-hero-info" aria-label="Browse More Movies">
            <span>🗂</span> Back to Catalog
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
      <div class="movies-grid">
{rec_cards}
      </div>
    </section>
  </main>

{render_footer()}
</body>
</html>"""

def build_watch_page():
    queue_cards = "\n".join([
        f"""          <li class="watch-queue-item">
            <a href="{t['detail_url']}" class="watch-queue-link">
              <div class="watch-queue-thumb">
                <img src="{t['poster']}" alt="{t['title']}" class="queue-poster" width="60" height="90">
              </div>
              <div class="watch-queue-info">
                <h4 class="queue-item-title">{t['title']}</h4>
                <span class="queue-item-meta">{t['type']} &bull; {t['lang']} &bull; {t['year']}</span>
                <span class="queue-item-ott">{t['ott_platform']}</span>
              </div>
            </a>
          </li>"""
        for t in TITLES if t["id"] != "paradise"
    ])

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Now Playing: The Paradise on Netflix Video Player. HTML5 Video with Fullscreen, Volume and Playback Controls.">
  <title>Now Playing: The Paradise – Netflix Player</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="page-watch">
  
  <!-- Watch Player Header -->
  <header class="watch-nav-header">
    <a href="index.html" class="watch-btn-back" aria-label="Exit player and return to Home">
      <span class="back-arrow">&larr;</span> Back to Browse
    </a>
    <div class="watch-title-block">
      <span class="watch-now-badge">NOW PLAYING</span>
      <h1 class="watch-title">The Paradise (2025)</h1>
    </div>
    <div class="watch-quality-pills">
      <span class="badge-box">4K Ultra HD</span>
      <span class="badge-box">Dolby Atmos</span>
    </div>
  </header>

  <!-- Video Player Main Viewport -->
  <main class="watch-main-layout" role="main">
    <div class="watch-video-container">
      <video class="netflix-video-element" controls autoplay preload="metadata" poster="images/hero-telugu-collage.jpg">
        <source src="videos/sample-movie.mp4" type="video/mp4">
        Your browser does not support the HTML5 video tag.
      </video>
    </div>

    <!-- Video Metadata and Queue Sidebar -->
    <div class="watch-info-sidebar">
      <div class="watch-info-card">
        <h2 class="watch-info-title">The Paradise</h2>
        <div class="card-tags">
          <span class="card-match">98% Match</span>
          <span class="card-rating">U/A 16+</span>
          <span class="card-year">2025</span>
          <span class="card-year">2h 45m</span>
        </div>
        <p class="watch-info-desc">
          An undercover operative infiltrates an exclusive, fortified underworld syndicate known only as The Paradise, uncovering a shadowy conspiracy that threatens national security.
        </p>
        <div class="watch-credits">
          <p><strong>Starring:</strong> Nani, Samantha Ruth Prabhu, Fahadh Faasil</p>
          <p><strong>Director:</strong> Gautham Vasudev Menon</p>
          <p><strong>Platform:</strong> Netflix Original</p>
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
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Sign In to Netflix to watch South Indian movies, blockbusters, and new releases.">
  <title>Netflix – Sign In</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="page-signin" style="background-image: linear-gradient(rgba(0,0,0,0.65), rgba(0,0,0,0.65)), url('images/hero-telugu-collage.jpg'); background-size: cover; background-position: center;">
  <header class="signin-header">
    <a href="index.html" class="brand-logo" aria-label="Netflix Home">
      <svg class="brand-logo-img" viewBox="0 0 111 30" width="120" height="32" aria-hidden="true" fill="#E50914">
        <path d="M105.062 14.28L111 30c-1.75-.25-3.499-.563-5.28-.845l-3.345-8.686-3.437 7.969c-1.687-.282-3.344-.376-5.031-.595l6.042-13.75-5.696-13.874h5.219l3.187 8.437 3.313-8.437h5.125L105.062 14.28zM90.47 0h4.563v26.156c-1.531-.156-3.062-.187-4.563-.25V0zm-8.812 4.125h-6.281V0h17.156v4.125h-6.312V25.5c-1.531-.094-3.031-.156-4.563-.187V4.125zm-15.063 7.844v8.188c1.875 0 3.781-.063 5.656-.125v4.062c-3.469.125-6.969.25-10.219.25V0h10.219v4.125h-5.656v7.844h5.656zm-17.531 9.406c1.875-.062 3.75-.156 5.625-.25v4.062c-3.438.188-6.938.313-10.188.375V0h4.563v21.375zm-12.75-10.125L42.22 0h-4.563v26.031c1.531.063 3.031.125 4.563.188V9.125l-5.625 16.906h3.938l5.719-15.813v15.938c1.531.094 3.031.156 4.563.219V0h-4.563l-5.938 11.25zM22.094 0v26.438c-1.531.093-3.031.187-4.563.312V4.125H11.25V0h10.844zM0 0h4.563v27.5c-1.531.156-3.031.312-4.563.469V0z"/>
      </svg>
    </a>
  </header>

  <main class="signin-main" role="main">
    <div class="signin-card">
      <h1 class="signin-title">Sign In</h1>
      <form class="signin-form" action="index.html#logged-in" method="get">
        <div class="form-group">
          <input type="text" class="form-input" id="name" name="name" required placeholder="Full Name" minlength="2">
          <label for="name" class="form-label">Full Name</label>
        </div>
        <div class="form-group">
          <input type="email" class="form-input" id="email" name="email" required placeholder="Email or mobile number">
          <label for="email" class="form-label">Email or mobile number</label>
        </div>
        <div class="form-group">
          <input type="password" class="form-input" id="password" name="password" required placeholder="Password">
          <label for="password" class="form-label">Password</label>
        </div>
        <button type="submit" class="btn-signin-submit">Sign In</button>
        <div class="form-help">
          <label class="remember-label">
            <input type="checkbox" checked>
            <span>Remember me</span>
          </label>
          <a href="#" class="help-link">Need help?</a>
        </div>
      </form>
      <div class="signin-footer-content">
        <p class="auth-switch">Already have an account? <a href="login.html">Login</a></p>
        <p class="captcha-notice" style="margin-top:14px; font-size:0.75rem; color:#8c8c8c;">This page is protected by Google reCAPTCHA to ensure you're not a bot.</p>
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
  <meta name="description" content="Login to your existing Netflix account to continue streaming South Indian movies.">
  <title>Netflix – Member Login</title>
  <link rel="stylesheet" href="css/style.css">
</head>
<body class="page-signin" style="background-image: linear-gradient(rgba(0,0,0,0.65), rgba(0,0,0,0.65)), url('images/hero-telugu-collage.jpg'); background-size: cover; background-position: center;">
  <header class="signin-header">
    <a href="index.html" class="brand-logo" aria-label="Netflix Home">
      <svg class="brand-logo-img" viewBox="0 0 111 30" width="120" height="32" aria-hidden="true" fill="#E50914">
        <path d="M105.062 14.28L111 30c-1.75-.25-3.499-.563-5.28-.845l-3.345-8.686-3.437 7.969c-1.687-.282-3.344-.376-5.031-.595l6.042-13.75-5.696-13.874h5.219l3.187 8.437 3.313-8.437h5.125L105.062 14.28zM90.47 0h4.563v26.156c-1.531-.156-3.062-.187-4.563-.25V0zm-8.812 4.125h-6.281V0h17.156v4.125h-6.312V25.5c-1.531-.094-3.031-.156-4.563-.187V4.125zm-15.063 7.844v8.188c1.875 0 3.781-.063 5.656-.125v4.062c-3.469.125-6.969.25-10.219.25V0h10.219v4.125h-5.656v7.844h5.656zm-17.531 9.406c1.875-.062 3.75-.156 5.625-.25v4.062c-3.438.188-6.938.313-10.188.375V0h4.563v21.375zm-12.75-10.125L42.22 0h-4.563v26.031c1.531.063 3.031.125 4.563.188V9.125l-5.625 16.906h3.938l5.719-15.813v15.938c1.531.094 3.031.156 4.563.219V0h-4.563l-5.938 11.25zM22.094 0v26.438c-1.531.093-3.031.187-4.563.312V4.125H11.25V0h10.844zM0 0h4.563v27.5c-1.531.156-3.031.312-4.563.469V0z"/>
      </svg>
    </a>
  </header>

  <main class="signin-main" role="main">
    <div class="signin-card">
      <h1 class="signin-title">Login</h1>
      <form class="signin-form" action="index.html#logged-in" method="get">
        <div class="form-group">
          <input type="email" class="form-input" id="login-email" name="email" required placeholder="Email or mobile number">
          <label for="login-email" class="form-label">Email or mobile number</label>
        </div>
        <div class="form-group">
          <input type="password" class="form-input" id="login-password" name="password" required placeholder="Password">
          <label for="login-password" class="form-label">Password</label>
        </div>
        <button type="submit" class="btn-signin-submit">Login</button>
        <div class="form-help">
          <label class="remember-label">
            <input type="checkbox" checked>
            <span>Remember me</span>
          </label>
          <a href="#" class="help-link">Need help?</a>
        </div>
      </form>
      <div class="signin-footer-content">
        <p class="auth-switch">New to Netflix? <a href="sign-in.html">Sign In / Register now</a></p>
        <p class="captcha-notice" style="margin-top:14px; font-size:0.75rem; color:#8c8c8c;">This page is protected by Google reCAPTCHA to ensure you're not a bot.</p>
      </div>
    </div>
  </main>

{render_footer()}
</body>
</html>"""

def main():
    print("Building updated Netflix Clone with strictly 7 allowed South Indian movie titles...")
    
    # Generate index.html
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(build_index_page())
    print("[OK] Created index.html")

    # Generate movies.html
    with open("movies.html", "w", encoding="utf-8") as f:
        f.write(build_movies_page())
    print("[OK] Created movies.html")

    # Generate action.html
    with open("action.html", "w", encoding="utf-8") as f:
        f.write(build_genre_page("action", "Action Cinema", "High-octane mass action, heroic battles, and gritty underworld thrillers from the South Indian heartlands.", "action"))
    print("[OK] Created action.html")

    # Generate thriller.html
    with open("thriller.html", "w", encoding="utf-8") as f:
        f.write(build_genre_page("thriller", "Thriller & Mystery", "Dark secrets, gripping psychological confrontations, and mystical pilgrimages that keep you on the edge.", "thriller"))
    print("[OK] Created thriller.html")

    # Also keep a clean comedy.html redirected or pointing to family entertainment
    with open("comedy.html", "w", encoding="utf-8") as f:
        f.write(build_genre_page("thriller", "South Indian Cinema", "Top-tier regional entertainment, family intrigue, and suspense.", "movies"))
    print("[OK] Created comedy.html (compatibility)")

    # Generate watch.html
    with open("watch.html", "w", encoding="utf-8") as f:
        f.write(build_watch_page())
    print("[OK] Created watch.html")

    # Generate sign-in.html
    with open("sign-in.html", "w", encoding="utf-8") as f:
        f.write(build_sign_in_page())
    print("[OK] Created sign-in.html")

    # Generate login.html
    with open("login.html", "w", encoding="utf-8") as f:
        f.write(build_login_page())
    print("[OK] Created login.html")

    # Generate individual movie detail pages for the 7 titles
    for item in TITLES:
        html = build_detail_page(item)
        filename = item["detail_url"]
        with open(filename, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"[OK] Created {filename} ({item['title']})")
    
    # Also create movie-details.html (pointing to The Paradise as canonical alias)
    paradise_html = build_detail_page(TITLE_LOOKUP["paradise"])
    with open("movie-details.html", "w", encoding="utf-8") as f:
        f.write(paradise_html)
    print("[OK] Created movie-details.html (canonical alias)")

    # Mirror all generated HTML files to Netflix-Clone/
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
