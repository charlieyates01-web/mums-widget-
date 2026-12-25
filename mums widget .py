<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Daily Travel & Inspiration</title>
  <style>
    body {
      margin: 0;
      padding: 16px;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: transparent;
      display: flex;
      justify-content: center;
    }
    .widget-card {
      display: block;
      width: 100%;
      max-width: 360px;
      background: #ffffff;
      border-radius: 16px;
      overflow: hidden;
      text-decoration: none;
      color: inherit;
      box-shadow: 0 4px 16px rgba(0, 0, 0, 0.08);
      border: 1px solid #ececec;
      transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .widget-card:hover {
      transform: translateY(-2px);
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.12);
    }
    .card-image {
      width: 100%;
      height: 190px;
      object-fit: cover;
      display: block;
      background-color: #f3f4f6;
    }
    .card-body {
      padding: 16px 20px 20px;
    }
    .card-tag {
      display: inline-block;
      font-size: 11px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: #6b7280;
      margin-bottom: 6px;
    }
    .card-title {
      margin: 0 0 6px;
      font-size: 19px;
      font-weight: 600;
      color: #111827;
    }
    .card-subtitle {
      margin: 0;
      font-size: 14px;
      color: #4b5563;
    }
  </style>
</head>
<body>

  <a id="card-link" class="widget-card" href="#" target="_blank" rel="noopener noreferrer">
    <img id="card-img" class="card-image" src="" alt="">
    <div class="card-body">
      <span id="card-tag" class="card-tag"></span>
      <h2 id="card-title" class="card-title"></h2>
      <p id="card-subtitle" class="card-subtitle"></p>
    </div>
  </a>

  <script>
    const cards = [
      {
        tag: "Travel Idea",
        title: "Amalfi Coast & Sorrento",
        subtitle: "Tap to open travel itinerary & notes →",
        image: "https://unsplash.com",
        link: "https://pinterest.com"
      },
      {
        tag: "Slow Morning",
        title: "Cotswolds Garden & Tea",
        subtitle: "Tap to view inspiration board →",
        image: "https://unsplash.com",
        link: "https://pinterest.com"
      },
      {
        tag: "Next Adventure",
        title: "Scottish Highlands Train Trip",
        subtitle: "Tap to open route & packing doc →",
        image: "https://unsplash.com",
        link: "https://google.com"
      }
    ];

    document.addEventListener("DOMContentLoaded", () => {
      const today = new Date();
      const dayIndex = Math.floor(today.getTime() / (1000 * 60 * 60 * 24));
      const item = cards[dayIndex % cards.length];

      document.getElementById("card-tag").textContent = item.tag;
      document.getElementById("card-title").textContent = item.title;
      document.getElementById("card-subtitle").textContent = item.subtitle;

      const img = document.getElementById("card-img");
      img.src = item.image;
      img.alt = item.title;

      document.getElementById("card-link").href = item.link;
    });
  </script>

</body>
</html>

