// Helpers
const $ = (s, root=document) => root.querySelector(s);
const $$ = (s, root=document) => [...root.querySelectorAll(s)];

// Header interactions
const burger = $("#burger");
const nav = $("#nav");
burger?.addEventListener("click", () => {
  const expanded = burger.getAttribute("aria-expanded") === "true";
  burger.setAttribute("aria-expanded", String(!expanded));
  nav.style.display = expanded ? "none" : "flex";
});

// Current year
$("#year").textContent = new Date().getFullYear();

// Reveal on scroll
const io = new IntersectionObserver(entries => {
  entries.forEach(e => e.target.classList.toggle("is-visible", e.isIntersecting));
}, {threshold: .15});
$$(".reveal").forEach(el => io.observe(el));

// Parallax-ish background
const hero = $(".hero");
window.addEventListener("scroll", () => {
  const y = window.scrollY * 0.15;
  hero?.style.setProperty("--y", `${y}px`);
});

// Inventory demo data
const demoCars = [
  {title:"BMW 320d M Sport", year:2019, price:22990, mileage:"64 200 км", fuel:"Дизель", transmission:"AT", type:"used", fuelKey:"diesel", img:"https://images.unsplash.com/photo-1616769214474-7523b2d570a2?q=80&w=1200&auto=format&fit=crop"},
  {title:"Audi A4 35 TFSI", year:2021, price:27990, mileage:"31 500 км", fuel:"Бензин", transmission:"AT", type:"used", fuelKey:"petrol", img:"https://images.unsplash.com/photo-1619767886558-efdc259cde1a?q=80&w=1200&auto=format&fit=crop"},
  {title:"Tesla Model 3 RWD", year:2022, price:32990, mileage:"18 000 км", fuel:"Электро", transmission:"AT", type:"used", fuelKey:"electric", img:"https://images.unsplash.com/photo-1552519507-da3b142c6e3d?q=80&w=1200&auto=format&fit=crop"},
  {title:"Toyota RAV4 Hybrid", year:2020, price:28900, mileage:"52 400 км", fuel:"Гибрид", transmission:"AT", type:"used", fuelKey:"hybrid", img:"https://images.unsplash.com/photo-1623508726133-2a9a8a9e16f2?q=80&w=1200&auto=format&fit=crop"},
  {title:"Mercedes‑Benz C 200", year:2018, price:21990, mileage:"75 300 км", fuel:"Бензин", transmission:"AT", type:"used", fuelKey:"petrol", img:"https://images.unsplash.com/photo-1542044801-87b9a80f19d6?q=80&w=1200&auto=format&fit=crop"},
  {title:"Volkswagen Golf 8", year:2023, price:24990, mileage:"12 300 км", fuel:"Бензин", transmission:"AT", type:"new", fuelKey:"petrol", img:"https://images.unsplash.com/photo-1605559424843-9e4c016eaa97?q=80&w=1200&auto=format&fit=crop"},
  {title:"Kia Sportage", year:2022, price:26490, mileage:"22 100 км", fuel:"Бензин", transmission:"AT", type:"used", fuelKey:"petrol", img:"https://images.unsplash.com/photo-1533473359331-0135ef1b58bf?q=80&w=1200&auto=format&fit=crop"},
  {title:"Renault Megane E‑Tech", year:2023, price:31990, mileage:"9 800 км", fuel:"Электро", transmission:"AT", type:"new", fuelKey:"electric", img:"https://images.unsplash.com/photo-1657571477059-0fc36e6a31fa?q=80&w=1200&auto=format&fit=crop"}
];

const cardsRoot = $("#cards");
const cardTpl = $("#cardTemplate");

function currency(n){ return n.toLocaleString('ru-RU', {style:'currency', currency:'EUR', maximumFractionDigits:0}); }

function renderCards(list){
  cardsRoot.innerHTML = "";
  list.forEach(item => {
    const node = cardTpl.content.firstElementChild.cloneNode(true);
    node.dataset.type = item.type;
    node.dataset.fuel = item.fuelKey || "";
    $("img", node).src = item.img;
    $(".title", node).textContent = item.title;
    $(".price", node).textContent = currency(item.price);
    $(".year", node).textContent = item.year;
    $(".mileage", node).textContent = item.mileage;
    $(".transmission", node).textContent = item.transmission;
    $(".fuel", node).textContent = item.fuel;

    // like button
    $(".like", node).addEventListener("click", (e)=>{
      e.preventDefault();
      const val = parseInt(e.currentTarget.textContent.replace(/\D/g,'')) || 0;
      e.currentTarget.textContent = (val + 1).toLocaleString('ru-RU');
      e.currentTarget.classList.add("liked");
    });

    cardsRoot.appendChild(node);
  });
  // Observe newly added reveals
  $$(".reveal", cardsRoot).forEach(el => io.observe(el));
}

renderCards(demoCars);

// Filter chips
$$(".chip").forEach(ch => ch.addEventListener("click", () => {
  $$(".chip").forEach(c => c.classList.remove("is-active"));
  ch.classList.add("is-active");
  const f = ch.dataset.filter;
  if(f === "all") return renderCards(demoCars);
  if(f === "new" || f === "used"){
    renderCards(demoCars.filter(c => c.type === f));
  } else {
    renderCards(demoCars.filter(c => c.fuelKey === f));
  }
}));

// Search form tags (demo only)
$("#searchForm").addEventListener("submit", (e) => {
  e.preventDefault();
  const data = new FormData(e.currentTarget);
  const tags = [];
  for(const [k,v] of data.entries()){
    if(v) tags.push([k, v]);
  }
  const wrap = $("#activeFilters");
  wrap.innerHTML = "";
  tags.forEach(([k,v]) => {
    const el = document.createElement("span");
    el.className = "tag";
    el.innerHTML = `${k}: <b>${v}</b> <button aria-label="Удалить" data-k="${k}">×</button>`;
    wrap.appendChild(el);
  });
});

// Pagination (demo)
$$(".pagination .page").forEach(btn => btn.addEventListener("click", () => {
  if(btn.classList.contains("prev") || btn.classList.contains("next") || btn.classList.contains("dots")) return;
  $$(".pagination .page").forEach(b => b.classList.remove("is-current"));
  btn.classList.add("is-current");
  // For demo, shuffle inventory a bit
  const shuffled = demoCars.slice().sort(() => Math.random() - 0.5);
  renderCards(shuffled);
}));

// Finance calculator
$("#financeForm").addEventListener("submit", (e)=>{
  e.preventDefault();
  const price = parseFloat($("#price").value || "0");
  const down = parseFloat($("#down").value || "0");
  const months = parseInt($("#months").value || "1");
  const apr = parseFloat($("#apr").value || "0") / 100;

  const principal = Math.max(price - down, 0);
  const r = apr / 12;
  const m = months;
  const payment = r === 0 ? principal / m : principal * (r * Math.pow(1+r, m)) / (Math.pow(1+r, m) - 1);
  $("#financeResult").textContent = payment ? `Ориентировочный платёж: ${payment.toLocaleString('ru-RU', {style:'currency', currency:'EUR'})} / мес` : "";
});
