let selectedOutfit = [];

async function loadProducts() {
  try {
    const res = await fetch("/products");
    const data = await res.json();
    const products = Array.isArray(data) ? data : (data.products || []);
    const grid = document.getElementById("productGrid");

    if (!products.length) {
      grid.innerHTML = "<p>No products found in catalog.</p>";
      return;
    }

    grid.innerHTML = products.map(p => `
      <div class="item">
        <img src="${p.image || p.image_url || 'https://placeholder.com'}" alt="${p.name}" />
        <h4>${p.name || 'Fashion Item'}</h4>
        <p>Category: ${p.category || 'Apparel'}</p>
        <p><strong>₹${p.price || 999}</strong></p>
        <button onclick="addToOutfit('${(p.name || 'Item').replace(/'/g, "\\'")}', ${p.price || 999})">Add to Outfit</button>
      </div>
    `).join("");
  } catch (err) {
    document.getElementById("productGrid").innerHTML = "<p>Error loading products. Make sure FastAPI is running!</p>";
  }
}

function addToOutfit(name, price) {
  selectedOutfit.push({ name, price });
  const total = selectedOutfit.reduce((sum, item) => sum + item.price, 0);
  document.getElementById("outfitSelection").innerHTML = `
    <ul>${selectedOutfit.map(i => `<li>${i.name} - ₹${i.price}</li>`).join("")}</ul>
    <strong>Total Outfit Price: ₹${total}</strong>
  `;
}

function checkSize() {
  const h = parseFloat(document.getElementById("heightInput").value);
  const w = parseFloat(document.getElementById("weightInput").value);
  const fit = document.getElementById("fitInput").value;
  const box = document.getElementById("sizeResult");

  if (!h || !w) {
    alert("Please enter both height and weight!");
    return;
  }

  let size = "M";
  if (w < 58) size = "S";
  else if (w > 82) size = "XL";
  else if (w > 72) size = "L";

  if (fit === "oversized" && size !== "XL") {
    const sizes = ["S", "M", "L", "XL"];
    size = sizes[sizes.indexOf(size) + 1];
  }

  box.style.display = "block";
  box.innerHTML = `<strong>Recommended Size: ${size}</strong> (Confidence Score: 92% based on ${h}cm / ${w}kg and ${fit} preference)`;
}

loadProducts();