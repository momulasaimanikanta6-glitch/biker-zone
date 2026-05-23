// =============================================
// BIKEZONE — Main JS
// =============================================

document.addEventListener('DOMContentLoaded', () => {

  // --- LIVE SEARCH ---
  const navSearch = document.getElementById('navSearch');
  const searchDropdown = document.getElementById('searchDropdown');

  if (navSearch && searchDropdown) {
    let searchTimer;
    navSearch.addEventListener('input', () => {
      clearTimeout(searchTimer);
      const q = navSearch.value.trim();
      if (q.length < 2) {
        searchDropdown.classList.remove('show');
        searchDropdown.innerHTML = '';
        return;
      }
      searchTimer = setTimeout(async () => {
        try {
          const res = await fetch(`/api/search?q=${encodeURIComponent(q)}`);
          const data = await res.json();
          if (data.length === 0) {
            searchDropdown.innerHTML = '<div class="search-result-item" style="color:var(--text3)">No bikes found</div>';
          } else {
            searchDropdown.innerHTML = data.map(b => `
              <a href="/bike/${b.id}" class="search-result-item">
                <div>
                  <div class="sri-brand">${b.brand}</div>
                  <div>${b.name}</div>
                </div>
                <div class="sri-price">₹${Number(b.price).toLocaleString('en-IN')}</div>
              </a>
            `).join('');
          }
          searchDropdown.classList.add('show');
        } catch(e) {}
      }, 300);
    });

    document.addEventListener('click', (e) => {
      if (!navSearch.contains(e.target) && !searchDropdown.contains(e.target)) {
        searchDropdown.classList.remove('show');
      }
    });

    navSearch.addEventListener('keydown', (e) => {
      if (e.key === 'Enter') {
        window.location.href = `/bikes?search=${encodeURIComponent(navSearch.value)}`;
      }
    });
  }

  // --- SCROLL REVEAL ---
  const revealEls = document.querySelectorAll('.bike-card, .cat-card, .brand-chip, .qs-item, .spec-bars');
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry, idx) => {
        if (entry.isIntersecting) {
          setTimeout(() => {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
          }, idx * 60);
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1, rootMargin: '0px 0px -50px 0px' });

    revealEls.forEach(el => {
      el.style.opacity = '0';
      el.style.transform = 'translateY(24px)';
      el.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
      observer.observe(el);
    });
  }

  // --- NAVBAR SCROLL EFFECT ---
  const navbar = document.querySelector('.navbar');
  window.addEventListener('scroll', () => {
    if (window.scrollY > 50) {
      navbar.style.background = 'rgba(10,10,15,0.97)';
    } else {
      navbar.style.background = 'rgba(10,10,15,0.85)';
    }
  });

  // --- SPEC TABLE ROW HIGHLIGHT ---
  document.querySelectorAll('.specs-table tbody tr:not(.specs-group-row)').forEach(row => {
    row.style.transition = 'background 0.2s';
  });

  // --- COUNTER ANIMATION (hero stats) ---
  const statNums = document.querySelectorAll('.stat-num');
  statNums.forEach(el => {
    const target = parseInt(el.textContent);
    if (isNaN(target)) return;
    let start = 0;
    const duration = 1500;
    const step = target / (duration / 16);
    const timer = setInterval(() => {
      start += step;
      if (start >= target) {
        el.textContent = target + '+';
        clearInterval(timer);
      } else {
        el.textContent = Math.floor(start) + '+';
      }
    }, 16);
  });

});
