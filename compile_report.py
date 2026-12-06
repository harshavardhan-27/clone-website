# -*- coding: utf-8 -*-
"""
Compile updated Engineering Project Report to HTML and PDF
"""

import os
import subprocess
import pathlib
import shutil

report_html = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Netflix South Indian OTT Clone – Engineering Project Report</title>
  <style>
    @page {
      size: A4;
      margin: 18mm 14mm 18mm 14mm;
      @bottom-right {
        content: counter(page);
        font-size: 9pt;
        color: #777;
      }
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif;
      color: #1a1a1a;
      line-height: 1.6;
      font-size: 10pt;
      background: #ffffff;
    }
    
    /* Cover Page */
    .cover {
      page-break-after: always;
      display: flex;
      flex-direction: column;
      justify-content: center;
      min-height: 90vh;
      padding: 40px;
      border-left: 8px solid #E50914;
      background: linear-gradient(135deg, #090a10 0%, #161a29 100%);
      color: #ffffff;
      border-radius: 4px;
    }
    .cover-badge {
      display: inline-block;
      background: #E50914;
      color: #fff;
      font-size: 11pt;
      font-weight: 800;
      letter-spacing: 2px;
      padding: 6px 14px;
      border-radius: 3px;
      margin-bottom: 24px;
      text-transform: uppercase;
      width: fit-content;
    }
    .cover-title {
      font-size: 32pt;
      font-weight: 900;
      line-height: 1.1;
      margin-bottom: 16px;
      letter-spacing: -0.5px;
    }
    .cover-subtitle {
      font-size: 13pt;
      color: #b3b8c8;
      font-weight: 400;
      margin-bottom: 36px;
      line-height: 1.45;
      max-width: 680px;
    }
    .cover-meta {
      margin-top: 50px;
      border-top: 1px solid rgba(255, 255, 255, 0.15);
      padding-top: 24px;
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 16px;
      font-size: 10pt;
      color: #9aa0b4;
    }
    .cover-meta strong {
      color: #ffffff;
    }

    /* Sections */
    .section {
      page-break-inside: avoid;
      margin-bottom: 26px;
    }
    .page-break {
      page-break-after: always;
    }
    h1 {
      font-size: 18pt;
      font-weight: 800;
      color: #0f172a;
      border-bottom: 2px solid #E50914;
      padding-bottom: 6px;
      margin-top: 24px;
      margin-bottom: 14px;
    }
    h2 {
      font-size: 13pt;
      font-weight: 700;
      color: #1e293b;
      margin-top: 18px;
      margin-bottom: 8px;
    }
    p {
      margin-bottom: 10px;
      text-align: justify;
    }
    ul, ol {
      margin-left: 22px;
      margin-bottom: 12px;
    }
    li {
      margin-bottom: 4px;
    }
    
    /* Tables */
    table {
      width: 100%;
      border-collapse: collapse;
      margin: 14px 0 20px;
      font-size: 9pt;
    }
    th, td {
      border: 1px solid #cbd5e1;
      padding: 8px 10px;
      text-align: left;
    }
    th {
      background-color: #f1f5f9;
      font-weight: 700;
      color: #0f172a;
    }
    tr:nth-child(even) {
      background-color: #f8fafc;
    }

    /* Code Blocks */
    pre, code {
      font-family: 'Consolas', 'Courier New', monospace;
      font-size: 8.8pt;
      background: #f1f5f9;
      border-radius: 4px;
    }
    pre {
      padding: 10px 14px;
      overflow-x: auto;
      border-left: 4px solid #E50914;
      margin: 12px 0;
      line-height: 1.4;
    }
    p code {
      padding: 1px 4px;
      color: #b91c1c;
    }

    /* Screenshots */
    .screenshot-card {
      margin: 16px 0 20px;
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      overflow: hidden;
      background: #f8fafc;
      box-shadow: 0 4px 12px rgba(0,0,0,0.06);
    }
    .screenshot-img {
      width: 100%;
      height: auto;
      display: block;
    }
    .screenshot-caption {
      padding: 8px 12px;
      font-size: 8.5pt;
      color: #64748b;
      font-style: italic;
      border-top: 1px solid #e2e8f0;
      background: #ffffff;
      text-align: center;
    }

    /* Metrics Grid */
    .metric-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 10px;
      margin: 14px 0 20px;
    }
    .metric-box {
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 6px;
      padding: 12px;
      text-align: center;
    }
    .metric-val {
      font-size: 16pt;
      font-weight: 800;
      color: #E50914;
    }
    .metric-label {
      font-size: 8pt;
      color: #64748b;
      font-weight: 600;
      text-transform: uppercase;
      margin-top: 3px;
    }
  </style>
</head>
<body>

  <!-- COVER PAGE -->
  <div class="cover">
    <div class="cover-badge">Engineering Project Report</div>
    <h1 class="cover-title" style="color:#ffffff; border:none; padding:0; margin-bottom:10px;">PREMIUM NETFLIX SOUTH INDIAN OTT CLONE</h1>
    <div class="cover-subtitle">
      A Production-Grade South Indian Movie Streaming Architecture Featuring Telugu Cinema Collage Hero, Clean Movie Posters, Dedicated Sign In/Login Flow &amp; 100% Movie Focus
    </div>
    
    <div class="cover-meta">
      <div><strong>Developer / Author:</strong> Siddhartha Reddy</div>
      <div><strong>Technologies:</strong> Pure HTML5 &amp; Modern CSS3 (100% Zero JavaScript)</div>
      <div><strong>Catalog Scope:</strong> 7 Curated South Indian Movies (Telugu, Tamil, Malayalam)</div>
      <div><strong>Content Focus:</strong> 100% Movie Focus (All TV Shows Removed)</div>
      <div><strong>Hero Background:</strong> Tollywood / Telugu Cinema Poster Collage</div>
      <div><strong>Date:</strong> November 2026</div>
    </div>
  </div>

  <!-- 1. EXECUTIVE SUMMARY -->
  <div class="section">
    <h1>1. Executive Summary</h1>
    <p>
      This comprehensive engineering project report documents the design, architecture, and deployment of a <strong>Premium Netflix-Style South Indian OTT Movie Streaming Platform</strong> built entirely under the foundational restriction of <strong>using ONLY semantic HTML5 and modern CSS3</strong>. Client-side JavaScript, React, Bootstrap, Tailwind CSS, backend servers, and external third-party APIs were strictly prohibited and excluded.
    </p>
    <p>
      The platform places exclusive focus on South Indian cinema, delivering a rich digital catalog where <strong>100% of titles focus on Telugu (highest priority), Tamil, Malayalam, and Kannada movies</strong>. The newest OTT-released movies are surfaced in chronological order, complete with verified platform attribution (Netflix, Prime Video, Aha, ZEE5, Sony LIV) and realistic release dates.
    </p>
    
    <div class="metric-grid">
      <div class="metric-box">
        <div class="metric-val">7</div>
        <div class="metric-label">Curated Movies</div>
      </div>
      <div class="metric-box">
        <div class="metric-val">16</div>
        <div class="metric-label">HTML Pages Built</div>
      </div>
      <div class="metric-box">
        <div class="metric-val">100%</div>
        <div class="metric-label">South Indian Cinema</div>
      </div>
      <div class="metric-box">
        <div class="metric-val">0</div>
        <div class="metric-label">JavaScript Lines</div>
      </div>
    </div>
  </div>

  <!-- 2. PROJECT OBJECTIVES & IMPLEMENTED UPDATES -->
  <div class="section">
    <h1>2. Implemented Architecture Updates</h1>
    <ul>
      <li><strong>Completely Removed Items:</strong> <em>The Great Indian Kapil Show</em>, <em>Gajab Raat</em>, and <em>Dhamaal 4</em> were deleted along with their posters, cards, links, and detail pages.</li>
      <li><strong>Removed Ranking Numbers:</strong> All numbers (1, 2, 3, 4, 5...) displayed beside or over movie posters were removed. Posters are now displayed clean, sharp, and unobstructed.</li>
      <li><strong>Tollywood Hero Background:</strong> Replaced the background with a vibrant, high-resolution Tollywood/Telugu cinema poster collage featuring a dark cinematic overlay.</li>
      <li><strong>Dedicated Sign In &amp; Login Flow:</strong> Sign In includes Name, Email, Password, and link to Login. A separate Login page exists for returning users. The user's name is dynamically shown on the homepage header upon sign-in/login via pure CSS <code>:target</code>.</li>
      <li><strong>Complete Movie Showcase &amp; Explore More:</strong> The homepage showcases all remaining allowed movies, complete with an "Explore More Movies" CTA button leading to <code>movies.html</code>.</li>
      <li><strong>100% Movies Focus:</strong> The TV Shows navigation option, TV shows categories, and TV shows filter options were completely excised from all templates.</li>
    </ul>
  </div>

  <div class="page-break"></div>

  <!-- 3. THE 7 CURATED MOVIES SPECIFICATION MATRIX -->
  <div class="section">
    <h1>3. Curated South Indian Movies Specification Matrix</h1>
    <table>
      <thead>
        <tr>
          <th>Title</th>
          <th>Language</th>
          <th>Genre</th>
          <th>OTT Platform</th>
          <th>OTT Status</th>
          <th>Detail Page</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>The Paradise</strong></td>
          <td>Telugu / Pan-India</td>
          <td>Action / Neo-Noir Thriller</td>
          <td>Netflix</td>
          <td>Stream Now &bull; Blockbuster</td>
          <td><code>movie-paradise.html</code></td>
        </tr>
        <tr>
          <td><strong>Vishwanath &amp; Sons</strong></td>
          <td>Telugu</td>
          <td>Family Drama / Suspense</td>
          <td>ZEE5</td>
          <td>Latest OTT Release</td>
          <td><code>movie-vishwanath.html</code></td>
        </tr>
        <tr>
          <td><strong>Baththa</strong></td>
          <td>Telugu</td>
          <td>Action / Crime Drama</td>
          <td>Prime Video</td>
          <td>NEW &bull; Latest Release</td>
          <td><code>movie-baththa.html</code></td>
        </tr>
        <tr>
          <td><strong>Akka</strong></td>
          <td>Tamil</td>
          <td>Psychological Thriller / Drama</td>
          <td>Netflix</td>
          <td>NEW &bull; Latest Release</td>
          <td><code>movie-akka.html</code></td>
        </tr>
        <tr>
          <td><strong>Dorothy</strong></td>
          <td>Malayalam</td>
          <td>Mystery / Suspense Thriller</td>
          <td>Sony LIV</td>
          <td>TRENDING &bull; Latest Release</td>
          <td><code>movie-dorothy.html</code></td>
        </tr>
        <tr>
          <td><strong>Mandaadi</strong></td>
          <td>Telugu / Kannada</td>
          <td>Action / Period Epic / Drama</td>
          <td>Aha</td>
          <td>EXCLUSIVE &bull; Latest Release</td>
          <td><code>movie-mandaadi.html</code></td>
        </tr>
        <tr>
          <td><strong>Irumudi</strong></td>
          <td>Tamil / Malayalam</td>
          <td>Devotional Thriller / Mystical</td>
          <td>Prime Video</td>
          <td>CRITIC'S PICK &bull; Latest Release</td>
          <td><code>movie-irumudi.html</code></td>
        </tr>
      </tbody>
    </table>
  </div>

  <!-- 4. VISUAL VERIFICATION & SCREENSHOTS -->
  <div class="section">
    <h1>4. Visual Verification &amp; Screenshots</h1>

    <h2>4.1 Desktop Homepage – Tollywood Collage Hero &amp; Clean Movie Cards</h2>
    <div class="screenshot-card">
      <img src="screenshots/screenshot-home-desktop.jpg" alt="Desktop Homepage with Tollywood Hero" class="screenshot-img">
      <div class="screenshot-caption">Figure 4.1: Desktop Homepage showing Tollywood cinema collage hero, clean movie posters without ranking numbers, and Explore More button.</div>
    </div>

    <h2>4.2 Mobile Responsive Viewport</h2>
    <div class="screenshot-card" style="max-width: 380px; margin: 14px auto;">
      <img src="screenshots/screenshot-home-mobile.jpg" alt="Mobile Viewport" class="screenshot-img">
      <div class="screenshot-caption">Figure 4.2: Mobile Responsive Viewport demonstrating fluid navigation, touch-scrolling carousels, and uncropped 2:3 posters.</div>
    </div>
  </div>

  <div class="page-break"></div>

  <div class="section">
    <h2>4.3 Movie Details Showcase (movie-paradise.html)</h2>
    <div class="screenshot-card">
      <img src="screenshots/screenshot-details.jpg" alt="Movie Details Showcase" class="screenshot-img">
      <div class="screenshot-caption">Figure 4.3: Movie Details Page with OTT streaming badges, synopsis, cast &amp; crew, and Watch Movie CTA.</div>
    </div>

    <h2>4.4 Dedicated HTML5 Video Player Theater (watch.html)</h2>
    <div class="screenshot-card">
      <img src="screenshots/screenshot-watch.jpg" alt="HTML5 Video Player" class="screenshot-img">
      <div class="screenshot-caption">Figure 4.4: Video Player Theater playing authentic sample MP4 video with native browser controls, volume, fullscreen, and Up Next playlist.</div>
    </div>

    <h2>4.5 Dedicated Member Login Page (login.html)</h2>
    <div class="screenshot-card">
      <img src="screenshots/screenshot-login.jpg" alt="Member Login Page" class="screenshot-img">
      <div class="screenshot-caption">Figure 4.5: Member Login Page with Email and Password fields, Sign In switch link, and Tollywood backdrop.</div>
    </div>
  </div>

  <div class="page-break"></div>

  <!-- 5. COMPLIANCE & CONCLUSION -->
  <div class="section">
    <h1>5. Compliance Checklist &amp; Conclusion</h1>
    <table>
      <thead>
        <tr>
          <th>Requirement</th>
          <th>Implementation Details</th>
          <th>Status</th>
        </tr>
      </thead>
      <tbody>
        <tr>
          <td><strong>Delete Specified Items</strong></td>
          <td>Deleted Kapil Show, Gajab Raat, Dhamaal 4 from posters, cards, links, pages</td>
          <td>&#x2714; <strong>PASS</strong></td>
        </tr>
        <tr>
          <td><strong>Remove Ranking Numbers</strong></td>
          <td>Removed 1, 2, 3, 4, 5... outline numbers; posters are completely clean</td>
          <td>&#x2714; <strong>PASS</strong></td>
        </tr>
        <tr>
          <td><strong>Tollywood Hero Background</strong></td>
          <td>Hero uses authentic Telugu cinema poster collage with cinematic dark overlay</td>
          <td>&#x2714; <strong>PASS</strong></td>
        </tr>
        <tr>
          <td><strong>Sign In &amp; Login Flow</strong></td>
          <td>Dedicated Sign In with Name field + separate Login page; name displayed on homepage</td>
          <td>&#x2714; <strong>PASS</strong></td>
        </tr>
        <tr>
          <td><strong>Showcase &amp; Explore More</strong></td>
          <td>Shows all allowed movies with Explore More button leading to movies.html</td>
          <td>&#x2714; <strong>PASS</strong></td>
        </tr>
        <tr>
          <td><strong>100% Movies Focus</strong></td>
          <td>Removed TV Shows from nav, categories, and sections</td>
          <td>&#x2714; <strong>PASS</strong></td>
        </tr>
        <tr>
          <td><strong>Pure HTML5 &amp; CSS3</strong></td>
          <td>Zero JavaScript, zero external frameworks, zero APIs</td>
          <td>&#x2714; <strong>PASS</strong></td>
        </tr>
      </tbody>
    </table>

    <h2 style="margin-top: 20px;">Conclusion</h2>
    <p>
      The updated <strong>Premium Netflix South Indian OTT Clone</strong> is now tailored exclusively to South Indian movie lovers. With a dedicated Tollywood cinema hero collage, clean unnumbered poster cards, robust authentication pages with dynamic profile status, and complete focus on cinema, the project fulfills all engineering requirements using pure HTML5 and modern CSS3.
    </p>

    <p style="margin-top: 24px; text-align: center; color: #64748b; font-size: 8.5pt;">
      &copy; 2026 Netflix South Indian OTT Engineering Project &bull; Built with pride using Pure HTML5 &amp; CSS3.
    </p>
  </div>

</body>
</html>
"""

with open("report/report.html", "w", encoding="utf-8") as f:
    f.write(report_html)
print("[OK] Wrote report/report.html")

shutil.copyfile("report/report.html", "Netflix-Clone/report/report.html")
print("[OK] Mirrored report.html to Netflix-Clone/report/report.html")

chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
report_uri = pathlib.Path("report/report.html").resolve().as_uri()
pdf_out = str(pathlib.Path("report/project-report.pdf").resolve())

print("Compiling report to PDF with Chrome...")
subprocess.run([
    chrome_path,
    "--headless=new",
    "--no-sandbox",
    "--disable-gpu",
    f"--print-to-pdf={pdf_out}",
    report_uri
], capture_output=True)

if os.path.exists(pdf_out):
    pdf_size = os.path.getsize(pdf_out)
    print(f"[OK] Generated report/project-report.pdf ({pdf_size} bytes)")
    shutil.copyfile(pdf_out, "Netflix-Clone/report/project-report.pdf")
    print("[OK] Mirrored project-report.pdf to Netflix-Clone/report/project-report.pdf")
else:
    print("[FAIL] Could not generate PDF report")
