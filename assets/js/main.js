/**
 * MAIN JAVASCRIPT - INTERACTIVE ENGINE & CMS STORE SYNC
 * Mendukung mobile navigation toggle, filter semester, tab kurikulum, dan integrasi CMS
 */

// Konfigurasi Default CMS State (disimpan di localStorage untuk simulasi dashboard admin)
const DEFAULT_CMS_CONFIG = {
  siteTitle: "Teknik Mekatronika Universitas Tidar",
  tagline: "Membentuk Insinyur Cerdas Otomasi, Robotika & Sistem Cyber-Physical Masa Depan",
  announcement: "Penerimaan Mahasiswa Baru & Beasiswa Riset Mekatronika FT UNTIDAR Telah Dibuka",
  accentColor: "#00adb5",
  sections: {
    hero: { visible: true, order: 1 },
    stats: { visible: true, order: 2 },
    profilRingkas: { visible: true, order: 3 },
    kegiatanUnggulan: { visible: true, order: 4 },
    prestasiHighlight: { visible: true, order: 5 },
    mitraKerjasama: { visible: true, order: 6 }
  }
};

// Inisialisasi State
function getCMSConfig() {
  const saved = localStorage.getItem('mekatronika_cms_config');
  if (saved) {
    try {
      return JSON.parse(saved);
    } catch (e) {
      console.warn("CMS JSON corrupt, using default", e);
    }
  }
  return DEFAULT_CMS_CONFIG;
}

function saveCMSConfig(cfg) {
  localStorage.setItem('mekatronika_cms_config', JSON.stringify(cfg));
}

// Inisialisasi UI
document.addEventListener('DOMContentLoaded', () => {
  initMobileNav();
  initSemesterFilter();
  applyCMSLiveSettings();
  initAccordion();
});

// Mobile Navigation Toggle
function initMobileNav() {
  const toggleBtn = document.querySelector('.mobile-toggle');
  const navMenu = document.querySelector('.nav-menu');

  if (toggleBtn && navMenu) {
    let closeBtn = navMenu.querySelector('.drawer-close');
    if (!closeBtn) {
      const drawerHeader = document.createElement('div');
      drawerHeader.className = 'drawer-header';
      closeBtn = document.createElement('button');
      closeBtn.type = 'button';
      closeBtn.className = 'drawer-close';
      closeBtn.setAttribute('aria-label', 'Tutup Menu Navigasi');
      closeBtn.innerHTML = '&#10005;';
      drawerHeader.appendChild(closeBtn);
      navMenu.prepend(drawerHeader);
    }

    const setMenuState = (open) => {
      navMenu.classList.toggle('active', open);
      toggleBtn.setAttribute('aria-expanded', String(open));
    };

    toggleBtn.addEventListener('click', () => {
      const isOpen = !navMenu.classList.contains('active');
      setMenuState(isOpen);
    });

    closeBtn.addEventListener('click', () => {
      setMenuState(false);
    });

    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && navMenu.classList.contains('active')) {
        setMenuState(false);
      }
    });
  }
}

// Filter Semester untuk Sebaran Mata Kuliah
function initSemesterFilter() {
  const tabButtons = document.querySelectorAll('.tab-btn[data-semester]');
  const courseTables = document.querySelectorAll('.semester-block');

  if (tabButtons.length > 0) {
    tabButtons.forEach(btn => {
      btn.addEventListener('click', () => {
        tabButtons.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');

        const targetSem = btn.getAttribute('data-semester');
        courseTables.forEach(table => {
          if (targetSem === 'all' || table.getAttribute('data-sem-id') === targetSem) {
            table.style.display = 'block';
          } else {
            table.style.display = 'none';
          }
        });
      });
    });
  }
}

// Accordion untuk Tanya Jawab / Detail Kurikulum
function initAccordion() {
  const accHeaders = document.querySelectorAll('.accordion-header');
  accHeaders.forEach(header => {
    header.addEventListener('click', () => {
      const parent = header.parentElement;
      parent.classList.toggle('active');
      const body = parent.querySelector('.accordion-body');
      if (body) {
        body.style.display = parent.classList.contains('active') ? 'block' : 'none';
      }
    });
  });
}

// Menerapkan konfigurasi CMS secara dinamis ke halaman publik
function applyCMSLiveSettings() {
  const cfg = getCMSConfig();

  // Ubah Announcement jika ada elemen
  const annEl = document.querySelector('.top-announcement-text');
  if (annEl && cfg.announcement) {
    annEl.textContent = cfg.announcement;
  }

  // Terapkan visibility section di Homepage
  for (const [secKey, secVal] of Object.entries(cfg.sections)) {
    const el = document.getElementById(`sec-${secKey}`);
    if (el) {
      el.style.display = secVal.visible ? '' : 'none';
    }
  }
}
